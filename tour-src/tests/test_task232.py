# -*- coding: utf-8 -*-
"""タスク232(恒常テスト・ブラウザ不要): 実機の指摘14項目(BRIEF-222)のうち、232で直したもの。
  キングの依頼 2026-12-14(パック BRIEF-222 を新しい番号 232 で):
   2  設定ボタン: タイトルと羽田は「せってい」付き、海外はアイコンだけ(キングの決定 2026-12-14 18:20)。ルルのヒントの位置の言葉と実際の位置が合う
   13 地図の時刻チップ: 2つ目の時刻(「✈ 〇時 から」)を消して、現地時刻だけ。全都市
   14 カールの場面: 先生とカールを「頭の大きさ」でそろえる(全身の高さではそろえない)。全都市を同じ基準で測る。背景が白く空いている場面は元の場面の背景
  S 設定ボタン(dubai/index.html と15ページ): 羽田(賢者の広間・羽田の地図と場面・発音教室)は文字付き、海外は body.abroad で文字を隠す
  H ヒント: 「せってい」の位置を言うのは羽田の場面(hnd_board_)だけで、そこは文字付き(226 の右上のまま)
  M 地図の時刻チップ: 全14ページの clock() に出発時刻(untilText)・「から」が無い
  C カール: 全14ページ × (先生ルル+その都市の先生) × 4つの窓の大きさ × (1人/2人) で、頭の高さの比が 1.00±0.02・同じ床・重ならない・窓からはみ出さない
  B 背景: 地図の全スポットで、元の場面の絵(無いときはその都市の学校の絵)。白い黒板の教室には戻らない
  見え方(実機の色・大きさの感じ)は実機で確認する(ここでは確かめられない)。
  実行: python3 -I -B tour-src/tests/test_task232.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
from PIL import Image
import teacher_data as TD
import onemap_data as OD
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
PAGES = ['index.html', 'athens/index.html', 'bangkok/index.html', 'doha/index.html', 'frankfurt/index.html', 'honolulu/index.html', 'lisbon/index.html', 'london/index.html',
         'newyork/index.html', 'rome/index.html', 'rovaniemi/index.html', 'singapore/index.html', 'sydney/index.html', 'zurich/index.html']
HT = {p: read('tour/' + p) for p in PAGES}

# ---- S 設定ボタン ----
dub = read('dubai/index.html')
ok('function abSync(){' in dub and 'wbSync();abSync();' in dub, 'S フレームごとに abSync(羽田かどうかで body.abroad を切りかえ)')
m = re.search(r"function abSync\(\)\{var h=([^;]+);", dub)
ok(bool(m) and all(x in m.group(1) for x in ["G.view==='booth'", "MODE==='sage'", "MODE==='hdep'", "MODE==='hret'", "/^hnd/"]), 'S 羽田とみなすのは 発音教室・賢者の広間・羽田の出発/帰り・羽田の場面(hnd_)', m.group(1) if m else '')
ok('body.abroad .setbtn .setlbl{display:none}' in dub, 'S 海外は「せってい」の文字を隠す(アイコンだけ)')
for p in ['tour/' + x for x in PAGES] + ['tour/ending/index.html']:
    h = read(p)
    ok('function abSync(){' in h and 'body.abroad .setbtn .setlbl{display:none}' in h, 'S %s にも同じ切りかえ' % p)
for p in PAGES:
    ok('body.abroad #msg>.setbtn.lb{width:34px;gap:0}' in HT[p], 'S %s 海外の場面の行は 197 の大きさ(アイコン34px)' % p)

# ---- H ヒント ----
hint = read('tour-src/hint211.js')
pos = re.findall(r"\[/\^([a-z_]+)/,'([^']*せってい[^']*)'\]", hint)
ok(len(pos) >= 1 and all(v.startswith('hnd') for v, t in pos), 'H 「せってい」の位置を言うヒントは羽田の場面だけ', pos)
ok(all('右上' in t for v, t in pos), 'H その言葉は「右上」(羽田は文字付きのボタンが右上。226 と同じ位置)', pos)

# ---- M 地図の時刻チップ ----
for p in PAGES:
    h = HT[p]
    i = h.find("TRIP.cityClock()")
    seg = h[max(0, i - 400): i + 300] if i >= 0 else ''
    ok(i >= 0 and 'untilText' not in seg and "' から'" not in seg, 'M %s 地図の時刻チップは現地時刻だけ(出発できる時刻を出さない)' % p)
ok("'✈ '+si.untilText+' から'" not in read('tour-src/onemap.js'), 'M onemap.js に2つ目の時刻の組み立てが残っていない')

# ---- C カール(頭の大きさ) ----
sz = {'lulu': list(Image.open(os.path.join(ART, 'teacher-lulu-v1.png')).size)}
for t in TD.TEACHERS: sz[t['art']] = list(Image.open(os.path.join(ART, t['art'] + '.png')).size)
tf = tempfile.NamedTemporaryFile('w', suffix='.json', delete=False); json.dump(sz, tf); tf.close()
r = subprocess.run(['node', os.path.join(HERE, 'carl232_harness.js'), ROOT, tf.name], capture_output=True, text=True, timeout=600)
os.unlink(tf.name)
try: R = json.loads(r.stdout.strip().splitlines()[-1])
except Exception: R = {'pages': {}}; ok(False, 'C 道具(carl232_harness.js)が動く', r.stderr[-400:])
pay = TD.payload(ROOT)
ok(all(pay['t'][k].get('hd') == TD.HEAD[k] for k in TD.HEAD), 'C 先生の表に頭の高さ hd(teacher_data の HEAD。30人)')
ok("hd:T.hd" in read('tour-src/school208.js'), 'C TEACHER_NOW が hd を返す(カールの画面が読む)')
CARL = {'head': 100, 'top': 28, 'foot': 220, 'l': 52, 'r': 212, 'px': 256}
im = Image.open(os.path.join(ART, 'carl', 'carl-base.png')).convert('RGBA'); bb = im.getchannel('A').getbbox()
ok(im.size == (256, 256) and bb[1] == CARL['top'] and bb[3] == CARL['foot'] and bb[0] == CARL['l'] and bb[2] == CARL['r'], 'C カールの絵の上端・足もと・左右(28・220・52〜212)', (im.size, bb))
worst = 0; bad = []
for p in PAGES:
    P = R['pages'].get(p, {})
    ok(P.get('has') is True and not P.get('errs'), 'C %s carlFitCalc・carlBgFor がある(起動エラーなし)' % p, P.get('errs'))
    ok(P.get('carl', {}).get('head') == 100 and P.get('carl', {}).get('luHead') == 40 and P.get('carl', {}).get('luR') == .64, 'C %s カールの頭100粒・先生ルルの頭40粒・ルルはカールの0.64倍(タスク243)' % p)
    n = 0
    for k, o in (P.get('fit') or {}).items():
        tid, win, lu = k.split('|'); W, H = map(int, win.split('x')); lu = lu == '1'; n += 1
        want = .64 if tid == 'lulu' else 1   # タスク243: 先生ルルの頭はカールの0.64倍(前向きのルルはキングの0.64倍)。大人の先生は1.00倍
        q = o['teachHead'] / o['carlHead']; worst = max(worst, abs(q - want))
        cf = o['fig']['bottom'] + (CARL['px'] - CARL['foot']) / CARL['px'] * o['fig']['h']
        cl = o['fig']['left'] + CARL['l'] / CARL['px'] * o['fig']['w']; cr = o['fig']['left'] + CARL['r'] / CARL['px'] * o['fig']['w']
        ctop = o['fig']['bottom'] + (CARL['px'] - CARL['top']) / CARL['px'] * o['fig']['h']
        e = []
        if abs(q - want) > .02: e.append('頭の比 %.3f(めやす %.2f)' % (q, want))
        if abs(cf - o['lu']['bottom']) > .6: e.append('床がずれる %.1f/%.1f' % (cf, o['lu']['bottom']))
        if cl < -.5 or cr > W + .5 or ctop > H + .5: e.append('カールがはみ出す')
        if o['lu']['bottom'] + o['lu']['h'] > H + .5: e.append('先生がはみ出す')
        if lu and o['lu']['left'] + o['lu']['w'] > cl + .5: e.append('先生とカールが重なる')
        if e: bad.append((p, k, e))
    ok(n >= 2 * 4 * 3, 'C %s 先生ルル+都市の先生 × 4つの窓 × 1人/2人 を測った(%d通り)' % (p, n))
ok(not bad, 'C 全ページ・全先生・全窓で、頭の比(大人の先生1.00・先生ルル0.64)±0.02・同じ床・重ならない・はみ出さない(いちばん外れて %.3f)' % worst, bad[:6])
cj = read('tour-src/carl.js')
ok('ui:carlBuild(dest)' in cj and 'ui:carlBuild(r.dest)' in cj, 'C 遭遇の始まりも、練習のあとも、同じ置き場(行き先の背景)')
ok("carlLuShow" in cj and "CE.lulu=1;carlFit();" in cj, 'C 先生が出てきたら置き直す(カールは右へ。大きさは同じ=217)')

# ---- B 背景 ----
fall = []
for page, maps in OD.PAGES.items():
    key = 'index.html' if page == 'tour' else page + '/index.html'
    bg = R['pages'].get(key, {}).get('bg') or {}
    for city, _ in maps:
        for s in OD.SPOTS[city]:
            b = bg.get(s['id'])
            ok(bool(b) and b['kind'] in ('scene', 'school'), 'B %s %s 背景がある(白い黒板の教室に戻らない)' % (city, s['id']), b)
            if b:
                f = os.path.join(ROOT, 'tour', os.path.normpath(os.path.join(os.path.dirname(key), b['src'])))
                ok(os.path.exists(f), 'B %s %s 背景の絵のファイルがある' % (city, s['id']), b['src'])
                if b['kind'] != 'scene': fall.append('%s:%s' % (city, s['id']))
    nb = bg.get('(行き先なし)')
    ok(bool(nb) and nb['kind'] == 'school', 'B %s 行き先なし(チェックモードから)は学校の絵' % key, nb)
print('INFO 元の場面の絵が無く、学校の絵にしたスポット: %d か所 %s' % (len(fall), ' '.join(fall)))
ok(len(fall) <= 14, 'B 学校の絵にしたスポットは14か所まで(ロヴァニエミ12・ナイロビのホテルの部屋・ホノルルの崖。新しい絵が届いたら減る)', fall)
css = read('tour-src/carl.css')
ok('.ceBg232{' in css and 'background-size:cover' in css and 'background-position:50% 100%' in css, 'B 背景は窓いっぱい(下の床をそろえる)')

# ---- W 文言 ----
for w in ['復習', 'テスト', '測定']:
    ok(w not in re.sub(r'/\*.*?\*/', '', cj, flags=re.S).split('/* ===== タスク232')[-1], 'W カールの画面に「%s」を出さない' % w)
print(('OK %d / %d' % (count[0] - len(fails), count[0])) if not fails else ('FAIL %d / %d' % (len(fails), count[0])))
sys.exit(1 if fails else 0)
