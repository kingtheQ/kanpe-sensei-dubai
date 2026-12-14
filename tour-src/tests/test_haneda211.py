# -*- coding: utf-8 -*-
"""タスク211(羽田の日本語チュートリアルと賢者の声・UI修正)の恒常テスト。使い方: python3 tour-src/tests/test_haneda211.py
 ブラウザは使わない(ページの中身を読む静的な確認と、node で関数を動かす確認)。先に python3 tour-src/build.py をしておくこと。
 A. 聞き返し: 画面の文「Sorry, ○○?」と声の文が同じ1か所(clarLine)から作られ、紫の単語まで発音する(全ページ・話者本人の声)
 B. 賢者: 逆再生の声をやめ、英語(ふつうの声・ゆっくり)＋日本語字幕。1行ごとの Next ボタンがない。音声に合わせて自動で進み、タップでも進む
 C. オープニング: 機械の読み上げ(speechSynthesis)をやめて、声なしの字幕だけ。文は短い
 D. マイク: 四角い枠のマイクボタンをやめ、大きなマイクのイラストがボタン。話す時に光る。マイクが2つ出ない(宣言のマイク・耳学のマイク印・自由会話の列のマイク)
 E. 「復習」「テスト」「測定」が画面に出る文字に無い(コメントは除く)。点検モードにも同じ点検がある
 F. 羽田の場面ごとの日本語ヒント(チェックイン=発音のやり方、保安検査=ヘルプ など)。羽田の場面だけ"""
import os, sys, re, json, glob, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def node(js):
    r = subprocess.run(['node', '-e', js], capture_output=True, text=True, timeout=60)
    return r.stdout.strip(), r.returncode, r.stderr.strip()[:300]
def strip(s):   # コメントを除いた、画面に出うる部分
    s = re.sub(r'<!--.*?-->', '', s, flags=re.S)
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    s = re.sub(r'(?<![:\'"\\])//[^\n]*', '', s)
    return s
NG = ['復習', 'テスト', '測定']
TOUR = sorted(glob.glob(os.path.join(ROOT, 'tour', '*', 'index.html'))) + [os.path.join(ROOT, 'tour', 'index.html')]
PLAY = [p for p in TOUR if not re.search(r'/(maptest|ending)/', p)]   # 会話(マイク)がある都市のページ
PG = dict((os.path.relpath(p, ROOT), open(p, encoding='utf-8').read()) for p in TOUR)
HUB = PG['tour/index.html']

# ---------- A. 聞き返し ----------
dub = rd('dubai/index.html')
m = re.search(r"var CLAR_PRE='([^']*)';\s*function clarLine\(heard\)\{return CLAR_PRE\+heard\+'\?'\}", dub)
chk('A 聞き返しの文は clarLine() の1か所で作る', bool(m))
chk('A 画面: 「Sorry, 」のあとに紫(.clw)の単語', re.search(r"msgText\.appendChild\(document\.createTextNode\(CLAR_PRE\)\);\s*msgText\.appendChild\(el\('span','clw',heard\+'\?'\)\)", dub) is not None)
chk('A 声: clarLine(heard) を読む(以前の「Sorry?」だけではない)', "say(clarLine(heard),.9,G.scene.pitch," in dub and 'CLAR_SAY' not in strip(dub))
if m:
    out, rc, err = node("var CLAR_PRE=%s;function clarLine(heard){return CLAR_PRE+heard+'?'}var h='trying';var shown=CLAR_PRE+h+'?';console.log(JSON.stringify([clarLine(h),shown]))" % json.dumps(m.group(1)))
    v = json.loads(out) if rc == 0 else None
    chk('A 「trying」の聞き返し: 声も画面も「Sorry, trying?」', v == ['Sorry, trying?', 'Sorry, trying?'], v or err)
for p in PLAY:
    k = os.path.relpath(p, ROOT); h = PG[k]
    chk('A %s: 聞き返しは話者本人の声で全文(sayNpc(clarLine(heard))' % k, 'sayNpc(clarLine(heard),' in h and "'Sorry?'" not in strip(h))
chk('A 聞き返しの声を出す場所は1か所だけ(全場面が同じ仕組み)', len(re.findall(r'onClarify\(', strip(dub))) == 2 and dub.count("'clw'") == 1)

# ---------- B. 賢者 ----------
import window_data as W
R = W.rev_js()
chk('B 賢者の台詞: 英語(声)と日本語(字幕)が両方ある', bool(R) and all(x.get('en') and x.get('jp') for x in R), len(R))
m = re.search(r'var REVLINES=(\[.*?\]);', HUB)
chk('B ページに賢者の英語と字幕が入っている', bool(m) and json.loads(m.group(1)) == R)
wj = open(os.path.join(SRC, 'window.js'), encoding='utf-8').read()
rv = wj[wj.index('function revScene(S){'):wj.index('S.revNext=next;show()}')]   # 賢者の場面の本体
chk('B 逆再生の声の部品がない(REVBASE・revPlay・逆再生の音声ファイル)', not re.search(r'REVBASE|revPlay|sage-rev', strip(HUB)))
import glob
chk('B キング決定(2026-12-13): 逆再生の音声ファイル(sage_rev_*.mp3)は削除し、どこからも指さない', not glob.glob(os.path.join(ROOT, 'tour', 'assets', 'snd', 'sage_rev_*')) and 'sage_rev_' not in open(os.path.join(SRC, 'window_data.py'), encoding='utf-8').read() and 'sage_rev_' not in HUB)
chk('B キング決定(2026-12-13): 賢者は5行とも英語で読む(208の5行目も)', len(R) == 5 and all(x.get('en') for x in R))
chk('B 1行ごとの Next ボタンがない', 'rvnext' not in HUB and 'Next' not in rv and "el('button'" not in rv)
chk('B 賢者はふつうの英語を賢者の声で読む(say(L.en,…,\'sage\'))', "say(L.en,REV211.rate,1,function(){after(REV211.gap)},'sage')" in wj and 'REV211={rate:.85' in wj)
chk('B 音声が終わったら自動で次へ／声が出ないときも時間で進む', 'function(){after(REV211.gap)}' in rv and 'guard=setTimeout(function(){after(0)}' in rv and 'tm=setTimeout(function(){if(i===my)next()},revMs(L))' in rv)
chk('B タップで次へ(吹き出しを押す)', "S.revNext" in HUB and re.search(r"phase==='rev'.{0,80}revNext", HUB) is not None)
out, rc, err = node("var REV211={rate:.85,gap:650,min:2600,perCh:140,max:16000};" + re.search(r'function revMs\(L\)\{[^\n]*\}', wj).group(0) +
                    ";console.log(JSON.stringify([revMs({jp:'あ'}),revMs({jp:'あ'.repeat(30)}),revMs({jp:'あ'.repeat(500)})]))")
v = json.loads(out) if rc == 0 else None
chk('B 字幕を出しておく時間: 短い行でも2.6秒・長い行は長く・上限16秒(さらっと流れる)', v == [2600, 4200, 16000], v or err)

# ---------- C. オープニング ----------
wd = rd('world/index.html')
a = wd.index('/* ---------- オープニングの説明'); b = wd.index("window.addEventListener('pagehide',stopOpeningNarration);")
blk = strip(wd[a:b])
chk('C 説明は機械の読み上げを使わない(speechSynthesis・SpeechSynthesisUtterance なし)', 'SpeechSynthesisUtterance' not in blk and 'speechSynthesis.speak' not in blk and '.speak(' not in blk)
m = re.search(r'var OPENING_LINES=\[(.*?)\];', wd, re.S)
L = re.findall(r"'([^']*)'", m.group(1)) if m else []
chk('C 説明は短い(6行以内・合計140字以内。以前は約300字)', 0 < len(L) <= 6 and sum(len(x) for x in L) <= 140, (len(L), sum(len(x) for x in L)))
chk('C 字幕の場所(#narrSub)があり、スクリプトより前にある', 'id="narrSub"' in wd and wd.index('id="narrSub"') < wd.index('<script>'))
chk('C 「すすむ」の上のスピーカー印(🔊)は外した／設定のボタンは「せつめいを みる」', '🔊' not in wd and 'せつめいを みる' in wd and 'せつめいを きく' not in strip(wd))
chk('C 字幕はタップで次へ・時間で進む・止めたら消える', "NARR.next()" in wd and 'NARR.tm=setTimeout(nxt,narrMs(t))' in wd and "box.hidden=true" in blk)

# ---------- D. マイク ----------
css = open(os.path.join(SRC, 'ui211.css'), encoding='utf-8').read()
for p in PLAY:
    k = os.path.relpath(p, ROOT); h = PG[k]
    chk('D %s: マイクは枠・背景・影なしのイラスト(88px)' % k, '#micFab{width:88px;height:88px;background:none;border:0;border-radius:0;box-shadow:none;padding:0}' in h)
    chk('D %s: 大きなマイクの絵(mic-large-v1.png)をボタンにのせる' % k, "im.className='mic211'" in h and "+'mic-large-v1.png'" in h)
    chk('D %s: 話す時(live)に光る' % k, re.search(r'#micFab\.live \.mic211,#micFab\.live canvas\{filter:drop-shadow\(0 0 6px #ffe600\)', h) is not None)
    # タスク213(キング実機 2026-12-14「マイクの位置は下に」): 場面の絵の右下(stage211)はやめ、カンペのカードの右下(なければ画面の右下)へ。詳しくは test_task213.py
    chk('D %s: 置き場所はいつも画面の右下(213で場面の絵の右下 stage211 をやめ、キング追加で固定の場所 fix213 にした)' % k, "if(stage211(b)){" not in h and "function place(t,b){if(fix213(b))return;document.body.classList.remove('micstage');" in h)
    chk('D %s: 耳学のカードの小さなマイク印を出さない' % k, 'lb.appendChild(MICFAB.icon())' not in h)
chk('D 宣言の場面で2つ目のマイクを出さない(declMic は絵のマイクにまかせる)', "declMicOff();if(typeof MICFAB!=='undefined')return;" in HUB)
ft = open(os.path.join(SRC, 'freetalk.js'), encoding='utf-8').read()
chk('D 自由会話: 列のマイクは見せず、絵のマイクが押す', "el('div','row microw mic211row')" in ft and '.ftbox .row.mic211row>.btn:not(.sub){display:none}' in css)
chk('D グアム編・ドバイ編(dubai/)の四角いマイクはそのまま(決まり: 旧カンペUIは変えない)', 'border:4px solid var(--brown)' in dub and 'mic211' not in dub)
chk('D マイクの絵の素材がある', os.path.exists(os.path.join(ROOT, 'tour', 'assets', 'art', 'mic-large-v1.png')))

# ---------- E. 3語 ----------
pages = sorted(glob.glob(os.path.join(ROOT, 'world', 'index.html')) + TOUR + [os.path.join(ROOT, 'index.html')])
hits = []
for p in pages:
    s = strip(open(p, encoding='utf-8').read())
    for w in NG:
        for mm in re.finditer(w, s):
            hits.append('%s:%s:%s' % (os.path.relpath(p, ROOT), w, s[max(0, mm.start() - 30):mm.end() + 20].replace('\n', ' ')))
chk('E 「復習」「テスト」「測定」が画面に出る文字に無い(%dページ)' % len(pages), not hits, hits[:5])
ck = open(os.path.join(SRC, 'check.js'), encoding='utf-8').read()
m = re.search(r"var NG211=(\[[^\]]*\]);", ck)
out, rc, err = node('console.log(JSON.stringify(%s))' % m.group(1)) if m else ('', 1, 'no NG211')
chk('E 点検モードに「表に出さない3語の点検」がある(3語を文字コードで持つ)', rc == 0 and json.loads(out) == NG and 'ng211sec()' in ck and 'ng211scan' in HUB, out or err)

# ---------- F. 羽田のヒント ----------
hj = open(os.path.join(SRC, 'hint211.js'), encoding='utf-8').read()
import data
ids = [x['id'] for x in data.D if x['id'].startswith('hnd_')]
out, rc, err = node(hj.replace('el(', 'void(') + ';console.log(JSON.stringify(%s.map(function(v){return [v,hint211For(v)]})))' % json.dumps(ids + ['nbo_immig1', 'doh_bag1']))
H = dict(json.loads(out)) if rc == 0 else {}
chk('F ヒントを動かせる', rc == 0, err)
want = {'hnd_checkin_': 'マイク', 'hnd_sec': 'ヘルプ', 'hnd_exit': 'おてほん', 'hnd_gate_': 'すみません', 'hnd_board_': 'せってい', 'hnd_plane_': '英語'}   # タスク223: 羽田のスタッフは日本語なので、聞き返しは「すみません、○○ ですか？」
for pre, w in want.items():
    vs = [v for v in ids if v.startswith(pre)]
    chk('F %s*: ヒントがあり「%s」の話' % (pre, w), bool(vs) and all(w in H.get(v, '') for v in vs), vs)
chk('F 海外の場面にはヒントを出さない', H.get('nbo_immig1') == '' and H.get('doh_bag1') == '')
chk('F ヒントは1場面に1つずつ(全部ちがう文)', len(set(t for t in H.values() if t)) == len(want))
chk('F ヒントの文に3語が無い', not any(w in t for t in H.values() for w in NG))
chk('F ヒントは GO！の上に、その場所の1回目だけ出る', 'if(!sk190){hint211(S);panel.appendChild(b);' in HUB and 'hint211(' not in ''.join(v for k, v in PG.items() if k != 'tour/index.html'))

print()
print('NG %d件' % len(bad) if bad else '全部OK')
sys.exit(1 if bad else 0)
