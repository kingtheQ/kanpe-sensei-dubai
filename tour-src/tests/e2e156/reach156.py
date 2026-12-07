# -*- coding: utf-8 -*-
"""タスク156: 長いカンペの場面で、単語チップとヘルプのボタンが「指で押せる位置」にあるかを確かめる(目視で見つかった、はみ出しの確認)。
使い方: python3 tour-src/tests/e2e156/reach156.py  … チェックモードで場面を開き、最初の発話ターンで各チップを実際のクリック(画面内へのスクロールを含む)で押せるかを試す。"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
CASES = [('tour/bangkok/', 'bkk_dep_tax1'), ('tour/london/', 'lon_arr1'), ('tour/', 'nbo_immig1')]
VPS = [(390, 780), (375, 667)]
CHKPREF = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"
out = []
with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = launch(pw)
    for vp in VPS:
        for pg, v in CASES:
            ctx = br.new_context(viewport={'width': vp[0], 'height': vp[1]}); ctx.add_init_script(INIT); ctx.add_init_script(CHKPREF)
            pr = Probe(base, lambda: v); pr.attach(ctx); q = ctx.new_page()
            q.goto(base + '/' + pg + '?check=1'); q.wait_for_timeout(1800); q.mouse.click(4, 300); q.wait_for_timeout(300)
            q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(250)
            q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){var t=b.textContent.trim();return t===v||(t.indexOf('['+v+']')>=0&&t.indexOf('→')<0)})[0];b.click()}", v)
            q.wait_for_timeout(600); q.evaluate("()=>{var g=document.querySelector('.btn.go');if(g)g.click()}")
            for _ in range(80):
                if q.evaluate("()=>__T.G.phase") == 'cue' and q.evaluate("()=>document.querySelectorAll('.wchips .wchip').length") > 0: break
                q.wait_for_timeout(200)
            q.wait_for_timeout(400)
            info = q.evaluate("""()=>{var r=function(e){var b=e.getBoundingClientRect();return [Math.round(b.top),Math.round(b.bottom)]};
              var ch=[].slice.call(document.querySelectorAll('.wchips .wchip'));var help=[].filter.call(document.querySelectorAll('button'),function(b){return b.textContent.indexOf('ヘルプ')>=0})[0];
              var card=document.querySelector('#panel .cue');var se=document.scrollingElement;
              return {vh:innerHeight,chips:ch.map(r),help:help?r(help):null,card:card?r(card):null,docScroll:se.scrollHeight-se.clientHeight,panelScroll:(function(p){return p?p.scrollHeight-p.clientHeight:null})(document.getElementById('panel'))}}""")
            below = [i for i, c in enumerate(info['chips']) if c[1] > info['vh']]
            res = []
            for i in below[:3]:   # 画面の下にはみ出したチップを、実際のクリック(必要ならスクロール)で押せるか
                try:
                    q.locator('.wchips .wchip').nth(i).click(timeout=3000, trial=True); res.append('押せる')
                except Exception as e:
                    res.append('押せない(' + str(e).split('\n')[0][:60] + ')')
            hres = None
            if info['help'] and info['help'][1] > info['vh']:
                try: q.locator('button:has-text("ヘルプ")').first.click(timeout=3000, trial=True); hres = '押せる'
                except Exception as e: hres = '押せない'
            q.screenshot(path='/tmp/reach_%s_%dx%d.png' % (v, vp[0], vp[1]))
            o = {'vid': v, 'vp': vp, 'chips': len(info['chips']), 'below': len(below), 'below_click': res, 'help': info['help'], 'help_click': hres, 'card': info['card'],
                 'docScroll': info['docScroll'], 'panelScroll': info['panelScroll'], 'vh': info['vh']}
            out.append(o); print(json.dumps(o, ensure_ascii=False)); ctx.close()
    br.close()
json.dump(out, open('/tmp/e156reach.json', 'w'), ensure_ascii=False, indent=1)
