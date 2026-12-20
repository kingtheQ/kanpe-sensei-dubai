# -*- coding: utf-8 -*-
"""art.js の /*SIN1220*/ と /*SIN1220-BG*/ が gen_sin_art1220.py で作り直しても1文字も変わらないか + 古い ART に動いた話者が残っていない。
実行: python3 -I -B tour-src/tests/test_sin_gen_sync1220.py"""
import os, re, sys, shutil, subprocess, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import gen_sin_art1220 as G
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
ARTJS = os.path.join(ROOT, 'tour-src', 'art.js'); art = open(ARTJS, encoding='utf-8').read()
with tempfile.TemporaryDirectory() as t:
    os.makedirs(os.path.join(t, 'tour-src', 'art'))
    shutil.copy(os.path.join(ROOT, 'tour-src', 'art', 'gen_sin_art1220.py'), os.path.join(t, 'tour-src', 'art'))
    shutil.copy(ARTJS, os.path.join(t, 'tour-src', 'art.js'))
    os.makedirs(os.path.join(t, 'tour', 'assets', 'art'), exist_ok=True)
    os.symlink(os.path.join(ROOT, 'tour', 'assets', 'art', 'npc'), os.path.join(t, 'tour', 'assets', 'art', 'npc'))
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(t, 'tour-src', 'art', 'gen_sin_art1220.py')], capture_output=True, text=True)
    chk('gen_sin_art1220.py が動く', r.returncode == 0, r.stderr[-500:])
    regen = open(os.path.join(t, 'tour-src', 'art.js'), encoding='utf-8').read()
    chk('作り直しても art.js が変わらない', regen == art, [l[:80] for l in regen.splitlines() if l not in art.splitlines()][:3])
for tag in ('SIN1220', 'SIN1220-BG'): chk('/*%s*/ ブロックがある' % tag, ('/*%s*/' % tag) in art and ('/*%s-END*/' % tag) in art)
ARTS = {m.group(1): m.group(0) for m in re.finditer(r"^ART\.(\w+)=\{.*$", art, re.M)}
for a, ks in G.MOVED.items():
    for k in ks:
        if a in ARTS: chk('%s に動いた %s が残っていない' % (a, k), not re.search(r'\b%s:' % k, ARTS[a]))
for a, ks in G.RENAME.items():
    for k in ks: chk('%s の %s は素材パックの専用の絵' % (a, k), ("%s:{n:'%s'" % (k, G.sname(k))) in ARTS[a])
print('\nNG %d件' % len(bad) if bad else '\n全部OK'); sys.exit(1 if bad else 0)
