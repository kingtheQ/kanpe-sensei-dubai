# -*- coding: utf-8 -*-
"""タスク176・178(シンガポール sin_box1: カラオケボックス。178で入口を受付 sin_ktv1 ひとつに統合)の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_karaoke_box176.py
確認できないこと: 実機の音・指の感触・iPhone の自動再生制限・マイク(このタスクはマイクに接続しない)。"""
import os, sys, re, json, shutil, subprocess, threading, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
rd = lambda f: open(os.path.join(ROOT, f), encoding='utf-8').read()
import box_data, data
D = os.path.join(ROOT, 'tour/assets/song/karaoke-box')
# ---- 素材 ----
chk('素材6本(動画3・音源3)が入っている', all(os.path.getsize(os.path.join(D, f)) > 100000 for s in box_data.SONGS for f in (s['video'], s['audio'])))
if shutil.which('ffprobe'):
    def dur(f): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(D, f)], capture_output=True, text=True).stdout)
    for s in box_data.SONGS:
        dv, da = dur(s['video']), dur(s['audio'])
        chk('%s: 動画と音源の長さの差が0.1秒以内・表の dur と0.1秒以内' % s['k'], abs(dv - da) < .1 and abs(min(dv, da) - s['dur']) < .1, (round(dv, 3), round(da, 3), s['dur']))
        a = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=codec_name', '-of', 'csv=p=0', os.path.join(D, s['video'])], capture_output=True, text=True).stdout.strip()
        chk('%s: テロップ動画に音声トラックがない(音は音源だけ)' % s['k'], a == '', a)
# ---- データ・配線(ソース) ----
chk('曲は3つ・順番は Travel Together / This Is My Promise, Lulu / Cafés of the World・出口は Leave', [s['name'] for s in box_data.SONGS] == ['Travel Together', 'This Is My Promise, Lulu', 'Cafés of the World'] and box_data.LEAVE == 'Leave')
chk('ルルの問い・宣伝の掛け合いが指定どおり', box_data.ASK == 'What will you sing?' and [(w, t) for w, t in box_data.AD] == [('lulu', 'You can sing these songs at a karaoke box in Japan — JOYSOUND!'), ('king', "Really?! When I go back to Japan, I'll go to a karaoke box!")])
sc = [x for x in data.D if x['id'] == 'sin_box1']; chk('sin_box1 は1場面(会話の台本なし・box=1)', len(sc) == 1 and sc[0]['pairs'] == [] and sc[0].get('box') == 1)
bj = rd('tour-src/box.js')
chk('box.js は採点・マイク・カール・保存に触れない', not re.search(r'SpeechRecognition|webkitSpeechRecognition|carl[A-Z]|CARL|noteWeak|noteWord|storeSave|localStorage\.setItem|setItem\(|save\.|finishScene|worldMark|TRIP\b|trip\.', bj.split('*/', 1)[1]))
tj = rd('tour-src/trip.js'); chk('trip.js の GROUPS と PLACEGRP に sin_box1 / sgbox を入れていない(進行度・日の進行に影響しない)', 'sin_box1' not in tj and not re.search(r"sgbox:'", tj))
chk('背景は納品の singapore-karaoke-room-v1.png(1536x960)・ART.sinbox に登録(コード描画の背景は足していない)', "ART.sinbox={bg:'singapore-karaoke-room-v1.png'" in rd('tour-src/art.js') and __import__('PIL.Image', fromlist=['x']).open(os.path.join(ROOT, 'tour/assets/art/singapore-karaoke-room-v1.png')).size == (1536, 960) and 'sgbox' not in rd('tour-src/build.py').split('BGS.sgktv')[1][:200])
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class Hh(http.server.SimpleHTTPRequestHandler):   # Range(シーク)に答える。GitHub Pages と同じく mp3/mp4 はシークできる
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
    def send_head(s):
        rg = s.headers.get('Range'); p = s.translate_path(s.path)
        if not rg or not os.path.isfile(p): return super().send_head()
        m = re.match(r'bytes=(\d+)-(\d*)', rg); size = os.path.getsize(p); a = int(m.group(1)); b = int(m.group(2)) if m.group(2) else size - 1; b = min(b, size - 1)
        f = open(p, 'rb'); f.seek(a); s.send_response(206); s.send_header('Content-Type', s.guess_type(p)); s.send_header('Accept-Ranges', 'bytes')
        s.send_header('Content-Range', 'bytes %d-%d/%d' % (a, b, size)); s.send_header('Content-Length', str(b - a + 1)); s.end_headers()
        s._rng = (a, b); return f
    def copyfile(s, src, dst):
        r = getattr(s, '_rng', None)
        if r: dst.write(src.read(r[1] - r[0] + 1)); s._rng = None
        else: super().copyfile(src, dst)
srv = Q(('127.0.0.1', 0), Hh); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,MODES:MODES,TOUR_IDS:TOUR_IDS,showMap:showMap,finishScene:finishScene};\n" + HOOK))
STUB = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__said=[];try{speechSynthesis.speak=function(u){window.__said.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},window.__sd||8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "window.__sr=0;try{window.SpeechRecognition=window.webkitSpeechRecognition=function(){window.__sr++}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
URL = re.compile(r'/tour/singapore/index\.html(\?.*)?$')
SNAP = "(function(){var o={};for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);o[k]=localStorage.getItem(k)}return JSON.stringify(o)})()"
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(STUB)
    pg = ctx.new_page(); pg.route(URL, hooked); pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(1200)
    T = lambda js: pg.evaluate(js)
    pl = T("(function(){var p=window.__T.PBY.sgbox;return p?{id:p.id}:null})()")
    chk('地図に sgbox(部屋への直接スポット)はない(タスク178: 入口は受付だけ)', pl is None, pl)
    city = T("window.__T.MODES.city.p.map(function(p){return p.id})")
    chk('街のスポットは4つ(ホーカー・マリーナベイ・ホテル・カラオケ受付)', city == ['sghawk', 'sgstreet', 'sghotel', 'sgktv'], city)
    chk('場面の数え TOUR_IDS には入らない(10+カラオケ132=11に、2026-12-19 シンガポール増量の差替9件が入って20。部屋は数えない)', 'sin_box1' not in T("window.__T.TOUR_IDS") and len(T("window.__T.TOUR_IDS")) == 20, len(T("window.__T.TOUR_IDS")))
    T("(function(){var T=window.__T;T.startVid(T.PBY.sgktv,'sin_ktv1','ev')})()"); pg.wait_for_timeout(800)
    T("window.__T.finishScene()"); pg.wait_for_timeout(1000)   # 受付の会話が終わる → 部屋(sin_box1)へ(178)
    chk('受付(sin_ktv1)が終わると部屋(sin_box1)に入る・場所は受付のまま(sgktv)', T("window.__T.G.scene.vid") == 'sin_box1' and T("window.__T.G.scene.pl.id") == 'sgktv', T("window.__T.G.scene.vid"))
    before = T(SNAP)   # 部屋に入った時点(受付の「見た」記録は132のまま書かれる)から、部屋の中では何も書かない
    i = T("(function(){var T=window.__T;return {art:T.artIdFor(T.G.scene),fail:Object.keys(T.ARTFAIL),vid:T.G.scene.vid}})()")
    chk('入ると実画の室内(sinbox)・読み込み失敗なし・エラーなし', i['art'] == 'sinbox' and not i['fail'] and T('window.__errs') == [], i)
    chk('ルルが "What will you sing?" と聞く(表示と読み上げ)', T("document.getElementById('msgText').textContent") == 'What will you sing?' and T("document.getElementById('who').textContent") == 'Lulu' and 'What will you sing?' in T('window.__said'))
    labs = T("[].map.call(document.querySelectorAll('.dqbox .dq'),function(b){return b.textContent.replace('▶','')})")
    chk('▶の選択肢は英文だけ・順番どおり4つ', labs == ['Travel Together', 'This Is My Promise, Lulu', 'Cafés of the World', 'Leave'] and not re.search(r'[぀-ヿ一-鿿]', ' '.join(labs)), labs)
    pg.wait_for_timeout(2500)
    chk('読み上げが終わると、選んでいる行は先頭にもどる(▶は選んでいる行だけ)', T("[].map.call(document.querySelectorAll('.dqbox .dq'),function(b){return b.classList.contains('sel')})") == [True, False, False, False])
    chk('採点・マイクの表示がない(▶選択だけ。マイクのボタンも出ていない)', T("![].some.call(document.querySelectorAll('.cue,.micfab,#micFab,.stat'),function(e){return e.offsetParent!==null})"))
    # ---- 3曲を順に: 動画と音源が同時に始まり、ずれない ----
    for k, s in zip(['travel', 'promise', 'cafes'], box_data.SONGS):
        pg.click('.dq[data-k=%s]' % k); pg.wait_for_timeout(2500)
        st = T("(function(){var v=document.querySelector('#bxfs video');return {vs:v.getAttribute('src'),t:v.currentTime,p:v.paused,m:v.muted,ph:document.getElementById('msgText').textContent}})()")
        au = T("(function(){var a=document.querySelectorAll('audio');return a.length}())")
        chk('%s: 動画(%s・ミュート)が再生中' % (k, s['video']), st['vs'].endswith('karaoke-box/' + s['video']) and not st['p'] and st['m'] and st['t'] > 1.0, st)
        if k == 'travel':
            fsr = T("(function(){var r=document.getElementById('bxfs').getBoundingClientRect(),c=document.getElementById('scene');return {l:r.left,t:r.top,w:r.width,h:r.height,iw:innerWidth,ih:innerHeight,sc:c.style.transform,tvx:null}})()")
            chk('曲を選ぶと、カメラが壁のテレビに寄って全画面になる(画面いっぱい・部屋の絵は拡大)', fsr['l'] == 0 and fsr['t'] == 0 and abs(fsr['w'] - fsr['iw']) < 1 and abs(fsr['h'] - fsr['ih']) < 1 and fsr['sc'].startswith('scale('), fsr)
        # 音源は box.js の Audio(DOMに出ない)。ずれは、動画の時間が実時間(≒再生開始からの経過)と合っていることで見る
        t1 = T("document.querySelector('#bxfs video').currentTime"); pg.wait_for_timeout(1500); t2 = T("document.querySelector('#bxfs video').currentTime")
        chk('%s: 動画の進みが実時間と合っている(1.5秒で 1.3〜1.7秒進む)' % k, 1.3 < t2 - t1 < 1.7, round(t2 - t1, 3))
        pg.click('#boxStop'); pg.wait_for_timeout(1300)
        chk('%s: 止めると引いて部屋にもどる(全画面が消え、拡大も戻る)' % k, T("!document.getElementById('bxfs')&&!document.getElementById('scene').style.transform"))
        chk('%s: ■で止めると選択にもどる(動画は外れる・▶が出る)' % k, T("!document.querySelector('#bxfs')&&document.querySelectorAll('.dqbox .dq').length===4&&document.getElementById('msgText').textContent==='What will you sing?'"))
    # ---- 動画と音源のずれ: Audio を差し替えて監視 ----
    pg.evaluate("""(function(){window.__au=[];var A=window.Audio;window.Audio=function(s){var a=new A(s);window.__au.push(a);return a};window.Audio.prototype=A.prototype;window.__song=function(){var r=null;window.__au.forEach(function(a){if(/karaoke-box\\/.*\\.mp3/.test(a.src))r=a});return r}})()""")
    pg.click('.dq[data-k=travel]'); pg.wait_for_timeout(3500)
    d = T("(function(){var a=window.__song(),v=document.querySelector('#bxfs video');return {a:a.currentTime,v:v.currentTime,ap:a.paused,src:a.src}})()")
    chk('音源(travel-together-fullmix.mp3)が再生中・動画との差が0.2秒以内', not d['ap'] and d['src'].endswith('karaoke-box/travel-together-fullmix.mp3') and abs(d['a'] - d['v']) < .2, d)
    T("(function(){window.__song().currentTime=20})()"); pg.wait_for_timeout(1500)
    d = T("(function(){var a=window.__song(),v=document.querySelector('#bxfs video');return {a:a.currentTime,v:v.currentTime}})()")
    chk('音源をシークしても、動画が音源に合わせて追いつく(差0.3秒以内)', abs(d['a'] - d['v']) < .3, d)
    # ---- 出る(✕)と、音と動画が止まる ----
    T("window.__cur=window.__song()"); T("document.getElementById('exitBtn').click()"); pg.wait_for_timeout(500)
    chk('✕で地図へ出ると、音源が止まり動画もなくなる', T("window.__cur.paused&&!document.querySelector('#bxfs')") and T("window.__T.G.view") == 'map', T("window.__T.G.view"))
    # ---- 最後まで: 宣伝の掛け合い(入るたびに最初の1曲のあとだけ)・スキップ・2曲目は出ない ----
    T("(function(){var T=window.__T;T.startVid(T.PBY.sgktv,'sin_box1','ev')})()"); pg.wait_for_timeout(800)
    n0 = len(T('window.__said'))
    pg.click('.dq[data-k=travel]'); pg.wait_for_timeout(2000)
    T("(function(){window.__song().currentTime=%f})()" % (box_data.SONGS[0]['dur'] - 1.0)); pg.wait_for_timeout(3400)
    chk('曲が終わると、ルルが宣伝を言う(表示と読み上げ)', T("document.getElementById('who').textContent") in ('Lulu', 'King') and any(box_data.AD[0][1] in t for t in T('window.__said')[n0:]))
    pg.wait_for_timeout(1500)
    chk('つづいてキングが返す(表示と読み上げ)', any(box_data.AD[1][1] in t for t in T('window.__said')[n0:]))
    pg.wait_for_timeout(1500)
    chk('掛け合いのあとは選曲にもどる(曲と Leave の▶)', T("document.querySelectorAll('.dqbox .dq').length")==4 and T("document.getElementById('msgText').textContent") == 'What will you sing?')
    pg.click('.dq[data-k=promise]'); pg.wait_for_timeout(2000)
    T("(function(){window.__song().currentTime=%f})()" % (box_data.SONGS[1]['dur'] - 1.0)); pg.wait_for_timeout(3800)
    chk('同じ入室の2曲目のあとは、掛け合いを出さずに選曲にもどる', T("document.querySelectorAll('.dqbox .dq').length")==4 and T("!document.getElementById('boxAdNext')"))
    # スキップ: 入りなおして1曲目の終わり→「Next ▶」で飛ばせる
    pg.click('.dq[data-k=leave]'); pg.wait_for_timeout(600)
    chk('Leave で地図にもどる', T("window.__T.G.view") == 'map')
    T("(function(){var T=window.__T;T.startVid(T.PBY.sgktv,'sin_box1','ev')})()"); pg.wait_for_timeout(800)
    T('window.__sd=3000'); pg.click('.dq[data-k=cafes]'); pg.wait_for_timeout(2000)
    T("(function(){window.__song().currentTime=%f})()" % (box_data.SONGS[2]['dur'] - 1.0)); pg.wait_for_timeout(3400)
    chk('入りなおすと、最初の1曲のあとにまた掛け合いが出る(ボタンなし・▼。タスク240)', T("!document.getElementById('boxAdNext')&&document.getElementById('tapHint').textContent==='▼'"))
    pg.click('#msg'); pg.wait_for_timeout(500); T('window.__sd=8')
    chk('メッセージ欄のタップで掛け合いを飛ばして選曲へ', T("document.querySelectorAll('.dqbox .dq').length")==4)
    pg.click('.dq[data-k=leave]'); pg.wait_for_timeout(500)
    # ---- 保存・進行度に何も書かない ----
    after = T(SNAP)
    chk('保存(localStorage)が入室前と同じ(進行度・日の進行・記録に影響なし)', before == after, '')
    chk('音声認識を一度も作っていない(マイク・採点・カールに接続しない)', T('window.__sr') == 0, T('window.__sr'))
    chk('エラーなし', T('window.__errs') == [], T('window.__errs'))
    br.close()
print('\n失敗 %d' % len(bad)); sys.exit(1 if bad else 0)
