# -*- coding: utf-8 -*-
"""2026-12-22夜 キング実機「カールの手紙の場面(DESERT TOUR のカード)で、ルルがお手本を喋ってくれる声が、いつもの場面より小さい」の恒常テスト。
使い方: python3 -I -B tour-src/tests/test_lettermic1222.py(先に python3 tour-src/build.py)
調べたこと: 声の大きさの設定は、ほかの場面のお手本と同じ1か所(PREF.voice × volMul。ルル=1.0・相手=1.0・Azure のゲインも共通)。
  違いは、手紙の場面だけ「お手本が鳴っている間、マイク(getUserMedia)を先に開いていた」こと(mouth.js mthStep1)。スマホはマイクが開いている間、出力が通話用に切りかわって再生が小さくなる。
決まり: お手本と先生の一言が鳴っている間は、マイクを開かない(ほかの場面と同じ)。お手本が言い終わってから開き、開きしだい録音を始める。全都市のカールの手紙で同じ部品(mouth.js)。
確かめること:
  M1 (ソース) mthStep1 はお手本の前にマイクを開かない。録り直しの「One more time.」の前にも開かない。
  M2 (ソース) お手本の声の大きさの式は1か所で、手紙の場面だけの音量の指定はない(volMul: ルル=1・相手=1)。
  M3 (ブラウザ・ナイロビとドーハのページ) カールの手紙を読む流れを動かす: 先生の一言→お手本(紙の全文)が言い終わるまで、マイクは1回も開かれない。
     お手本が言い終わったあとに開いて、録音が始まる。お手本の音量(SpeechSynthesisUtterance.volume)は、先生の一言・ふつうの場面のルルの声と同じ値。
実機(Android)の実際の聞こえ方・マイクが開くまでの遅れは、このテストでは分からない(実機で確認)。"""
import os, re, sys, json, threading, http.server, socketserver
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK   ' if ok else 'NG   ') + n, (str(v)[:500] if v != '' else ''), flush=True)
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
mo = rd('tour-src/mouth.js')
i = mo.index('function mthStep1(){'); j = mo.index('function mthRecRound(why){')
step1 = re.sub(r'/\*.*?\*/', '', mo[i:j], flags=re.S)
chk('M1a mthStep1 は、お手本の前にマイクを開かない(mthMicOpen を呼ばない)', 'mthMicOpen' not in step1 and 'MT.mic=null' in step1, step1[:200])
k = mo.index('function mthRecDone(r){'); l = mo.index('function mthAgain(){')
done = re.sub(r'/\*.*?\*/', '', mo[k:l], flags=re.S)
chk('M1b 録り直しの「One more time.」の前にもマイクを開かない', 'mthMicOpen' not in done, done[:200])
chk('M1c 録音を始めるときに、開いていなければ開く(mthRecRound)', "if(!MT.mic||MT.mic.closed)MT.mic=mthMicOpen();" in mo)
h = rd('tour/index.html')
m = re.search(r"var VOLX=\{demo:([0-9.]+),lulu:([0-9.]+),npc:([0-9.]+),sage:([0-9.]+)\};", h)
chk('M2a 声の大きさの表は1か所(ルル=1・相手=1)', bool(m) and float(m.group(2)) == 1 and float(m.group(3)) == 1, m.group(0) if m else '')
chk('M2b 手紙の場面(mouth.js・carl.js)に、声を小さくする指定はない', not re.search(r'\.volume\s*=\s*0?\.\d', re.sub(r'/\*.*?\*/', '', mo + rd('tour-src/carl.js'), flags=re.S)))

from playwright.sync_api import sync_playwright
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text()
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={ev:function(s){return eval(s)}};" + HOOK, 1))
# 声(端末の読み上げ)の記録: [文, 始まり, 終わり, 音量]。読み上げは文の長さに合わせて少し時間をかけて終わる。マイクは偽物(開いた時刻だけ記録)
INIT = """
window.__says=[];window.__gumT=[];window.__recT=[];
try{speechSynthesis.speak=function(u){var e=[String(u.text||''),performance.now(),0,u.volume];window.__says.push(e);setTimeout(function(){e[2]=performance.now();if(u.onend)u.onend({})},Math.min(900,120+String(u.text||'').length*6))};speechSynthesis.cancel=function(){}}catch(e){}
try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}
(function(){var md=navigator.mediaDevices;if(!md)return;md.getUserMedia=function(c){window.__gumT.push(performance.now());
  var ac=new AudioContext(),d=ac.createMediaStreamDestination(),o=ac.createOscillator(),g=ac.createGain();g.gain.value=0;o.connect(g);g.connect(d);o.start();return Promise.resolve(d.stream)};
 var S=MediaRecorder.prototype.start;MediaRecorder.prototype.start=function(){window.__recT.push(performance.now());return S.apply(this,arguments)}})();
window.__ENC_OFF=1;
"""
def ev(pg, s):
    return pg.evaluate("(s)=>{try{var r=window.__T.ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}catch(e){return 'ERR '+e.message}}", s)
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    for page, n in (('', 0), ('doha', 1)):
        name = page or 'tour'
        ctx = br.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True); ctx.add_init_script(INIT)
        pg = ctx.new_page(); path = '/tour/%sindex.html' % (page + '/' if page else '')
        pg.route(re.compile(re.escape(path) + r'(\?.*)?$'), hooked)
        pg.goto(base + path + '?check=1'); pg.wait_for_timeout(1300); pg.mouse.click(5, 500); pg.wait_for_timeout(300)
        # ふつうの場面のルルの声の音量(比べるもと)
        ev(pg, "(function(){try{AZV.enabled=function(){return false}}catch(e){}window.__says=[];say('Hello, King.',1,1.35,null,'lulu')})()"); pg.wait_for_timeout(500)
        base_vol = pg.evaluate("window.__says.length?window.__says[0][3]:null")
        # カールの手紙を読む流れ(carlRead の中身と同じ): 紙の文に差しかえて、練習の場面へ
        r = ev(pg, "(function(){var sc=carlScript(%d);if(!sc)return 'noscript';showMap();G.view='map';window.__paper=sc.sent;window.__says=[];window.__gumT=[];window.__recT=[];CARL_RUN={n:%d,sc:sc,dest:null,chimed:0,take:null};carlMth(sc);MTH.rec209.noOv=1;mthEnter(function(){G.view='map';startVid(PBY.camp,'camp_demo1',null)});return 'ok'})()" % (n, n))
        got = False
        for _ in range(80):
            pg.wait_for_timeout(250)
            pg.evaluate("(function(){var g=document.querySelector('.btn.go');if(g&&g.offsetParent)g.click()})()")
            if pg.evaluate("window.__recT.length") >= 1: got = True; break
        d = pg.evaluate("({says:window.__says,gum:window.__gumT,rec:window.__recT,paper:window.__paper})")
        model = [s for s in d['says'] if s[0] == d['paper']]
        chk('M3a %s: カールの手紙の流れが動いて、お手本(紙の全文)が1回読まれ、録音が始まる' % name, r == 'ok' and got and len(model) == 1, (r, got, [s[0][:40] for s in d['says']]))
        if not (got and model): ctx.close(); continue
        t0, t1 = model[0][1], model[0][2]
        first = min(s[1] for s in d['says'])
        chk('M3b %s: 先生の一言〜お手本が言い終わるまで、マイクは1回も開かれない' % name, len(d['gum']) >= 1 and all(g >= t1 - 2 for g in d['gum']), dict(first_say=round(first), model=(round(t0), round(t1)), gum=[round(x) for x in d['gum']]))
        chk('M3c %s: お手本が言い終わったあとにマイクを開いて、録音が始まる(このテストの偽物のマイクで 300ミリ秒以内)' % name, 0 <= d['rec'][0] - t1 <= 300, round(d['rec'][0] - t1))
        vols = sorted(set(round(s[3], 3) for s in d['says']))
        chk('M3d %s: お手本の音量は、先生の一言・ふつうの場面のルルの声と同じ値(%s)' % (name, base_vol), base_vol is not None and vols == [round(base_vol, 3)] and round(model[0][3], 3) == round(base_vol, 3), (vols, base_vol))
        ctx.close()
    br.close()
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
