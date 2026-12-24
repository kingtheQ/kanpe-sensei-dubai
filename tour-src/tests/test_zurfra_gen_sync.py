# -*- coding: utf-8 -*-
"""art.js と、art.js の一部を作り直すスクリプト・話者の表が食い違っていないかの恒常テスト(ブラウザ不要)。
きっかけ(2026-12-17): フランクフルトの人物20人を art.js に直接書いたあと、チューリッヒの人物を足すときに
tour-src/art/gen_zurfra_art1217.py で /*ZURFRA1217*/ のブロックを作り直したら、スクリプトが古い絵の名前のままだったので、
フランクフルトの19人が汎用の絵に戻った(test_fra_chars1217 が落ちた)。同じことが起きたらここで止める。
使い方: python3 -I -B tour-src/tests/test_zurfra_gen_sync.py
 (1) gen_zurfra_art1217.py を art.js の写しで動かしても、ブロックが1文字も変わらない(art.js を直接直してスクリプトを直し忘れていない)
 (2) speaker_gender.py の SPEAKER_ART(話者→絵)が、art.js でその話者に使われている絵と同じ(全都市)
 (3) 日付つきの人物の絵(tour/assets/art/npc/n1xxxh…png)が全部 art.js から使われている(置いたのに使われていない絵がない)
 (4) フランクフルトの20人・チューリッヒの19人がそれぞれ専用の絵を指す"""
import os, re, sys, shutil, subprocess, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if (v != '' and not ok) else '', flush=True)
    if not ok: bad.append(n)
ARTJS = os.path.join(ROOT, 'tour-src', 'art.js')
art = open(ARTJS, encoding='utf-8').read()
# ---- (1) スクリプトで作り直しても変わらない ----
with tempfile.TemporaryDirectory() as t:
    os.makedirs(os.path.join(t, 'tour-src', 'art'))
    shutil.copy(os.path.join(ROOT, 'tour-src', 'art', 'gen_zurfra_art1217.py'), os.path.join(t, 'tour-src', 'art'))
    shutil.copy(ARTJS, os.path.join(t, 'tour-src', 'art.js'))
    r = subprocess.run([sys.executable, '-I', '-B', os.path.join(t, 'tour-src', 'art', 'gen_zurfra_art1217.py')], capture_output=True, text=True)
    chk('gen_zurfra_art1217.py が動く', r.returncode == 0, r.stderr[-500:])
    regen = open(os.path.join(t, 'tour-src', 'art.js'), encoding='utf-8').read()
    blk = lambda s: re.search(r"/\*ZURFRA1217\*/.*?/\*ZURFRA1217-END\*/", s, re.S).group(0)
    diff = [l for l in blk(regen).splitlines() if l not in blk(art).splitlines()]
    chk('作り直してもブロックが変わらない(art.js とスクリプトが同じ)', regen == art, diff[:3])
# ---- (2) SPEAKER_ART と art.js ----
import speaker_gender as SG
uses = {}
for k, n in re.findall(r"(\w+):\{n:'([^']+)'", art): uses.setdefault(k, set()).add(n)
for k, n in re.findall(r"(\w+):'([^']+)'", art):
    if re.match(r'^(n\d|[wto]-|hall-|hexit-|hnl-)', n): uses.setdefault(k, set()).add(n)   # 2026-12-24 hnl-…-front(ホノルルの専用の絵)も絵の名前として数える
# 2026-12-22: 羽田の出国審査官は窓口の中の絵(hexit の booths。話者の名前のキーがない)で描く。そこに入っている絵は hnd:officer の分として数える
booth = re.search(r"\n hexit:\{.*?booths:\[\{n:'([^']+)'", art, re.S)
HND = {'hnd:officer': booth.group(1) if booth else None}
mism = [(key, n, sorted(uses[key.split(':', 1)[-1]])) for key, n in SG.SPEAKER_ART.items() if key.split(':', 1)[-1] in uses and n not in uses[key.split(':', 1)[-1]] and HND.get(key) != n]
chk('SPEAKER_ART(%d話者)の絵が art.js で使われている絵と同じ' % len(SG.SPEAKER_ART), not mism, mism[:5])
# ---- (3) 置いた絵が使われている ----
apt = open(os.path.join(ROOT, 'tour-src', 'apt_sin.py'), encoding='utf-8').read()
SCENE = set(n for _, n in SG.SCENE_ART.values() if "n='%s'" % n in apt)   # 2026-12-24 この場面だけの絵は、台本(apt_sin.py)から使う
npc = os.listdir(os.path.join(ROOT, 'tour', 'assets', 'art', 'npc'))
orph = sorted(f for f in npc if re.match(r'n1\d\d\dh\d+-.+\.png$', f) and ("'%s'" % f[:-4]) not in art and f[:-4] not in SCENE)
chk('日付つきの人物の絵(n1xxxh…)が全部 art.js から使われている', not orph, orph[:10])
# ---- (4) フランクフルト20人・チューリッヒ19人 ----
for nm, pre, cnt in (('フランクフルト', 'f_', 20), ('チューリッヒ', 'z_', 19)):
    want = sorted(f[:-4] for f in npc if re.match(r'n1217h\d+-%s.+\.png$' % pre, f))
    miss = [w for w in want if ("'%s'" % w) not in art]
    chk('%s %d人の専用の絵(n1217h…-%s)が %d枚あり、みな art.js から使われている' % (nm, cnt, pre, cnt), len(want) == cnt and not miss, (len(want), miss))
print('\nNG %d件' % len(bad) if bad else '\n全部OK')
sys.exit(1 if bad else 0)
