# -*- coding: utf-8 -*-
"""タスク118 の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_karaoke118.py
ショータイムの歌詞をカラオケ式に: (1)歌詞表(21行・文言と順序は076のまま・終わりの秒 lyricEnd=74.6) (2)歌っている間だけ横長バンド(#msg.kara)・文字は会話文の約1.5倍・前後の行を薄く添える
(3)行の中は単語の長さに比例配分し、時刻を過ぎた単語から色が変わる(行の開始前は0語・行の終わりで全語) (4)曲が止まる/場面を出るとバンドが消え、通常の会話枠に戻る (5)マイク・採点は付かない
実曲と歌詞の同期の聞こえ方・実機での見え方は確認できない(未確認)。"""
import datetime, os, sys, re, threading, http.server, socketserver
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import song_data
bad = []
EVE = datetime.datetime(2026, 12, 2, 15, 0, 0, tzinfo=datetime.timezone.utc)   # タスク117: ナイロビ18時=夕に固定(ロビーのプールは夕・夜にショーへ行く)
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
SC = song_data.SONG_SCENE; LY = SC['lyrics']; END = SC['lyricEnd']
chk('歌詞表は21行・終わりの秒は 74.6(076の表のまま)', len(LY) == 21 and END == 74.6, (len(LY), END))
chk('時刻は昇順で、最後の行も lyricEnd より前', all(LY[i][0] < LY[i + 1][0] for i in range(20)) and LY[-1][0] < END)
def words(i):  # JS(karaWords)と同じ配分を Python で独立に計算して突き合わせる
    t0 = LY[i][0]; t1 = LY[i + 1][0] if i + 1 < 21 else END; ws = LY[i][1].split(' ')
    ln = [len(re.sub(r"[^A-Za-z0-9’']", '', w)) + 1 for w in ws]; tot = sum(ln); c = 0; out = []
    for w, l in zip(ws, ln): out.append((w, t0 + (t1 - t0) * c / tot)); c += l
    return out
sj = open(os.path.join(ROOT, 'tour-src/song.js'), encoding='utf-8').read()
chk('song.js は歌詞の秒を SONGSC.lyrics / lyricEnd だけから読む(秒の直書きなし)', 'SONGSC.lyricEnd' in sj and 'SONGSC.lyrics' in sj)
chk('マイク・採点の呼び出しを歌詞の部品に足していない', not re.search(r'startMic|recognition|score|SpeechRecognition', sj[sj.index('var KARA='):sj.index('setInterval(songLyric')]))
html = open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
chk('tour/index.html に歌詞バンドの CSS と部品が入っている(build 済み)', '#msg.kara' in html and 'function karaWords' in html)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
def serve(d):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=d, **k)
        def log_message(s, *a): pass
    srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, "window.__T={G:G,save:save,SONG:SONG,setMode:setMode,showMap:showMap};" + HOOK, 1))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
 "window.__au=[];(function(){var P=HTMLMediaElement.prototype,pl=P.play;P.play=function(){window.__au.push(['play',(this.src||'').split('/').pop().slice(0,22)]);return pl.apply(this,arguments)}})();"
 "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
 "window.__mic=0;try{window.SpeechRecognition=window.webkitSpeechRecognition=function(){window.__mic++;this.start=function(){window.__mic++}}}catch(e){}"
 "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
def state(p):
    return p.evaluate("""(function(){var m=document.getElementById('msg'),t=document.getElementById('msgText'),pv=m.querySelector('.kprev'),nx=m.querySelector('.knext');
     var ws=[].slice.call(m.querySelectorAll('.kw')),r=m.getBoundingClientRect(),cs=getComputedStyle(t),fs=parseFloat(getComputedStyle(ws[0]||t).fontSize);
     return {kara:m.classList.contains('kara'),prev:pv?pv.textContent:null,next:nx?nx.textContent:null,text:t.innerText.trim(),words:ws.map(function(e){return e.textContent}),
      done:ws.filter(function(e){return e.classList.contains('kd')}).length,fs:fs,w:r.width,h:r.height,vw:innerWidth,bottom:r.bottom,vh:innerHeight,
      fsPrev:pv?parseFloat(getComputedStyle(pv).fontSize):0,colDone:ws.length?getComputedStyle(ws[ws.length-1]).color:'',who:document.getElementById('who').innerText.trim()}})()""")
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--autoplay-policy=document-user-activation-required'])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}, device_scale_factor=1); ctx.clock.set_fixed_time(EVE); pg = ctx.new_page(); pg.add_init_script(INIT); pg.route('**/tour/index.html', hooked)
    pg.goto(base + '/tour/index.html'); pg.wait_for_timeout(1200); pg.mouse.click(4, 450); pg.wait_for_timeout(800)
    pg.evaluate("(function(){var T=__T;T.save.ticket='ow';['nbo_immig1','nbo_bag1','nbo_sim1','nbo_taxi1'].forEach(function(v){T.save.seen[v]=1});T.setMode('arr');T.showMap()})()"); pg.wait_for_timeout(400)
    pg.click('.node[data-id=hsong]'); pg.wait_for_timeout(1500); pg.click('button.dq:nth-child(1)'); pg.wait_for_timeout(1500); pg.click('#songNotice'); pg.wait_for_timeout(500)
    s0 = state(pg); chk('歌う前の会話枠は通常のまま(バンドではない)', not s0['kara'])
    pg.click('button.btn.go'); pg.wait_for_timeout(1500)
    chk('曲が始まった(song-theme.mp3)', any(a[1].startswith('song-theme') for a in pg.evaluate("window.__au")))
    pg.evaluate("(function(){var e=__T.SONG.el;e.pause();window.__ct=0;Object.defineProperty(e,'currentTime',{get:function(){return window.__ct},configurable:true});Object.defineProperty(e,'paused',{get:function(){return false},configurable:true})})()")
    def at(ct, wait=300):
        pg.evaluate("window.__ct=%f" % ct); pg.wait_for_timeout(wait); return state(pg)
    s = at(1.0); chk('最初の行の前: バンドは出ていて「♪」、次の行(最初の行)を薄く添える', s['kara'] and s['text'] == '♪' and s['next'] == LY[0][1] and s['words'] == [], (s['text'], s['next']))
    # 通常の会話文の大きさ(ルルの一言)は 22px。歌う行はその約1.5倍
    s = at(LY[3][0] + .05); base_fs = 22.0
    chk('歌う行の文字は会話文(22px)の約1.5倍(1.4〜1.6倍)', 1.4 <= s['fs'] / base_fs <= 1.6, s['fs'])
    chk('枠は画面幅いっぱい(ゲーム枠の幅の9割以上)の横長で、画面の下端に収まる', s['w'] >= s['vw'] * .9 and s['bottom'] <= s['vh'] + 1 and s['w'] / s['h'] >= 1.5, (round(s['w']), round(s['h']), round(s['bottom'])))
    chk('前の行・次の行は小さく薄く添える(主役の約半分の大きさ)', s['prev'] == LY[2][1] and s['next'] == LY[4][1] and s['fsPrev'] <= s['fs'] * .6, (s['prev'], s['next'], s['fsPrev']))
    chk('話者名は出さない・歌詞は英語のみ', s['who'] == '' and not re.search(r'[぀-ヿ一-鿿]', s['text']))
    # 歌詞の文言・順序: 行が進むごとに、その行の文言がそのまま出る
    seq = []
    for i in range(21): seq.append(at(LY[i][0] + .05, 150)['text'])
    chk('21行すべて、歌詞表の文言・順序どおりに出る', seq == [x[1] for x in LY], [a for a, b in zip(seq, LY) if a != b[1]])
    # 単語ごとの色: すべての行・すべての単語の境目の前後で確認
    wrong = []; nchk = 0
    for i in range(21):
        W = words(i); t1 = LY[i + 1][0] if i + 1 < 21 else END
        for j, (w, st) in enumerate(W):
            for dt, exp in ((-.04, j), (.04, j + 1)):   # 単語の開始の少し前→j語終了、少し後→j+1語終了
                t = st + dt
                if t < LY[i][0] + .01 or t >= t1 - .01: continue
                s = at(t, 130); nchk += 1
                if s['text'] != LY[i][1] or s['done'] != exp: wrong.append((i, j, round(t, 2), s['done'], exp))
    chk('全21行・全単語の境目(%d点): 時刻を過ぎた単語から順に色が変わる(独立計算と一致)' % nchk, not wrong, wrong[:5])
    s = at(LY[5][0] + .02); chk('行の開始直後は、いま歌い出す先頭の1語だけが色づく(前の行の色は持ち越さない)', s['done'] == 1, s['done'])
    s = at(LY[6][0] - .03); chk('行の終わり際は、最後の単語まで色が変わっている', s['done'] >= len(s['words']) - 1, (s['done'], len(s['words'])))
    s = at(END - .05); chk('最後の行は lyricEnd(74.6)まで進む(終わり際に全語)', s['text'] == LY[-1][1] and s['done'] >= len(s['words']) - 1, (s['text'], s['done'], len(s['words'])))
    hs = [at(LY[i][0] + .05, 120)['h'] for i in range(21)]
    chk('帯の高さは全21行で変わらない(行が変わっても枠が跳ねない・430幅)', max(hs) - min(hs) < 1, (min(hs), max(hs)))
    pg.set_viewport_size({'width': 360, 'height': 640}); pg.wait_for_timeout(300)
    hs = [at(LY[i][0] + .05, 120)['h'] for i in range(21)]; bt = at(LY[7][0] + .05)
    chk('小さい画面(360x640)でも、帯の高さは全21行で変わらず、画面の下端に収まる', max(hs) - min(hs) < 1 and bt['bottom'] <= bt['vh'] + 1, (min(hs), max(hs), round(bt['bottom']), bt['vh']))
    pg.screenshot(path='/tmp/karaoke118-small.png')
    pg.set_viewport_size({'width': 430, 'height': 900}); pg.wait_for_timeout(300)
    pg.screenshot(path='/tmp/karaoke118-end.png')
    at(LY[9][0] + .5 * (LY[10][0] - LY[9][0])); pg.screenshot(path='/tmp/karaoke118-mid.png')
    # 一時停止: 位置が動かなければ色も動かない。進めば追随
    a = at(LY[9][0] + 1.0)['done']; b = at(LY[9][0] + 1.0, 500)['done']; chk('位置が止まっているあいだは、色も止まる', a == b, (a, b))
    chk('マイク・採点なし(音声認識の起動 0・採点の表示なし)', pg.evaluate("window.__mic") == 0 and pg.evaluate("document.querySelectorAll('.cue,.heard,.score,.mic').length") == 0, pg.evaluate("window.__mic"))
    chk('エラーなし(曲の最中)', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
    # 出口ボタンで離れる → バンドが消え、通常の枠に戻る
    pg.click('#exitBtn'); pg.wait_for_timeout(600); s = state(pg)
    chk('場面を離れると曲が止まり、バンドの印・前後の行の要素が消える', pg.evaluate("__T.SONG.el") is None and not s['kara'] and s['prev'] is None and s['next'] is None, (s['kara'], s['prev']))
    # もう一度入る → 歌う前は通常枠 → 曲が止まった後(曲なしで先へ進む)も通常枠
    pg.click('.node[data-id=hsong]'); pg.wait_for_timeout(1500); pg.click('button.dq:nth-child(1)'); pg.wait_for_timeout(1500)
    chk('入り直した直後は通常の会話枠(バンドの残りなし)', not state(pg)['kara'])
    chk('エラーなし(全体)', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
    br.close()
print('FAILED: %s' % bad if bad else 'ALL OK')
sys.exit(1 if bad else 0)
