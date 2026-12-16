# -*- coding: utf-8 -*-
"""タスク171 常設テスト(タスク172で頭の基準に作り直した): 人物の実表示サイズ(場面に置いた実際の描画で測る。素材データの数字では測らない)。
使い方: python3 tour-src/tests/test_size171.py [--write]   (--write: いまの測定値を基準ファイルに書く。大きさを意図して変えたときだけ)
        SIZE172_JSON='/tmp/x_*.json' を付けると、測り直さずに audit172/measure172.py の記録を使う(全場面で数分かかるため)
基準(DECISIONS タスク131、キングの決定 2026-12-11 で再確認): 頭で合わせる。全身では合わせない。キングと同じ足もとの線に立つ話し相手は、頭の大きさがキングの1.0〜1.1倍。
  タスク170の「全身でキングの1.04倍」は廃止。
測り方: 全14ページの全場面(地図の場面と、地図に場所のない友達 fr_ の場面)を開き、歩き入りを飛ばした止まった状態で、1536×960 の場面の絵に描かれた人物の絵(drawImage)を記録する
  (tour-src/tests/audit172/measure172.py を6つ並列)。頭px = 素材の頭の高さ(帽子の上端〜あご。後ろ向きはえりまで) × 描いた縮尺。
(a) キングと同じ足もとの線(|足もとの差|≤60px)に立つ話し相手(その場面の npcS に入っている人)は、頭の比(相手÷キング)が全員 1.0〜1.1
(b) 範囲の外にいてよいのは演出上の例外だけ: 奥の人(60px超奥。カウンター・窓口の向こうを含む)・座る人・背景の人(話し相手でない人)。一覧を表示する
(c) 基準ファイル(fixtures/size171.json)と比べて、キングの頭px・相手の頭の比が 8% を超えて変わった場面がない(大きさの再発防止)。場面の増減も出す
(d) 全場面が開けた
(e) タスク201: 後ろ姿ペア(キング・ルルが後ろ向きで、同じ足もとの線に話し相手が立つ場面)では、大人NPCの全身(見えている高さ)がキングの全身の 0.97 倍以上(「後ろ姿の主人公が大人より大きく見える」の再発防止)
(f) タスク201: 後ろ姿ペアでは、大人NPCの全身がルルの全身以上(1.0倍以上)
(a)(e) の端には測定の丸め EPS=0.005 だけ許す(整数拡大・息の上下によるぶれ)
マイク・実機の見え方は確認できない。"""
import os, sys, json, glob, subprocess, tempfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); AUD = os.path.join(HERE, 'audit172')
sys.path.insert(0, AUD)
from sizes172 import pairs, LO, HI, EPS, FULL_MIN
FIX = os.path.join(HERE, 'fixtures', 'size171.json')
TOL = .08   # 待機中の揺れ(呼吸の上下・拡大)で、撮る瞬間により最大で約5%変わるため。これまでの大きさの直し(142・159・170・172)は10%以上の変化
WRITE = '--write' in sys.argv
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '', flush=True)
    if not ok: bad.append(n)

pat = os.environ.get('SIZE172_JSON')
if not pat:
    d = tempfile.mkdtemp(prefix='size172_'); subprocess.run(['sh', os.path.join(AUD, 'run_all.sh'), os.path.join(d, 'm')], check=True); pat = os.path.join(d, 'm_*.json')
M = {}; ERR = {}
for f in sorted(glob.glob(pat)):
    x = json.load(open(f, encoding='utf-8')); M.update(x['M']); ERR.update(x['ERR'])
P = pairs(M)
print('測った場面 %d(キングの絵が描かれた場面 %d)・頭の比を測った組 %d・開けなかった %d' % (len(M), len({p['scene'] for p in P} | {k for k, v in M.items() if any(f['n'].startswith(('tk-king', 'hall-king', 'room-king', 'wide-king')) for f in v['figs'])}), len(P), len(ERR)))
chk('d 全場面が開けた', bool(M) and not ERR, list(ERR.items())[:3])
# (a)
T = [p for p in P if p['cls'] == 'same' and p['partner'] and not p['npc'].endswith('r_santa')]   # サンタはキング以上(頭1.2〜1.45倍)と決めた(2026-12-16)。test_size252 が範囲を固定する
out = [p for p in T if not (LO - EPS <= p['r'] <= HI + EPS)]
rs = sorted(p['r'] for p in T)
if rs: print('     同じ足もとの線の話し相手 %d組: 頭の比 最小 %.3f・中央 %.3f・最大 %.3f' % (len(rs), rs[0], rs[len(rs) // 2], rs[-1]))
chk('a 同じ足もとの線の話し相手は全員、頭がキングの %.1f〜%.1f 倍(%d組)' % (LO, HI, len(T)), not out, [(p['scene'], p['npc'], p['r']) for p in out][:10])
# (e)(f) タスク201: 後ろ姿ペア
B = [p for p in T if p['back']]
# キングの決定(2026-12-14 JST): 英語スクールの先生4人(頭身が低い絵)は「このまま」。頭の基準を優先し、全身は0.93〜0.96倍のままでよい。絵は作り直さない(size-recheck-1213-report-v1.md)
LOWBODY_OK = {'nyc_sch_m02', 'nbo_sch_f11', 'sin_sch_m04', 'doh_sch_f06'}
fe = [p for p in B if p['full'] is not None and p['full'] < FULL_MIN - EPS and p['scene'].split(':')[-1] not in LOWBODY_OK]   # タスク237: 場面の名前は「都市:場面」なので、場面の部分で比べる(以前は外れていた)
fl = sorted(p['full'] for p in B if p['full'] is not None)
if fl: print('     後ろ姿ペア %d組: 大人NPCの全身÷キングの全身 最小 %.3f・中央 %.3f・最大 %.3f' % (len(B), fl[0], fl[len(fl) // 2], fl[-1]))
chk('e 後ろ姿ペア(%d組)は大人NPCの全身がキングの %.2f 倍以上' % (len(B), FULL_MIN), len(B) >= 100 and not fe, [(p['scene'], p['npc'], p['full']) for p in fe][:10])
ff = [p for p in B if p['lfull'] is not None and p['lfull'] < 1.0]
chk('f 後ろ姿ペアは大人NPCの全身がルルの全身以上', not ff, [(p['scene'], p['npc'], p['lfull']) for p in ff][:10])
# (b)
WHY = {'back': '奥の人(60〜150px奥)', 'counter': '奥の人(カウンター・窓口の向こう)', 'sit': '座る人', 'front': '手前の人', 'same': '背景の人(話し相手でない)'}
ex = [p for p in P if not (LO - EPS <= p['r'] <= HI + EPS) and not (p['cls'] == 'same' and p['partner'])]
print('     範囲の外にいる例外 %d組:' % len(ex))
for p in ex: print('       %-32s %-28s 頭の比 %.3f  足もとの差 %4d  %s' % (p['scene'], p['npc'], p['r'], p['dy'], WHY[p['cls']] if not (p['cls'] == 'same' and not p['partner']) else WHY['same']))
chk('b 範囲の外は、奥の人・座る人・背景の人だけ(手前に立つ話し相手の外れ 0)', not [p for p in ex if p['cls'] == 'front' and p['partner']], [(p['scene'], p['npc']) for p in ex if p['cls'] == 'front' and p['partner']][:5])
# (c)
cur = {}
for p in P:
    c = cur.setdefault(p['scene'], {'king': p['king'], 'kh': p['kh'], 'npc': {}}); c['npc'][p['npc']] = p['r']
if WRITE:
    json.dump(cur, open(FIX, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True); print('基準ファイルを書いた', FIX, len(cur), '場面')
else:
    old = json.load(open(FIX, encoding='utf-8')) if os.path.exists(FIX) else None
    chk('c 基準ファイルがある', old is not None)
    if old is not None:
        moved = []
        for key in sorted(set(old) & set(cur)):
            a, b = old[key], cur[key]
            if a['king'] != b['king'] or abs(a['kh'] - b['kh']) > a['kh'] * TOL: moved.append((key, 'キング', a['king'], a['kh'], b['king'], b['kh']))
            for n in set(a['npc']) | set(b['npc']):
                x, y = a['npc'].get(n), b['npc'].get(n)
                if x is None or y is None or abs(x - y) > TOL: moved.append((key, n, x, y))
        chk('c 基準から 8%% を超えて変わった大きさがない(%d場面を比較)' % len(set(old) & set(cur)), not moved, moved[:10])
        chk('c 場面の増減(基準にない %d・なくなった %d)' % (len(set(cur) - set(old)), len(set(old) - set(cur))), not (set(old) - set(cur)), sorted(set(old) - set(cur))[:5])
        if set(cur) - set(old): print('     新しい場面(基準に足すには --write):', sorted(set(cur) - set(old))[:10])
print('\n失敗', len(bad), bad)
sys.exit(1 if bad else 0)
