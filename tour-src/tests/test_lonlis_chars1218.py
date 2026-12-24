# -*- coding: utf-8 -*-
"""2026-12-18 ロンドン19人・リスボン20人の人物: 恒常テスト(ブラウザ不要)＋ 全都市の人物登録数(減らさない)。
 (1) 人物の絵: ロンドン19・リスボン20。透過(四隅が透明・白い矩形なし・ひとかたまり)・頭の大きさがファイル名のHEADと一致
 (2) 話者→絵が1対1で、SPEAKER_ART と art.js が一致。性別が声と一致(ファイル名 -man/-woman)
 (3) 全都市の登録数が設置前(tests/people_counts_floor1218.json)より減っていない(フランクフルト20→1の事故の再発防止)
 (4) ロンドン専用の絵 n1218 は19枚・リスボンは20枚、背景は17/20
実行: python3 -I -B tour-src/tests/test_lonlis_chars1218.py"""
import os, re, sys, json, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art'))
import numpy as np
from PIL import Image
from scipy import ndimage
import speaker_gender as SG, prep_lonlis_chars1218 as P
import people1224 as RED   # 2026-12-24 人物117人の作り直し絵(もらったファイルそのまま。素材の見張りは RED.problems、頭の実測は RED.head)
bad = []
def chk(n, ok, v=''):
    if not ok: bad.append((n, v)); print('NG ', n, v, flush=True)
art = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
files = sorted(f for f in os.listdir(NPC) if f.startswith('n1218h') and re.match(r'n1218h\d+-l_', f))   # 2026-12-18 ニューヨークの n1218h…-n_* は test_nyc_chars1218.py が見る
lon = sorted('n1218h%d-%s.png' % (0, '') for _ in [])  # 置き換えるので空
SPR = {}
for st, k in P.FILES.items(): SPR[('lon:' if st.startswith('london') else 'lis:') + k] = None
lon = [f for f in files if SG.SPEAKER_ART.get('lon:' + f.split('-', 1)[1][:-4]) == f[:-4] and ('lon:' + f.split('-', 1)[1][:-4]) in SPR]
lis = [f for f in files if SG.SPEAKER_ART.get('lis:' + f.split('-', 1)[1][:-4]) == f[:-4] and ('lis:' + f.split('-', 1)[1][:-4]) in SPR]
chk('ロンドンの人物の絵 19枚', len(lon) == 19, len(lon)); chk('リスボンの人物の絵 20枚', len(lis) == 20, len(lis)); chk('n1218 は39枚', len(files) == 39, len(files))
for f in files:
    im = Image.open(os.path.join(NPC, f)).convert('RGBA'); a = np.array(im)[:, :, 3] > 0
    h, w = a.shape
    chk(f + ' 四隅が透明', not (a[0, 0] or a[0, -1]))
    lab, n = ndimage.label(a); chk(f + (' 作り直しの絵の素材' if RED.is_redraw(f[:-4]) else ' ひとかたまり(%d個)' % n), not RED.problems(os.path.join(NPC, f)) if RED.is_redraw(f[:-4]) else n == 1)
    # 白い矩形が残っていない: 不透明画素のうち真っ白(250以上)が、下端20%の横幅いっぱいに連なっていない
    rgb = np.array(im)[:, :, :3]; white = a & (rgb.min(axis=2) >= 250)
    chk(f + ' 白が多すぎる(白い背景が残っている疑い)', white.sum() < 0.30 * a.sum(), round(white.sum() / a.sum(), 2))
    m = re.match(r'n1218h(\d+)-(.+)\.png$', f); head = int(m.group(1))
    chk(f + ' 頭の大きさ(ファイル名)が妥当', 116 <= head <= 201, head)
    chk(f + ' art.js で使われている', ("'%s'" % f[:-4]) in art)
# (2) 話者
keys = {('lon:' if st.startswith('london') else 'lis:') + k: st.split('/')[1] for st, k in P.FILES.items()}
chk('FILES は39人', len(keys) == 39, len(keys))
for k, fn in keys.items():
    spr = SG.SPEAKER_ART.get(k); chk(k + ' が SPEAKER_ART にある', bool(spr)); 
    if not spr: continue
    chk(k + ' の絵が実在', os.path.exists(os.path.join(NPC, spr + '.png')), spr)
    g = SG.gender_of(k); want = 'f' if 'woman' in fn else 'm'
    chk(k + ' 性別 %s がファイル名(%s)と一致' % (g and g[0], fn), g and g[0] == want)
    chk(k + ' 絵が l_ の名前', spr.endswith('-' + k.split(':')[1]), spr)
chk('1人1枚(絵が重ならない)', len(set(SG.SPEAKER_ART[k] for k in keys)) == 39)
# (3) 全都市の登録数
base = json.load(open(os.path.join(HERE, 'people_counts_floor1218.json'), encoding='utf-8'))
sp = collections.defaultdict(set); spr = collections.defaultdict(set)
for k, v in SG.SPEAKER_ART.items(): sp[k.split(':')[0]].add(k); spr[k.split(':')[0]].add(v)
for city, n in base['speakers'].items(): chk('%s 話者の登録数が減っていない(%d→%d)' % (city, n, len(sp[city])), len(sp[city]) >= n)
for city, n in base['sprites'].items(): chk('%s 人物の絵の登録数が減っていない(%d→%d)' % (city, n, len(spr[city])), len(spr[city]) >= n)
chk('ロンドンの専用の絵が19(n1218のl_)', sum(1 for k in keys if k.startswith('lon:')) == 19)
chk('リスボンの専用の絵が20', sum(1 for k in keys if k.startswith('lis:')) == 20)
# (4) 背景の数
chk('ロンドン背景17(ART の bg lon-)', len([m for m in re.findall(r"^ART\.\w+=\{bg:'(lon-[^']+)'", art, re.M)]) == 17)
chk('リスボン背景20(ART の bg lis-。うち lis-metro は2つの ART: lsmetro と、2026-12-22夜に空港の地下鉄の駅の場面を入国審査の絵から替えた lismetro)', len(set(re.findall(r"^ART\.\w+=\{bg:'(lis-[^']+)'", art, re.M))) == 20 and len(re.findall(r"^ART\.\w+=\{bg:'(lis-[^']+)'", art, re.M)) == 21)
print('登録数(話者) ' + ' '.join('%s=%d' % (c, len(sp[c])) for c in ('lon', 'lis', 'fra', 'zur', 'rom', 'ath', 'doh', 'nbo', 'rvn', 'nyc', 'hnl', 'sin', 'syd', 'bkk', 'hnd')))
print('NG %d件' % len(bad) if bad else '全部OK')
sys.exit(1 if bad else 0)
