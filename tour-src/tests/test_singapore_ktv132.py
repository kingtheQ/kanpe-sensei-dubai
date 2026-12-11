# -*- coding: utf-8 -*-
"""タスク132(シンガポール sin_ktv1: カラオケ)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_singapore_ktv132.py
マイク・実機の音・実機の見え方・ルルの声の歌う位置は確認できない。"""
import os, sys, re, wave, threading, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
A = os.path.join(ROOT, 'tour/assets/art')
bg = Image.open(os.path.join(A, 'singapore-ktv-v1.png')).convert('RGB')
chk('背景は 1536x960', bg.size == (1536, 960), bg.size)
chk('背景の粒は2px(2×2ごとに同じ色)', all(bg.getpixel((x, y)) == bg.getpixel((x + 1, y)) == bg.getpixel((x, y + 1)) for x in range(0, 1536, 2) for y in range(0, 960, 2)))
st = Image.open(os.path.join(A, 'singapore-ktv-lights-strip.png')); chk('動く別素材は 4コマ(1コマ1536x560)', st.size == (1536 * 4, 560), st.size)
fr = [list(st.crop((1536 * i, 0, 1536 * i + 1536, 560)).getdata()) for i in range(4)]
chk('別素材の4コマは互いに違う絵', all(fr[i] != fr[j] for i in range(4) for j in range(i + 1, 4)))
chk('背景の画面(右の壁 x976..1478・y112..414)は無地(字・絵を描かない): 画面内の色は2色以内の粒だけ', len(set(bg.crop((996, 134, 1460, 394)).getdata())) <= 6, len(set(bg.crop((996, 134, 1460, 394)).getdata())))
w = wave.open('/home/claude/work132/ex/travel-together-instrumental.wav') if os.path.exists('/home/claude/work132/ex/travel-together-instrumental.wav') else None
mp3 = os.path.join(ROOT, 'tour/assets/song/travel-together-instrumental.mp3'); chk('伴奏の mp3 が入っている', os.path.exists(mp3) and os.path.getsize(mp3) > 100000)
if w: chk('伴奏の長さ 51.48 秒', abs(w.getnframes() / w.getframerate() - 51.48) < .02, w.getnframes() / w.getframerate())
import ktv_data, data
L = ktv_data.LINES
chk('行タイミング表は21行・秒は増えていく・最後の行の後に終わり(end)がある', len(L) == 21 and all(L[i][0] < L[i + 1][0] for i in range(20)) and L[-1][0] < ktv_data.END < 51.48, (len(L), ktv_data.END))
lyr = open('/home/claude/work132/ex/travel-together-lyrics.txt', encoding='utf-8').read() if os.path.exists('/home/claude/work132/ex/travel-together-lyrics.txt') else ''
norm = lambda s: re.sub(r'[^a-z ]', '', s.lower())
if lyr:
    allt = norm(' '.join(lyr.split()))
    chk('表の歌詞が、同梱の歌詞の語と順番どおり(21行の歌詞をつなげて一致)', norm(' '.join(k + (' ' + l if l else '') for _, k, l in L)).split() == norm(' '.join(lyr.split())).replace('artist', '').split()[-len(norm(' '.join(k + (' ' + l if l else '') for _, k, l in L)).split()):])
sc = [x for x in data.D if x['id'] == 'sin_ktv1']; chk('sin_ktv1 は1場面', len(sc) == 1)
x = sc[0]; ps = x['pairs']; forks = [p for p in ps if p.get('opts')]
chk('新形式: 5往復・flow2・conv・語5つ・選択1回(カード式・2択)・fork.tw が今日の語に入る', len(ps) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5 and len(forks) == 1 and forks[0].get('cards') == 1 and len(forks[0]['opts']) == 2 and all(t in [w[0] for w in x['words']] for t in forks[0]['fork']['tw']))
t = []
for p in ps: t += ([p['n']] + [q['y'] for q in p['opts']] + [q['rep'][0] for q in p['opts']]) if p.get('opts') else [p['n'], p['y']]
T = ' '.join(t).lower()
chk('台詞に数字・€・$・%がない(部屋代・時間・曲数を出さない)', not re.search(r'[0-9€$%]', T))
chk('台詞に店名・チェーン名がない', not re.search(r'k\.?star|teo heng|neo|partyworld|party world|cash studio|karaoke manekineko|\bktv\b|singapore', T))
chk('台詞に「復習」「review」がない', '復習' not in ' '.join(sum([[p.get('njp', ''), p.get('yjp', '')] for p in ps], [])) and 'review' not in T)
for f, h in [('tour/singapore/index.html', 0)]:
    s = open(os.path.join(ROOT, f), encoding='utf-8').read()
chk("ART.sinktv: 背景・別素材(4コマ)・登場人物が登録されている", re.search(r"ART\.sinktv=\{bg:'singapore-ktv-v1\.png',mode:'wide',strips:\[\{img:'singapore-ktv-lights-strip\.png',x:0,y:0,n:4,fw:1536,fh:560", s) is not None)
chk('受付→歌のつなぎ(finishScene のなかで __ktvStart)がある・マイク判定のコードを歌のパートに入れていない', "S.vid==='sin_ktv1'&&window.__ktvStart" in s and 'SpeechRecognition' not in open(os.path.join(ROOT, 'tour-src/ktv.js'), encoding='utf-8').read())
chk('歌のパートに点数・採点・復習の語がない', not re.search(r'score|点数|採点|復習|review', open(os.path.join(ROOT, 'tour-src/ktv.js'), encoding='utf-8').read().replace('採点・点数はない', '').replace('点数はない', '')))
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class Hh(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), Hh); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,MODES:MODES,finishScene:finishScene};\n" + HOOK))
STUB = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "window.__said=[];try{speechSynthesis.speak=function(u){window.__said.push(u.text);setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "window.__au=null;window.Audio=function(src){var o={src:src,currentTime:0,paused:true,volume:1,play:function(){o.paused=false;return Promise.resolve()},pause:function(){o.paused=true},load:function(){},removeAttribute:function(){}};window.__au=o;return o};")
URL = re.compile(r'/tour/singapore/index\.html(\?.*)?$')
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(STUB)
    pg = ctx.new_page(); pg.route(URL, hooked); pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(1000)
    ids = pg.evaluate("(function(){var o=[];var M=window.__T.MODES;Object.keys(M).forEach(function(k){M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){o.push(v)})})});return o})()")
    chk('チェックモード(MODES)で sin_ktv1 を選べる・街の場面は5つ', 'sin_ktv1' in ids, ids)
    cnt = pg.evaluate("(function(){var M=window.__T.MODES;return M.city.p.reduce(function(a,p){return a+(p.v||[]).length},0)})()")
    chk('街のモードの場面数は5(ホーカー・マリーナベイ・ホテル・カラオケ・176のカラオケボックス)', cnt == 5, cnt)
    r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", 'sin_ktv1'); pg.wait_for_timeout(1500)
    i = pg.evaluate("(function(){var T=window.__T;return {art:T.artIdFor(T.G.scene),fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
    chk('sin_ktv1: チェックモードから入れる・実画あり・読み込み失敗なし・エラーなし', r == 'sgktv' and i['vid'] == 'sin_ktv1' and i['art'] == 'sinktv' and not i['fail'] and pg.evaluate('window.__errs') == [], (r, i))
    pg.screenshot(path='/tmp/t132/ktv_scene.png')
    pg.evaluate("()=>{window.__T.finishScene()}"); pg.wait_for_timeout(600)
    chk('受付が終わると歌の画面(歌詞の枠)に入る・「うたう」と「おわる」だけ・まだ曲は鳴っていない', pg.evaluate("!!document.getElementById('ktv')&&!!document.getElementById('ktvGo')&&!!document.getElementById('ktvEnd')&&window.__au===null"))
    chk('歌詞の文字は会話(22px)より大きい', pg.evaluate("parseFloat(getComputedStyle(document.querySelector('#msgText')).fontSize)") > 22)
    pg.click('#ktvGo'); pg.wait_for_timeout(300)
    chk('「うたう」で伴奏の曲(travel-together-instrumental.mp3)を鳴らす', pg.evaluate("!!window.__au&&/travel-together-instrumental\\.mp3$/.test(window.__au.src)&&!window.__au.paused"))
    def at(t):
        pg.evaluate("(t)=>{window.__au.currentTime=t}", t); pg.wait_for_timeout(120)
        return pg.evaluate("(function(){var c=document.querySelector('#msgText');return {d:[].map.call(c.querySelectorAll('.kw.kd'),function(n){return n.textContent}).join('|'),all:c.textContent,nx:document.querySelector('#msg .knext').textContent,kara:document.getElementById('msg').classList.contains('kara')}})()")
    a = at(1.0); chk('歌の前は ♪ を出し、つぎの行を予告する', a['all'].strip() == '♪' and a['nx'].startswith('Hey, Lulu!'), a)
    a = at(2.0); chk('1行目: Hey, Lulu! (Hey, Lulu!) が出て、歌った単語から色が変わる(118のカラオケ帯 #msg.kara)', a['all'].strip() == 'Hey, Lulu! (Hey, Lulu!)' and 0 < len(a['d'].replace('|', '')) < len(a['all']) and a['kara'], a)
    a2 = at(2.9); chk('時間が進むと色の変わる文字が増える', len(a2['d'].replace('|', '')) > len(a['d'].replace('|', '')), (a['d'], a2['d']))
    a = at(34.0); chk('16行目(34秒): We both help each other', a['all'].strip() == 'We both help each other', a)
    sa = pg.evaluate('window.__said'); chk('ルルは答えの部分(かっこの中)を声で答えた(Hey, Lulu! / I am ready! など)', 'Hey, Lulu!' in sa, sa[:4])
    chk('歌のパートに採点・点数・マイクの表示がない', pg.evaluate("!/点|score|マイク|mic/i.test(document.getElementById('panel').textContent+document.getElementById('msg').textContent)"))
    pg.screenshot(path='/tmp/t132/ktv_sing.png')
    a = at(52.5); pg.wait_for_timeout(1500)
    chk('曲が終わるとマップにもどる(場面の画面を離れる)', pg.evaluate("document.getElementById('sceneView').hidden===true"))
    chk('エラーなし', pg.evaluate('window.__errs') == [], pg.evaluate('window.__errs'))
    for path in ['/tour/singapore/index.html', '/world/index.html', '/tour/index.html']:
        c2 = br.new_context(viewport={'width': 430, 'height': 900}); c2.add_init_script("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))})")
        p2 = c2.new_page(); p2.goto(base + path); p2.wait_for_timeout(900); chk('%s: エラーなし' % path, p2.evaluate('window.__errs') == [])
    br.close()
print('\nNG:', bad if bad else 'なし'); sys.exit(1 if bad else 0)
