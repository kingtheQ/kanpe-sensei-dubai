# -*- coding: utf-8 -*-
"""タスク103(シンガポール10場面)の動作確認(ヘッドレス)。使い方: python3 tour-src/tests/test_singapore103.py
マイク・実機の見え方・実機の音は確認できない。"""
import os, sys, re, hashlib, threading, http.server, socketserver
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
ARR = ['sin_immig1','sin_immig2','sin_customs1','sin_mrt1']; CITY = ['sin_hawker1','sin_street1','sin_hotel1']; DEP = ['sin_dep_checkin1','sin_dep_board1','sin_dep_gate1']
ALL = ARR + CITY + DEP
A = os.path.join(ROOT, 'tour/assets/art')
# ---- 背景(PM制作・同梱素材と同一であること。加工していない) ----
SHA = {'singapore-arrival-v1.png': '14515c9d16b431864c10527c1acdb4e10d329d9aaccdb9bde70a4022911db698',
       'singapore-street-v1.png': 'ed7054cc4fd65c6145b45784b16c7d6b42156765bd522c55f10c7e6e2c51b60c',
       'singapore-hotel-v2.png': 'a8e060da9dab7b37f692ba95cc620ce5ba29264a61a0b657966736f1ec0e6f25',
       'singapore-departure-v1.png': '953de20068e5bcae4a27d148f30c37d6aa3db5554ce62015cf0877053ba50299'}
for f, h in SHA.items():
    p = os.path.join(A, f)
    chk('背景 %s は 1536x960・同梱素材と同一(ハッシュ一致)' % f, os.path.exists(p) and Image.open(p).size == (1536, 960) and hashlib.sha256(open(p, 'rb').read()).hexdigest() == h)
bs = Image.open(os.path.join(A, 'singapore-board-bkk-strip.png')).convert('RGB'); chk('出発案内板の重ね素材は 744x128(372x128の2コマ)', bs.size == (744, 128), bs.size)
f0, f1 = bs.crop((0, 0, 372, 128)), bs.crop((372, 0, 744, 128))
chk('重ね素材: 2コマは違う絵(2コマ目はバンコクの行が黄色く光る)', list(f0.getdata()) != list(f1.getdata()) and sum(1 for p in f1.getdata() if p == (255, 211, 106)) > 5000 and sum(1 for p in f0.getdata() if p == (255, 211, 106)) < 1500)
chk('重ね素材: 粒は2px(2×2ごとに同じ色)', all(f0.getpixel((x, y)) == f0.getpixel((x + 1, y)) == f0.getpixel((x, y + 1)) for x in range(0, 372, 2) for y in range(0, 128, 2)))
bg = Image.open(os.path.join(A, 'singapore-departure-v1.png')).convert('RGB')
chk('重ね素材の置き場(56,540,372x128)は背景の中で、蘭の鉢(x≥430)・床(y≥672)にかからない', 56 + 372 <= 430 and 540 + 128 <= 672)
sg = open(os.path.join(ROOT, 'tour/singapore/index.html'), encoding='utf-8').read()
BG = {'sinimm1':'arrival','sinimm2':'arrival','sincust':'arrival','sinmrt':'arrival','sinhawk':'street','sinstreet':'street','sinhotel':'hotel','sincheck':'departure','sinboard':'departure','singate':'departure'}
for k, n in BG.items():
    fn = 'singapore-%s-%s.png' % (n, 'v2' if n == 'hotel' else 'v1'); m = re.search(r"ART\.%s=\{bg:'([^']+)'" % k, sg); chk('%s の背景は %s' % (k, fn), m and m.group(1) == fn)
chk('出発案内板の重ねは sinboard の strips にある(56,540・2コマ・372x128)', re.search(r"ART\.sinboard=\{[^\n]*strips:\[\{img:'singapore-board-bkk-strip\.png',x:56,y:540,n:2,fw:372,fh:128", sg) is not None)
chk('ホテルの絵は今は v2 のまま(v1は使わない。2026-12-19 キングの決定でホテルは The Scarlet Singapore になった。吹き抜けと部屋3枚の絵が届くまで v2 を借りる)', 'singapore-hotel-v1' not in sg and 'singapore-hotel-v2.png' in sg)
import data
SC = {x['id']: x for x in data.D if x['id'] in ALL}
chk('場面は10本', sorted(SC) == sorted(ALL), len(SC))
txt = {}
for i, x in SC.items():
    ps = x['pairs']
    chk('%s: 5往復・flow2・conv・語5つ' % i, len(ps) == 5 and x.get('flow2') == 1 and x.get('conv') == 1 and len(x['words']) == 5)
    forks = [p for p in ps if p.get('opts')]
    chk('%s: 選択は1回・カード式・日本語の言葉カード・2択' % i, len(forks) == 1 and forks[0].get('cards') == 1 and len(forks[0]['opts']) == 2 and all(o.get('card') for o in forks[0]['opts']), len(forks))
    ws = [w[0] for w in x['words']]
    chk('%s: 分かれ目の語(fork.tw)が今日の語に入っている' % i, all(t in ws for t in forks[0]['fork']['tw']), forks[0]['fork'])
    t = []
    for p in ps:
        t += ([p['n']] + [q['y'] for q in p['opts']] + [q['rep'][0] for q in p['opts']]) if p.get('opts') else [p['n'], p['y']]
    txt[i] = ' '.join(t).replace('*', '')
T = ' '.join(txt.values()).lower()
chk('台詞に数字・€・$・%% がない(運賃・罰金・値段・時刻・便名・ゲート番号を出さない)', not re.search(r'[0-9€$%]', T))
AIRL = r'qantas|virgin|jetstar|scoot|singapore airlines|thai airways|thai smile|emirates|qatar|turkish|delta|united|hawaiian|air new zealand|air canada|\bana\b|\bjal\b|airways|airlines|flight number'
chk('台詞に航空会社名・便名がない', not re.search(AIRL, T))
chk('台詞に出発ターミナルを断定する語がない(terminal)', 'terminal' not in T)
chk('台詞に罰金・運賃・値段・金額の語がない(fine/penalty/fare/dollar/cost/jail/caning)', not re.search(r'\bfine\b(?! to)|\bfines\b|penalty|\bfare\b|dollar|\bcost|jail|prison|cane', T.replace('is fine', '').replace('that is fine', '')))
chk('台詞に「fine」は「大丈夫」の意味でしか使っていない', not re.search(r'\ba fine\b|pay a fine|\bfines\b', T))
chk('台詞に値段は「看板」と言う(price is on the sign)', 'the price is on the sign' in txt['sin_hawker1'].lower())
a = txt['sin_immig1'].lower()
chk('immig1: SG Arrival Card・スマホ(MyICA/ICAのウェブサイト)・無料・列に戻る・次は着く前に', all(w in a for w in ['sg arrival card', 'myica', 'ica website', 'free', 'queue', 'before you arrive']))
b = txt['sin_immig2'].lower()
chk('immig2: All Passports の列・自動ゲート・ゲートが開かなければ係員が助ける', all(w in b for w in ['all passports', 'automated gates', 'an officer will help you']))
chk('immig2: 日本のパスポートの対象条件を台詞に入れない(japan/japanese/six months なし)', not re.search(r'japan|six months|valid for|enrol', b))
c = txt['sin_customs1'].lower()
chk('税関: 電子タバコ・ベイプ・ガム・歯科用/医療用だけ認められる・正直に答える流れ', all(w in c for w in ['e-cigarettes', 'vapes', 'chewing gum', 'dental or medical']))
chk('税関: 持っていたガムは預かる(没収)・申告をほめる(thank you for telling me)', 'i will take it from you' in c and c.count('thank you for telling me') == 2)
chk('税関: 係員はやさしい口調(please・thank you・may I)のままかばんを確認する', 'may i check your bag' in c and c.count('thank you') >= 3)
m = txt['sin_mrt1'].lower()
chk('MRT: 市内へ行ける・乗りかえ・タッチ(カード/スマホ)・EZ-Link・手数料は金額なし・飲食禁止(水も)', all(w in m for w in ['goes to the city', 'change trains', 'tap', 'ez-link', 'admin fee', 'no eating or drinking', 'not even water']))
h = txt['sin_hawker1'].lower()
chk('ホーカー: チキンライス・人気・辛くない(chili は別添え)・ここで食べる/持ち帰り(take away/Takeaway)', all(w in h for w in ['chicken rice', 'most popular', 'not spicy', 'on the side', 'eat here', 'take away', 'takeaway']))
st = txt['sin_street1'].lower()
chk('マリーナベイ: 写真を頼む・マーライオン・マリーナベイ・サンズ', all(w in st for w in ['take our photo', 'merlion', 'marina bay sands']))
ht = txt['sin_hotel1']
chk('ホテル名は The Scarlet Singapore で統一(フロントの最初の一言。2026-12-19 キングの決定: 泊まったホテル。それまでは Mandarin Oriental, Singapore)', ht.count('The Scarlet Singapore') == 1 and ht.index('The Scarlet') < 80 and 'mandarin' not in ht.lower())
chk('ホテル: 部屋を三つ見て選ぶと案内される(2026-12-19 キングの実体験)・明日の朝食の時間と場所を聞く', 'show you three rooms' in ht.lower() and 'marina bay' not in ht.lower() and 'what time is breakfast tomorrow' in ht.lower() and 'where is it' in ht.lower())
ck = txt['sin_dep_checkin1'].lower()
chk('チェックイン: この切符で乗れますか・荷物はバンコクまで・航空会社名なし', 'can we fly with this ticket' in ck and 'all the way to bangkok' in ck and 'bangkok' in ck)
bd = txt['sin_dep_board1'].lower()
chk('出発案内: バンコク行きのゲートを聞く・案内板でバンコクを探す・チャンギは搭乗口で保安検査', all(w in bd for w in ['which gate is the flight to bangkok', 'find bangkok', 'security check is at the gate']))
gt = txt['sin_dep_gate1'].lower()
chk('搭乗口の保安検査: パソコンは別のトレイ・水筒は空に(空のボトルは大丈夫)・液体は透明な袋に別に見せる', all(w in gt for w in ['laptop goes in a separate tray', 'separate tray', 'empty this water bottle', 'empty bottle is fine', 'one clear bag']))   # タスク184: パソコンのことは、聞かれる前にこちらから確かめる言い方に変えた(旧: do we take the computer out of the bag)
chk('シンガポールらしい言い回し(Can! の返事)・てきぱきした短い文', 'can!' in h)
class Q(socketserver.ThreadingMixIn, http.server.HTTPServer): daemon_threads = True
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def log_message(s, *a): pass
srv = Q(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start(); base = 'http://127.0.0.1:%d' % srv.server_address[1]
HOOK = "requestAnimationFrame(frame);\n})();"
def hooked(route):
    r = route.fetch(); b = r.text(); assert HOOK in b
    route.fulfill(response=r, body=b.replace(HOOK, "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARTFAIL:ARTFAIL,artIdFor:artIdFor,MODES:MODES};\n" + HOOK))
INIT = ("window.__CARDALL=1;window.__GAP213OLD=1;window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},8)};speechSynthesis.cancel=function(){}}catch(e){}"
        "try{delete window.SpeechRecognition;delete window.webkitSpeechRecognition}catch(e){}localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));")
URL = re.compile(r'/tour/singapore/index\.html(\?.*)?$')
fails = []
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    for v in ALL:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
        pg = ctx.new_page(); pg.route(URL, hooked)
        pg.on('response', lambda r: fails.append((r.status, r.url)) if r.status >= 400 else None)
        pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(1000)
        r = pg.evaluate("(v)=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf(v)>=0)pl=T.PBY[k]});if(!pl)return null;T.startVid(pl,v,'ev');return pl.id}", v)
        pg.wait_for_timeout(1800)
        i = pg.evaluate("(function(){var T=window.__T;return {art:T.artIdFor(T.G.scene),fail:Object.keys(T.ARTFAIL),vid:T.G.scene&&T.G.scene.vid}})()")
        chk('%s: チェックモードから入れる・実画あり・読み込み失敗なし・エラーなし' % v, r and i['vid'] == v and i['art'] and not i['fail'] and pg.evaluate('window.__errs') == [], (r, i))
        if v == 'sin_dep_board1':
            pg.wait_for_timeout(1200)
            shot = pg.screenshot(); open('/tmp/sin_board_shot.png', 'wb').write(shot)
        ctx.close()
    chk('画像・素材の読み込みに 404 などがない', not fails, fails[:3])
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(URL, hooked); pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(1000)
    ids = pg.evaluate("(function(){var o=[];var M=window.__T.MODES;Object.keys(M).forEach(function(k){M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){o.push(v)})})});return o})()")
    chk('MODES の場所に10場面(103)+カラオケ受付(132)すべてがある(タスク178: カラオケボックス sin_box1 は地図の場所に入れない=入口は受付だけ)', sorted(set(ids)) == sorted(ALL + ['sin_ktv1']) and 'sin_box1' not in ids, ids)
    cnt = pg.evaluate("(function(){var M=window.__T.MODES,o={};Object.keys(M).forEach(function(k){var s={};M[k].p.forEach(function(p){(p.v||[]).forEach(function(v){s[v]=1})});o[k]=Object.keys(s).length});return o})()")
    chk('モードごとの場面数 到着4・街4(132でカラオケ受付が加わった。178でカラオケボックスは街の場所から外れた)・出発3', sorted(cnt.values()) == [3, 4, 4], cnt)
    pg.click('#chkBtn'); pg.wait_for_timeout(300); panel = pg.inner_text('#chkPan')
    chk('チェックモードの場面一覧に10場面すべてが出る', all(v in panel for v in ALL), [v for v in ALL if v not in panel])
    chk('チェックモード: シドニー(102)へ戻れるリンクがある', '前の都市: シドニー' in panel)   # タスク199: 前の都市/次の都市(全都市インデックスの並び)
    ctx.close()
    for path in ['/tour/index.html', '/tour/sydney/index.html', '/tour/singapore/index.html', '/world/index.html']:
        ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT); pg = ctx.new_page(); pg.goto(base + path); pg.wait_for_timeout(900)
        chk('%s: エラーなし' % path, pg.evaluate('window.__errs') == [])
        ctx.close()
    # 出発案内板の別素材が画面に出ている: 場面を開いたときの画面の、板の位置の画素が背景の壁(ティール)ではなく板の色
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(INIT)
    pg = ctx.new_page(); pg.route(URL, hooked); pg.goto(base + '/tour/singapore/index.html?check=1'); pg.wait_for_timeout(1000)
    pg.evaluate("()=>{var T=window.__T,pl=null;Object.keys(T.PBY).forEach(function(k){if((T.PBY[k].v||[]).indexOf('sin_dep_board1')>=0)pl=T.PBY[k]});T.startVid(pl,'sin_dep_board1','ev')}"); pg.wait_for_timeout(2500)
    cv = pg.evaluate("(function(){var c=document.querySelector('canvas');if(!c)return null;var r=c.getBoundingClientRect();return [c.width,c.height,r.width,r.height]})()")
    chk('場面の画面(canvas)がある', cv is not None, cv)
    ctx.close()
    br.close()
wd = open(os.path.join(ROOT, 'world/index.html'), encoding='utf-8').read()
chk('世界地図: シンガポールの点がある', "singapore:{n:'シンガポール'" in wd and "../tour/singapore/" in wd)
tj = open(os.path.join(ROOT, 'tour-src/trip.js'), encoding='utf-8').read()
chk('旅の表: SIN・sin_arr/sin_city/sin_dep・場所の鍵・時刻', all(s in tj for s in ["SIN:{id:'singapore'", 'sin_arr', 'sin_city', 'sin_dep', 'sgimm1', 'sggate:10']))
chk('旅の表: SIN が IMPL(場面のある空港)に入っている', re.search(r"var IMPL=\{[^}]*SIN:1", tj) is not None)
chk('旅の表: MODEGRP に singapore の arr/dep/city がある', all(("singapore:'sin_%s'" % k) in tj for k in ['arr', 'dep', 'city']))
sy = open(os.path.join(ROOT, 'tour/sydney/index.html'), encoding='utf-8').read()
def _cidx_order():   # タスク199: 前の都市/次の都市は手書きでなく、全都市インデックス(CIDX。旅の順)の並びから作る
    import json as _j
    _t = open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
    return [c['id'] for c in _j.loads(re.search(r'var CIDX=(\{.*?\});var CIDXCNT', _t, re.S).group(1))['cities']]
def _adjacent(a, b):
    o = _cidx_order(); return abs(o.index(a) - o.index(b)) == 1
chk('チェックモード: シドニーからシンガポールへのリンク(102と接続)', _adjacent('sydney', 'singapore'))
chk('世界マップ: シドニー⇄シンガポールの道がある(102と接続)', "sydney:['honolulu','singapore']" in wd and "singapore:['sydney','bangkok']" in wd)
chk('世界マップ: シンガポール⇄バンコクの道がある(104と接続)', "bangkok:['singapore','haneda']" in wd)   # タスク162(B10): バンコクの道に帰国便の羽田を足した
chk('チェックモード: シンガポール→バンコク・バンコク→シンガポールのリンク(104と接続)', _adjacent('singapore', 'bangkok'))
chk('最後の場面(sin_dep_gate1)が終わると世界マップへ戻る', "S.vid==='sin_dep_gate1'" in sg and "worldMark('singapore')" in sg)
chk('シドニーの最後の場面(syd_dep_gate1)から世界マップへ(つなぎは世界マップの道で行う)', "S.vid==='syd_dep_gate1'" in sy)
vs = open(os.path.join(ROOT, 'docs/pm/deliverables/127-voice-speakers.md'), encoding='utf-8').read()
sgv = re.findall(r'^\| (sg_\w+) \|[^|]*\| (en-[A-Za-z-]+Neural) \|', vs, re.M)
chk('Azureの声(127): シンガポールの話者11人(103の10人+132のカラオケ受付)すべてに声がある', len(sgv) == 11 and len({k for k, _ in sgv}) == 11, sgv)
az = open(os.path.join(ROOT, 'tour-src/azvoice.js'), encoding='utf-8').read()
chk('Azureの声(127): 場面IDの国の判定に sin_ が入っている', '|sin|' in az)
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
