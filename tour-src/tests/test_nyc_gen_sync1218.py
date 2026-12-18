# -*- coding: utf-8 -*-
"""art.js の /*NYC1218*/ ブロックと /*NYC1218-BG*/ ブロックが、tour-src/art/gen_nyc_art1218.py で作り直しても1文字も変わらないか(art.js を直接直してスクリプトを直し忘れる事故を止める)。
 + 古い ART(lontube など)に動いた話者が残っていない。 実行: python3 -I -B tour-src/tests/test_lonlis_gen_sync1218.py"""
import os, re, sys, shutil, subprocess, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
ARTJS = os.path.join(ROOT, 'tour-src', 'art.js'); art = open(ARTJS, encoding='utf-8').read()
with tempfile.TemporaryDirectory() as t:
    os.makedirs(os.path.join(t, 'tour-src', 'art'))
    for f in ('gen_nyc_art1218.py',): shutil.copy(os.path.join(ROOT, 'tour-src', 'art', f), os.path.join(t, 'tour-src', 'art'))
    shutil.copy(ARTJS, os.path.join(t, 'tour-src', 'art.js'))
    # 画像の幅(影の幅)を読むので、絵のフォルダは本物を指す
    os.makedirs(os.path.join(t, 'tour', 'assets', 'art'), exist_ok=True)
    os.symlink(os.path.join(ROOT, 'tour', 'assets', 'art', 'npc'), os.path.join(t, 'tour', 'assets', 'art', 'npc'))
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(t, 'tour-src', 'art', 'gen_nyc_art1218.py')], capture_output=True, text=True)
    chk('gen_nyc_art1218.py が動く', r.returncode == 0, r.stderr[-500:])
    regen = open(os.path.join(t, 'tour-src', 'art.js'), encoding='utf-8').read()
    chk('作り直しても art.js が変わらない(スクリプトと art.js が同じ)', regen == art, [l[:80] for l in regen.splitlines() if l not in art.splitlines()][:3])
for tag in ('NYC1218', 'NYC1218-BG'): chk('/*%s*/ ブロックがある' % tag, ('/*%s*/' % tag) in art and ('/*%s-END*/' % tag) in art)
OLD = {'nyctaxi': ['n_cab'], 'nyccafe': ['n_bagel', 'n_pizza', 'n_church', 'n_ferry', 'n_bridge', 'n_park'], 'nycshop': ['n_usher', 'n_box', 'n_lib', 'n_ranger', 'n_night'],
       'nychotel': ['n_bell', 'n_brk', 'n_out', 'n_pooh', 'n_gct'], 'nycbag': ['n_welcome'], 'nycgate': ['n_gateag']}
ARTS = {m.group(1): m.group(0) for m in re.finditer(r"^ART\.(\w+)=\{.*$", art, re.M)}
for a, ks in OLD.items():
    for k in ks:
        if a in ARTS: chk('%s に動いた %s が残っていない' % (a, k), not re.search(r'\b%s:' % k, ARTS[a]))
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
