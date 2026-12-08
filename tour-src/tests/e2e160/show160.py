# -*- coding: utf-8 -*-
"""タスク160: nbo_show(ナイロビのホテルのロビー→ショータイム)を、通常モード(?check=1 なし)と チェックモードで開き、
絵と歌詞の箱の間の空き・CHECK ボタンの位置を測ってスクリーンショットを撮る。ゲーム本体は変更しない(配信時に入口を1つ足すだけ)。
使い方: python3 tour-src/tests/e2e160/show160.py [--out DIR]"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'e2e156'))
import harness
from harness import *
harness.EXPOSE = harness.EXPOSE.replace("get luHelp", "enter:function(i){try{enterPlace(i);return 'ok'}catch(e){return 'err:'+e}},get luHelp")
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '/tmp/show160'
os.makedirs(OUT, exist_ok=True)
MEASURE = r"""()=>{var r=function(e){if(!e||!e.offsetParent)return null;var b=e.getBoundingClientRect();return [Math.round(b.top),Math.round(b.bottom),Math.round(b.height)]};
 var cv=document.querySelector('#sceneView canvas');var box=document.getElementById('msgText');box=box?box.closest('.msg,.box,#msg,.dlg')||box.parentElement:null;
 var chk=[].slice.call(document.querySelectorAll('button,div')).filter(function(x){return x.offsetParent&&x.textContent.trim()==='CHECK'})[0];
 return {canvas:r(cv),box:r(box),boxcls:box?box.className+'#'+box.id:'',check:r(chk),msg:(document.getElementById('msgText')||{}).textContent,phase:window.__T.G.phase,panelKids:document.getElementById('panel').childNodes.length,panel:r(document.getElementById('panel')),vh:innerHeight}}"""
res = {}
with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw)
    for mode, q in (('normal', ''), ('check', '?check=1')):
        ctx = new_context(br); pr = Probe(base, lambda: 'show'); pr.attach(ctx); p = ctx.new_page()
        p.goto(base + '/tour/' + q); p.wait_for_timeout(2500)
        for k in range(6):   # まっさらの通常モードは DAY 1 の朝の1枚が出るので閉じる
            if not p.evaluate("()=>{var o=document.querySelector('.trip-ov');if(o){o.click();return 1}return 0}"): break
            p.wait_for_timeout(1200)
        p.evaluate("()=>__T.setMode('arr')"); p.wait_for_timeout(500)
        print(mode, 'enter', p.evaluate("()=>__T.enter('hsong')")); p.wait_for_timeout(1500)
        opts = p.evaluate("()=>[].slice.call(document.querySelectorAll('.dqbox .dq')).filter(function(x){return x.offsetParent}).map(function(x){return x.textContent.trim()})")
        print(' menu', opts); p.screenshot(path=os.path.join(OUT, mode + '_0menu.png'))
        # ショータイムの選択肢(時間帯の表で nbo_show になる「プール」の行)を押す
        hit = p.evaluate("()=>{var d=[].slice.call(document.querySelectorAll('.dqbox .dq')).filter(function(x){return x.offsetParent&&/pool/i.test(x.textContent)})[0];if(d){d.click();return d.textContent.trim()}return null}")
        print(' picked', hit); p.wait_for_timeout(2000)
        shots = []
        for k in range(14):
            m = p.evaluate(MEASURE); shots.append(m)
            p.screenshot(path=os.path.join(OUT, '%s_%02d.png' % (mode, k)))
            b = p.evaluate("()=>{var b=[].slice.call(document.querySelectorAll('#panel button')).filter(function(x){return x.offsetParent&&!x.disabled})[0];if(b){b.click();return b.textContent.trim()}return null}")
            print(' ', k, json.dumps(m, ensure_ascii=False), '->', b)
            p.wait_for_timeout(2500)
        res[mode] = {'menu': opts, 'picked': hit, 'measure': shots, 'errors': [c[1] for c in pr.console] + [c[1] for c in pr.pageerr], 'failed': pr.failed}
        ctx.close()
    br.close()
json.dump(res, open(os.path.join(OUT, 'show160.json'), 'w'), ensure_ascii=False, indent=1, default=str)
