# -*- coding: utf-8 -*-
"""タスク156 (d) 失敗ルートの検証。使い方: python3 tour-src/tests/e2e156/fail156.py [--out DIR]
チェックモード(?check=1)で代表場面を開き、最初の発話ターンで3回続けて失敗させて、次の流れを記録する:
 1 相手の聞き返し(声の経路 AZV.who の話者 = その番の相手本人) 2 おてほんの自動再生 3 再挑戦(聞き取り/チップがもう一度開く) 4 3回目でルルが代わりに言って次の番へ進む
通常モード: 偽の音声認識が毎回でたらめな文を返す(マイク実音声ではない)。無声モード: 違う単語チップを続けて押す(CHIP_WRONG 回で1回の失敗)。
外部通信(中継・Azure)は止める。声の聞こえ方は判定しない(誰の声として呼ばれたかを記録する)。"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from harness import *
OUT = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else '/tmp/e156fail'
os.makedirs(OUT, exist_ok=True)
# (ページ, 場面, モード)
CASES = [('tour/', 'nbo_immig1', 'normal'), ('tour/doha/', 'doh_city_r1', 'normal'), ('tour/athens/', 'ath_cafe1', 'normal'),
         ('tour/sydney/', 'syd_cafe1', 'normal'),
         ('tour/rome/', 'rom_cafe1', 'silent'), ('tour/bangkok/', 'bkk_street1', 'silent'), ('tour/london/', 'lon_info1', 'silent')]
SR_BAD = r"""(function(){function FS(){}window.__srn=0;
FS.prototype.start=function(){var me=this;window.__srn++;window.__log&&__log('sr-start');setTimeout(function(){var rs=[{transcript:'purple elephant banana',confidence:.5}];rs.isFinal=true;if(me.onaudiostart)try{me.onaudiostart({})}catch(e){};if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20)},300)};
FS.prototype.abort=FS.prototype.stop=function(){};window.__GAP213OLD=1;window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();"""
LOGJS = r"""window.__ev=[];window.__log=function(k,x){try{var G=window.__T&&__T.G;window.__ev.push({t:Date.now(),k:k,x:x||'',ph:G?G.phase:'',ti:G?G.ti:-1,tr:G?G.tries:-1})}catch(e){}};
(function(){var o=speechSynthesis.speak;speechSynthesis.speak=function(u){__log('tts',u.text+' |pitch='+u.pitch);return o.apply(this,arguments)}})();"""
HOOKJS = r"""()=>{var T=__T,A=T.AZV;if(A&&!A.__w){A.__w=1;var w=A.who;A.who=function(text,pitch,who){var r=w.apply(this,arguments);var vo=r?A.voiceOf(r):null;__log('who',JSON.stringify({t:String(text).slice(0,60),arg:who||'',sp:r||'',v:vo?vo.v:''}));return r}}
 var j=T.Snd.jingle;T.Snd.jingle=function(n){__log('jingle',n);return j.apply(T.Snd,arguments)};
 var ph=null;setInterval(function(){var p=T.G.phase;if(p!==ph){ph=p;__log('phase',p)}},40);return true}"""
EXPOSE2 = ("window.__T=Object.assign(window.__T||{},{get AZV(){return typeof AZV!=='undefined'?AZV:null},get Snd(){return Snd},"
           "get lastSp(){return G.scene&&G.scene.lastSp}});")
res = []
with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
    br = launch(pw)
    for page, vid, mode in CASES:
        prefs = {'bgm': 70, 'beat': 80, 'voice': 100, 'rate': 1, 'silent': 1 if mode == 'silent' else 0, 'big': 0, 'pitch': 1.6, 'mode': 0}
        init = [LOGJS, "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',%s);localStorage.setItem('kd_prefs_v1',%s)}}catch(e){}" % (json.dumps(json.dumps(prefs)), json.dumps(json.dumps(prefs)))]
        if mode == 'normal': init.append(SR_BAD)
        ctx = new_context(br, silent=False, extra_init=init)
        pr = Probe(base, lambda: vid); pr.attach(ctx)
        # 中継を「ある」扱いにするため Azure の経路はそのまま(通信は Probe が止める)。ページに声の経路の窓を足す
        import harness as H
        old = H.EXPOSE; H.EXPOSE = H.EXPOSE + EXPOSE2
        q = ctx.new_page()
        q.goto(base + '/' + page + '?check=1'); q.wait_for_timeout(1800); q.mouse.click(4, 450); q.wait_for_timeout(400)
        H.EXPOSE = old
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(200)
        okb = q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===v})[0];if(!b)return false;b.click();return true}", vid)
        q.wait_for_timeout(700); q.evaluate(HOOKJS)
        q.evaluate("()=>{var g=document.querySelector('.btn.go');if(g)g.click()}")
        r = {'page': page, 'vid': vid, 'mode': mode, 'opened': okb}
        # 最初の発話ターンまで(選択肢は先頭を選ぶ)
        t0 = time.time(); first_ti = None
        while time.time() - t0 < 60:
            ph = q.evaluate("()=>__T.G.phase")
            if ph == 'opts': q.evaluate("()=>{var o=document.querySelector('#panel .opt, #panel button.opt');if(o)o.click()}")
            if ph in ('cue', 'retry'):
                first_ti = q.evaluate("()=>__T.G.ti"); break
            if ph == 'idle': q.evaluate("()=>{var g=document.querySelector('.btn.go');if(g)g.click()}")
            q.wait_for_timeout(200)
        r['turn'] = first_ti; r['npc_sp'] = q.evaluate("()=>__T.lastSp"); r['npc_voice'] = q.evaluate("()=>{var A=__T.AZV,v=A&&A.voiceOf(__T.lastSp);return v?v.v:''}")
        q.evaluate("()=>__log('mark','fail-start')")
        q.screenshot(path=os.path.join(OUT, '%s_%s_0cue.png' % (mode, vid)))
        # 失敗させる
        t0 = time.time(); shots = 0
        while time.time() - t0 < 120:
            st = q.evaluate("()=>[__T.G.phase,__T.G.ti,__T.G.tries]")
            if st[1] != first_ti: break
            if mode == 'silent' and st[0] in ('cue', 'retry'):
                q.evaluate("""()=>{var T=__T.G.scene.turns[__T.G.ti];var cue=(T.cue||'').replace(/\\*/g,'').split(/\\s+/);var ch=[].slice.call(document.querySelectorAll('.wchips .wchip')).filter(function(x){return x.offsetParent&&!x.classList.contains('used')});
                  var w=ch.filter(function(x){return x.textContent!==cue[0]})[0];if(w){w.click();__log('tap-wrong',w.textContent)}}""")
            if st[0] == 'retry' and shots < 3:
                q.screenshot(path=os.path.join(OUT, '%s_%s_retry%d.png' % (mode, vid, st[2]))); shots = max(shots, st[2])
            q.wait_for_timeout(250)
        q.wait_for_timeout(1500)
        r['after'] = q.evaluate("()=>[__T.G.phase,__T.G.ti,__T.G.tries,__T.G.scene&&__T.G.scene.vid]")
        ev = q.evaluate("()=>window.__ev"); i0 = [k for k, e in enumerate(ev) if e['k'] == 'mark'][0]
        r['ev'] = [dict(e, t=e['t'] - ev[i0]['t']) for e in ev[i0:]]
        r['errors'] = [c[1] for c in pr.console] + [c[1] for c in pr.pageerr]; r['failed'] = [c[1] for c in pr.failed]
        q.screenshot(path=os.path.join(OUT, '%s_%s_9after.png' % (mode, vid)))
        res.append(r); print(json.dumps({k: r[k] for k in r if k != 'ev'}, ensure_ascii=False))
        ctx.close()
    br.close()
json.dump(res, open(os.path.join(OUT, 'fail.json'), 'w'), ensure_ascii=False, indent=1)
