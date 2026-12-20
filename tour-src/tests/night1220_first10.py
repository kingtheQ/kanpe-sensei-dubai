# -*- coding: utf-8 -*-
"""最初の10分の自動プレイ(2026-12-20 夜間テスト・レビュー用)。はじめて遊ぶ人と同じ入口(/)から、ふつうのモード(チェックモードなし)で、
画面に出るいちばん目立つボタンを押し続けて約12分進め、10秒ごとと画面が変わるたびに写す。押したボタン・画面の文字数・待ち時間を記録する。
音声認識は「カンペの語をそのまま返す」偽物(マイクの聞こえ方は確認できない)。外部への通信は止める(Azure・天気は使わない)。
使い方: python3 -I tour-src/tests/night1220_first10.py --out DIR [--mins 12]"""
import os, re, sys, json, time, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUTD = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(ROOT, 'night-out')
MINS = float(sys.argv[sys.argv.index('--mins') + 1]) if '--mins' in sys.argv else 12
OUT = os.path.join(OUTD, 'first10'); os.makedirs(OUT, exist_ok=True)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
INIT = r"""window.__sp=[];try{speechSynthesis.speak=function(u){try{window.__sp.push(u.text)}catch(e){}setTimeout(function(){if(u.onend)u.onend({})},Math.min(4000,60*String(u.text).length))};speechSynthesis.cancel=function(){}}catch(e){}
(function(){function FS(){}FS.prototype.start=function(){var me=this;setTimeout(function(){var t=[].map.call(document.querySelectorAll('.cue .w'),function(x){return x.textContent}).join(' ');
if(!t.replace(/\s/g,'')){try{var T=G.scene.turns[G.ti];t=String((T&&T.cue)||'').replace(/[*]/g,'')}catch(e){}}
if(!t.replace(/\s/g,'')&&window.__sp.length)t=window.__sp[window.__sp.length-1];
if(me.onstart)try{me.onstart({})}catch(e){}if(me.onaudiostart)try{me.onaudiostart({})}catch(e){}
var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs],resultIndex:0});setTimeout(function(){if(me.onend)me.onend({})},20)},900)};
FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
try{navigator.mediaDevices.getUserMedia=function(){return Promise.reject(new Error('no mic in test'))}}catch(e){}"""
LOOK = r"""()=>{function vis(e){if(!e)return false;var r=e.getBoundingClientRect();if(r.width<4||r.height<4)return false;var s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>.05}
 var bad=/うたを|せつめい|説明|ヘルプ|消す|削除|リセット|せってい|設定|やめる|閉じる|もどる|マップ|戻る|あとで|スキップ|はい、消|ログ|×|✕/;
 var bs=[].slice.call(document.querySelectorAll('button,[role=button],a.btn,.jcard,.dq,.om-spot.cur')).filter(vis).map(function(b,i){var r=b.getBoundingClientRect();b.setAttribute('data-f10',String(i));return {n:i,off:(r.bottom<0||r.top>innerHeight),t:(b.innerText||b.getAttribute('aria-label')||'').trim().slice(0,40),cls:String(b.className&&b.className.baseVal!=null?b.className.baseVal:b.className).slice(0,60),id:b.id||'',x:r.left+r.width/2,y:r.top+r.height/2,a:r.width*r.height}});
 var txt=document.body.innerText||'';var g=(typeof G!=='undefined')?G:null;
 return {url:location.pathname+location.search,view:g?g.view:null,ph:g?g.phase:null,vid:g&&g.scene?g.scene.vid:null,ti:g?g.ti:null,chars:txt.replace(/\s/g,'').length,text:txt.slice(0,600),btn:bs,bad:bad.source}}"""
log = []; shots = []
t0 = time.time()
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 412, 'height': 915}, has_touch=True, is_mobile=True, device_scale_factor=1); ctx.add_init_script(INIT)
    def rt(r):
        if '127.0.0.1' not in r.request.url: r.abort(); return
        r.continue_()
    ctx.route('**/*', rt)
    pg = ctx.new_page(); errs = []; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
    pg.goto(BASE + '/'); pg.wait_for_timeout(2500)
    last_shot = -99; last_key = None; idle_since = time.time(); taps = 0; recent = []
    while time.time() - t0 < MINS * 60:
        el = time.time() - t0
        try: st = pg.evaluate(LOOK)
        except Exception as e:
            pg.wait_for_timeout(800); continue
        key = (st['url'], st['view'], st['ph'], st['vid'], st['ti'])
        if key != last_key or el - last_shot >= 10:
            p = os.path.join(OUT, 'f%04d.jpg' % int(el)); pg.screenshot(path=p, type='jpeg', quality=60)
            shots.append(dict(t=round(el, 1), f=os.path.basename(p), key=list(key), chars=st['chars'], text=st['text'][:300], btn=[b['t'] for b in st['btn']][:8]))
            last_shot = el
        if key != last_key: last_key = key; idle_since = time.time()
        bad = re.compile(st['bad'])
        cand = [b for b in st['btn'] if not bad.search(b['t'])]
        # 優先: GO・カード・▶の選択・光る地図のスポット・はじめから/すすむ/つぎへ/OK
        def score(b):
            t = b['t']; c = b['cls']
            if 'go' in c.split(): return 0
            if re.search(r'はじめから|スタート|START|すすむ|つぎへ|次へ|OK|はい|いく|行く|始め|出発|乗る|送ってOK|送らない', t): return 1
            if 'jcard' in c or ' dq' in ' ' + c: return 2
            if 'om-spot' in c and 'cur' in c: return 3
            return 5
        cand.sort(key=lambda b: (score(b), -b['a']))
        idle = time.time() - idle_since
        act = None
        if cand and (score(cand[0]) <= 3 or idle > 4):
            b = cand[0]
            if score(b) == 5 and idle <= 4: b = None
            if b:
                try:
                    (pg.locator('[data-f10="%d"]' % b['n']).first.click(timeout=3000) if b.get('off') else pg.mouse.click(b['x'], b['y'])); act = b['t'] or b['cls']; taps += 1
                except Exception: pass
        elif idle > 6:
            pg.mouse.click(206, 600); act = 'tap-screen'; taps += 1
        if act:
            log.append(dict(t=round(el, 1), tap=act[:40], view=st['view'], ph=st['ph'], vid=st['vid'], url=st['url']))
            idle_since = time.time() if idle > 6 else idle_since
        pg.wait_for_timeout(700)
    br.close()
json.dump(dict(log=log, shots=shots, taps=len(log), errs=errs[:20], secs=round(time.time() - t0)), open(os.path.join(OUT, 'first10.json'), 'w', encoding='utf-8'), ensure_ascii=False)
print('saved', len(shots), 'shots', len(log), 'taps')
