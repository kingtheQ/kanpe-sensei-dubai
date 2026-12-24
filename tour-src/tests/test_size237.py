# -*- coding: utf-8 -*-
"""タスク237(恒常テスト・ブラウザ不要): 全場面の人の大きさを「キングの頭」でそろえる。背景の人(話し相手でない人・列・人ごみ)も含める。
  キングの依頼 2026-12-14: 「Safaricomの場面で人のサイズがおかしい。店員の頭が大きすぎ、背景の人が小さすぎ。頭の大きさでそろえて。
   全場面を同じ基準で測って、外れている場面を一覧にして直して。恒常テストも足して」
   「背景に焼き込まれた人も含めて、キングの頭を基準に、外れている場面を一覧にし、直して」
  測り方: 生成した全14ページを node で動かし(tests/size237_harness.js)、全場面の絵に実際に描かれる人物の drawImage を記録 →
   audit172/measure172.py と同じやり方で人物を集め、audit172/sizes172.py の頭の表で「相手の頭px ÷ キングの頭px」を出す。
  基準(237で決めた。DECISIONS の 237):
   same   キングと同じ足もとの線(足もとの差 60px 以内)      1.00〜1.10  ← 話し相手だけでなく背景の人も(2026-12-22夜: 話し相手は全身の上限 ART1222 で 0.80 まで下がる。下の RNG)
   front  キングより 60px 超手前                              1.00〜1.20
   back   キングより 60〜150px 奥                             0.85〜1.10
   counter 150px 以上奥(カウンター・窓口の向こう、遠くの人)    0.75〜1.10、しかも頭の絶対の大きさが 120px 以下
   奥行きの順: 60px 以上奥に立つ人は、手前の人(キングは 1.00)より頭の比が 0.08 を超えて大きくない
   例外: 座る人(sit)/キングが座っている機内の席(cabinseat、CA は「キングの頭がCAの1.2倍以内」タスク063)/賢者(玉座の上の物語の人物。キングの決定 2026-12-14「このまま大きく残す。玉座の奥でも存在感があるほうがよい」)
  絵に焼き込まれた人(背景の絵の中の人)はコードでは直せないので、ここでは測らない(237の報告書で目で確認した結果を書いた)。
  見え方(実機の色・大きさの感じ)は実機で確認する。
  実行: python3 -I -B tour-src/tests/test_size237.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, 'audit172'))
from PIL import Image
import sizes172
fails = []; count = [0]
def ok(m, c, info=""):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)

# 1) 全ページを測る(ブラウザ不要)
out = os.path.join(tempfile.mkdtemp(prefix='size237_'), 'm.json')
subprocess.run(['node', os.path.join(HERE, 'size237_harness.js'), ROOT, out], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
raw = json.load(open(out, encoding='utf-8'))
src = open(os.path.join(HERE, 'audit172', 'measure172.py'), encoding='utf-8').read()
ns = {'os': os, 'ROOT': ROOT, 'Image': Image}
exec(src[src.index('ART = os.path.join'):src.index('PAGES = [')], ns)
M = {k: {'figs': ns['figures']([r for r in v['dr'] if None not in r]), 'cfg': v['cfg']} for k, v in raw['M'].items()}
ART = {k for k, v in M.items() if v['cfg'].get('id')}
# camp_demo1 は絵の場面ではない(仮のデモ。node では板が無くて止まる。ブラウザでは開く)
err = {k: v for k, v in raw['ERR'].items() if not k.endswith(':camp_demo1')}
ok('A 全14ページの場面が開けた(%d場面、絵の場面 %d)' % (len(M), len(ART)), len(M) >= 900 and len(ART) >= 330 and not err, list(err.items())[:3])

# 2026-12-23(キング「背景の人々は会話相手より小さく弱く」= 到着の人の層の判定。おすすめどおり A): 到着の人の層(arr1222)の人は、この決まりの例外。
#   大きさは arr1222_data.HEAD_FAR の決まりで、test_arr1222 が見張る(会話相手より小さい・係官の顔にかからない・ふたりより奥)。例外は、その層を出す場面の、その層の人だけ
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import arr1222_data as _ARR
ARR_NPC = set(_ARR.sprite_names()) | {st['n'] for c in _ARR.CITIES.values() for sc in c['scenes'].values() for st in sc.get('stand', [])}
ARR_VID = [re.compile(sc['vid']) for c in _ARR.CITIES.values() for sc in c['scenes'].values()]
def arr_crowd(scene, npc): return npc in ARR_NPC and any(r.search(scene.split(':')[-1]) for r in ARR_VID)
ARR_ONLY = {n for n in ARR_NPC if all(arr_crowd(k, n) for k in ART for f in M[k]['figs'] if f['n'] == n)}   # 人の層にしか出ない絵

# 2) 頭の表にない人がいない(背景の人・列・人ごみも測る)
PERSON = re.compile(r'^(?:t|t2|w|o|o2|ca|hgate|hexit|tk-desk|n\d+|n131s?|fr19|teacher|hall-sage)[-h]')
nohead = sorted({f['n'] for k in ART for f in M[k]['figs'] if PERSON.match(f['n']) and not re.search(r'suitcase|-sit-', f['n'])
                 and f['n'] not in sizes172.KING and 'lulu' not in f['n'] and f['n'] not in ARR_ONLY and sizes172.nhead(f['n']) is None})
ok('B 絵の場面に描かれた人は全員、頭の大きさの表にある(背景の人を含む)', not nohead, nohead[:10])

# 3) 基準
P = sizes172.pairs({k: M[k] for k in ART})
RNG = {'same': (.8, 1.1), 'front': (1.0, 1.2), 'back': (.8, 1.1), 'counter': (.75, 1.1)}
# 2026-12-22夜(キング実機・ドーハ到着「相手の人物がキング・ルルより一回り大きく見える」): 立って話す相手の全身に上限を足した(art.js の ART1222。
#   同じ線=キングの1.1倍まで・60px以上奥=キングの高さまで)。足の長い絵の相手は全身の上限で縮むので、頭はキングの 0.80 倍(ART1222.head)まで下がる。
#   → 話し相手(same・back)の下限を 1.00/0.85 → 0.80 にした。上限 1.10 と、背景の人(下の D)の 1.00〜1.10 は変えていない
EPS = sizes172.EPS
EXC_ID = {'cabinseat'}         # キングが席に座っている(CAはタスク063の「キングの頭がCAの1.2倍以内」)
EXC_NPC = {'hall-sage', 'n144-r_santa', 'n250h145-r_santa'}   # n144-r_santa: キングの決定 2026-12-16「サンタはちびにしない。キング以上(頭がキングの約1.3倍)」。test_size252 が 1.2〜1.45 倍を固定する
#        # 賢者(玉座の上・頭の比1.15)。キングの決定 2026-12-14: 物語の人物として大きいまま残す
def exc(p): return p['cls'] == 'sit' or M[p['scene']]['cfg'].get('id') in EXC_ID or p['npc'] in EXC_NPC or arr_crowd(p['scene'], p['npc'])
# 2026-12-24 人物117人の作り直し絵: 全身はキングと同じ高さ(test_people1224 が見張る)で、頭だけ 1.10 倍を超える5人。絵の頭身の話なのでコードでは直さない(キングの依頼書「勝手に直さない。実機スクショでキング判定」)。
#   判定が出るまで、1人ずつ今の値で止める(これより大きくなったら落ちる。範囲に入ったら、この表から消す)
WAIT1224 = {'n1218h116-l_tower': 1.22, 'n1218h154-n_lib': 1.11, 'n1219h154-s_hat': 1.30, 'n1219h123-s_walker': 1.19, 'n1219h154-s_stroll': 1.15}   # s_hat は帽子をふくむ頭
T = [p for p in P if not exc(p)]
print('     測った組 %d(同じ線 %d・手前 %d・奥 %d・カウンターの向こう %d・例外 %d)' % (len(P), *(sum(p['cls'] == c for p in T) for c in ('same', 'front', 'back', 'counter')), len(P) - len(T)))
ok('C 組の数(背景の人を含めて 420組以上)', len(P) >= 420, len(P))
bg = [p for p in T if p['cls'] == 'same' and not p['partner'] and M[p['scene']]['cfg'].get('id') != 'bagclaim']   # bagclaim(ナイロビの荷物受取)の立つ人は話し相手(ベルトの場面の旅行者・係員)なので、上の全身の上限が当たる
ok('D 同じ線の背景の人(%d組)も頭がキングの 1.00〜1.10 倍' % len(bg), len(bg) >= 40 and all(1.0 - EPS <= p['r'] <= 1.1 + EPS for p in bg),
   sorted({(p['scene'], p['npc'], p['r']) for p in bg if not (1.0 - EPS <= p['r'] <= 1.1 + EPS)})[:8])
for c, (lo, hi) in RNG.items():
    bad = sorted({(p['scene'], p['npc'], p['r']) for p in T if p['cls'] == c and not (lo - EPS <= p['r'] <= max(hi, WAIT1224.get(p['npc'], 0)) + EPS)})
    ok('E %s の人は頭がキングの %.2f〜%.2f 倍' % (c, lo, hi), not bad, bad[:8])
wait = {n: max([p['r'] for p in T if p['npc'] == n] or [0]) for n in WAIT1224}
ok('E2 キングの判定待ちの5人は、いまも頭が 1.10 倍を超えている(範囲に入ったら表から消す)', all(v > 1.1 + EPS for v in wait.values()), wait)
# 2026-12-23(キング実機・ドーハ入国審査「窓口の人はこびと」): 到着の入国審査の窓口の係官は、頭をキングの頭の 0.9〜1.1 倍にする(art.js の ART1223。test_arrsize1223 が見張る)。
#   → 到着の窓口・カウンターの絵(ドーハ dimmig/dimmig2=同じ絵を使う出国審査も・アテネ athimm1/athimm2・SIM 売り場 dsim/simshop)だけ、上限を「120px」から「キングの頭の 1.1 倍」に変える。ほかの場面の 120px はそのまま
BOOTH1223 = {'gvtix', 'dimmig', 'dimmig2', 'athimm1', 'athimm2', 'dsim', 'simshop', 'hbice', 'hbmala', 'hbpoke', 'hbsouv', 'hbmart', 'hbcash', 'hbfront', 'hblobby', 'hbaptm', 'hbaptp',
             'cbrvhot1', 'cbrvimm', 'cbrvinfo', 'cbathgate', 'cbathmas', 'cbrompan', 'cbromhot', 'cbromcof', 'cbzurchoc', 'cbfrainfo', 'cbfrarz', 'cbloninfo', 'cblonlug', 'cblonapt', 'cblispast', 'cblisgate', 'cbnyccus', 'cbsydgate', 'cbsydcof', 'cbsyddf'}   # dsim・simshop = 到着の SIM 売り場(カウンターの向こうの店員と、奥に立つ背景の人)   # hb〜=2026-12-23 ホノルルの平面の背景: 奥行きのない1枚絵で、店員はカウンターのすぐ後ろ(ふたりとほぼ同じ奥行き)。頭はキングと同じ140px(1.0倍)=同じ決まり   # gvtix=2026-12-24 シンガポール到着の旅行カウンター(到着の監査の1つ。作り直しの絵の頭がキングの0.96倍になった)   # cb〜=2026-12-23 9都市の平面の背景(gen_citybg1223.py)。ホノルルと同じ理由
big = sorted({(p['scene'], p['npc'], round(p['kh'] * p['r'])) for p in T if p['cls'] == 'counter' and (p['r'] > 1.1 + EPS if M[p['scene']]['cfg'].get('id') in BOOTH1223 else p['kh'] * p['r'] > 122 * max(1, p['kh'] / 140.5))})   # タスク253: 背景に合わせてキングを大きくした背景では、上限もその倍率だけ上げる(キングの頭 140.5px のとき 120px)
ok('F カウンター・窓口の向こうの人の頭は 120px 以下(Safaricom の店員のような「奥なのに大きい頭」の再発防止。到着の入国審査の窓口はキングの頭の 1.1 倍以下)', not big, big[:8])
order = []
by = {}
for p in T: by.setdefault(p['scene'], []).append(p)
for s, ps in by.items():
    for p in ps:
        for q in ps + [{'npc': 'キング', 'r': 1.0, 'dy': 0}]:
            if q is not p and p['dy'] < q['dy'] - 60 and p['r'] > q['r'] + .08: order.append((s, p['npc'], p['r'], q['npc'], q['r']))
ok('G 奥の人が手前の人より大きく見えない(奥行きの順)', not order, sorted(set(order))[:8])

# 4) Safaricom(キングの最初の指摘)
sim = [k for k in ART if M[k]['cfg'].get('id') == 'simshop']
sp = [p for p in P if p['scene'] in sim]
staff = [p for p in sp if 'sim_staff' in p['npc']]; people = [p for p in sp if 'sim_staff' not in p['npc']]
ok('H Safaricom(%d場面): 店員と後ろの人の頭がそろう(差 0.03 以内、どちらも 0.85〜1.10)' % len(sim),
   len(sim) >= 2 and staff and len(people) >= 2 * len(sim) and max(p['r'] for p in sp) - min(p['r'] for p in sp) <= .03 and all(.85 - EPS <= p['r'] <= 1.1 + EPS for p in sp),
   [(p['scene'], p['npc'], p['r']) for p in sp])
# 5) 237で直した場面が基準の中にいる(ドーハの入国の列・ナイロビの入国の人ごみ・タクシー乗り場)
for sid, name in (('dimmig', 'ドーハの入国の列'), ('immig', 'ナイロビの入国の人ごみ'), ('nairobi', 'ナイロビのタクシー乗り場')):
    ks = [k for k in ART if M[k]['cfg'].get('id') == sid]
    pp = [p for p in P if p['scene'] in ks and not p['partner'] and p['cls'] == 'same' and not arr_crowd(p['scene'], p['npc'])]   # 到着の人の層(arr1222)は test_arr1222・test_arrsize1223 が全身で見る(2026-12-24 キング「同じ床なら同じくらい」= 全身キングの0.93倍)
    ok('I %s: 背景の人(%d組)が 1.00〜1.10' % (name, len(pp)), pp and all(1.0 - EPS <= p['r'] <= 1.1 + EPS for p in pp), sorted({(p['npc'], p['r']) for p in pp})[:6])
print('\n%d項目中 失敗 %d' % (count[0], len(fails)), fails)
sys.exit(1 if fails else 0)
