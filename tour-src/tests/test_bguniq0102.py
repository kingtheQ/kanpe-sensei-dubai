# -*- coding: utf-8 -*-
"""2027-01-02 場所ごとの背景の置き場(スロット)の恒常テスト(ブラウザなし)。
  絵のファイルが無ければ今までの絵のまま・ページに何も足さない / 決まった名前で置くだけで、その場面だけに入る / 全部そろえば使い回しが0
使い方: python3 tour-src/tests/test_bguniq0102.py"""
import glob, json, os, re, shutil, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC); sys.path.insert(0, SRC)
import bguniq0102_data as D
G = D._m; SL = G.SLOTS; bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
rd = lambda p: open(os.path.join(ROOT, p), encoding='utf-8').read()
art = rd('tour-src/art.js'); marks = re.findall(r'/\*BGUNIQ0102[AB] [^\n]*\*/\n', art); V = [v for q in SL for v in q['vids']]
chk('1 置き場は78枚・92場面。名前・キー・場面idに重なりなし', len(SL) == 78 and len(V) == 92 == len(set(V)) and len({q['bg'] for q in SL}) == len({q['key'] for q in SL}) == 78, (len(SL), len(V)))
chk('2 おちゃへの説明が全部にある(優先1〜3・場所・要る絵・下絵のキー)', set(G.DOC) == {q['key'] for q in SL} and all(len(d) == 4 and d[0] in (1, 2, 3) and all(d[1:]) for d in G.DOC.values()))
pages = {p: rd(p) for p in ['tour/index.html'] + [os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, 'tour/*/index.html'))]}
al = '\n'.join(pages.values())
chk('3 場面idは全部ゲームにある', not [v for v in V if v not in al], [v for v in V if v not in al][:5])
chk('4 art.js の印は2つ(ぬけも二重もない)', len(marks) == 2)
with tempfile.TemporaryDirectory() as t:
    chk('5 絵が1枚も無ければ、art.js は印の行が消えるだけ', G.fill(art, t) == art.replace(marks[0], '').replace(marks[1], '') and G.active(t) == {})
    a, b, c = [next(q for q in SL if q['key'] == k) for k in ('uhnltsa', 'uhnlboard', 'unbop1')]
    for q in (a, b, c): open(os.path.join(t, q['bg']), 'w').close()
    f = G.fill(art, t); m = json.loads(re.sub(r"(\w+):'(\w+)'", r'"\1":"\2"', re.search(r'var BGUNIQ0102=(\{.*?\});', f)[1]))
    chk('6 3枚だけ置くと、その3場面だけに入る', m == {'hnl_dep_gate1': 'uhnltsa', 'hnl_dep_board1': 'uhnlboard', 'nbo_plane1': 'unbop1'} == G.active(t), m)
    chk('7 動きの素材が無ければ、静止画のまま(重ねる部品を足さない)', G.lay(a, t) == G.lay(b, t) == [] and 'honolulu-dep-board-rows.png' not in f)
    open(os.path.join(t, 'honolulu-dep-board-rows.png'), 'w').close(); f = G.fill(art, t); chk('8 素材も置くと、その場面だけ動く', 'honolulu-dep-board-rows.png' in f and 'honolulu-tsa-tray.png' not in f)
    for q in SL: open(os.path.join(t, q['bg']), 'w').close()
    f = G.fill(art, t); p = os.path.join(t, 'x.js'); open(p, 'w', encoding='utf-8').write(f.replace('/*ARTSEL*/', '').replace('/*ARTBASE*/', ''))
    r = subprocess.run(['node', '--check', p], capture_output=True, text=True); chk('9 78枚そろえても文法の誤りなし', r.returncode == 0, r.stderr[-200:])
    chk('10 今の絵の名前を借りるスロットの、もとの絵がある', all(re.search(r'\b%s:\{|ART\.%s=' % (q['like'], q['like']), art) for q in SL if q['late']))
on = [q for q in SL if G.on(q)]; off = [q for q in SL if not G.on(q)]
chk('11 絵が無い場所の名前は、ページに出てこない(読みこみ失敗を起こさない)', not [q['bg'] for q in off if q['bg'] in al], [q['bg'] for q in off if q['bg'] in al][:5])
chk('12 置いた絵は、ページに入っている', not [q['bg'] for q in on if q['bg'] not in al], [q['bg'] for q in on if q['bg'] not in al][:5])
if on:
    from PIL import Image
    ng = [q['bg'] for q in on if Image.open(os.path.join(G.ASSETS, q['bg'])).size != (1536, 960)]; chk('13 置いた絵の大きさは1536×960', not ng, ng[:5])
LY = G._ly; LAY = G.LAY; ops = [o for L in LAY.values() for q in L for o in [q] + q.get('mid', [])]
chk('14 動きの表のキーは全部置き場にあり、素材も全部ある', set(LAY) <= {q['key'] for q in SL} and not [f for L in LAY.values() for f in LY.files(L) if not os.path.exists(os.path.join(G.ASSETS, f))], [f for L in LAY.values() for f in LY.files(L) if not os.path.exists(os.path.join(G.ASSETS, f))][:5])
W = [o for o in ops if o['k'] == 'win']; chk('15 窓は遠景がゆっくり・近景が約4倍(3.5〜4.5)', len(W) == 25 and all(3.5 <= o['vn'] / o['vf'] <= 4.5 for o in W), len(W))
chk('16 外した古い窓の素材(ローマのジェラート屋・フランクフルトの案内板)を使っていない', not [f for L in LAY.values() for f in LY.files(L) if re.match(r'(rome-gelateria-front|frankfurt-hbf-board)-(frame|scenery)', f)])
chk('17 滝は昼と夜の色を4つずつ持ち、夜の背景もある', all(len(o['day']) == len(o['night']) == 4 for o in ops if o['k'] == 'fall') and sum(o['k'] == 'fall' for o in ops) == 2 == sum(o.get('tod') == 'n' for o in ops))
chk('18 マイク中は止まる・会話中はゆっくり(art.js)', 'M.v+=((mic?0:idle?1:LAY0102.slow)-M.v)' in art and 'M.dq=mic?0:dt' in art)
print('置き場', len(SL), '/ 入っている絵', len(on)); print('NG %d' % len(bad) if bad else 'ALL OK'); sys.exit(1 if bad else 0)
