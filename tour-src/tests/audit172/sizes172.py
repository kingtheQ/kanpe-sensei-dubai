# -*- coding: utf-8 -*-
"""タスク172 監査の道具: measure172.py の記録から、頭の比(相手÷キング)を全組出し、基準(1.0〜1.1)の外を分類する。
使い方: python3 tour-src/tests/audit172/sizes172.py 記録.json [記録.json ...] [--md]
分類: same=キングと同じ足もとの線(|足もとの差|≤60px) / back=60〜150px奥 / counter=150px以上奥(カウンター・窓口の向こう) / front=60px超手前 / sit=座る。話し相手=その場面の npcS に入っている人"""
import re, sys, json
KING = {'room-king-idle': 140, 'room-king-walk-a': 102, 'room-king-walk-b': 102, 'tk-king-back': 108, 'hall-king-back': 54, 'wide-king-idle': 70,
        'wide-king-walk-a': 51, 'wide-king-walk-b': 51}
NPC = {'o-front-officer-blue': 54, 'o-front-officer-green-1': 58, 'o-front-officer-green-2': 58, 'o2-front-officer-blue': 118, 'o-front-woman-blonde-suit': 112,
       'hexit-officer': 117, 'ca-front-274': 114, 't-man-dashiki-sit-front': 85, 't2-woman-hijab-front': 110}
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))))
import teacher_data as _TD   # 人物サイズ再点検 2026-12-13: 英語スクールの先生(@teacher/…)の頭px。表に無いと先生の場面(208)が黙って測定から外れていた
NPC.update((_t['art'].split('/')[-1], _TD.HEAD[_t['id']]) for _t in _TD.TEACHERS)
# タスク237(2026-12-14): 背景の人も含めて全場面を測るため、絵を目で見て測った頭px(帽子の上端〜あご。後ろ向きはえりまで)を足した
NPC237 = {'w-back-backpacker': 48, 'w-back-man-thobe': 52, 'w-back-woman-hijab': 54, 'w-back-man-suit-1': 44, 'w-back-maasai': 48,
          't-backpacker-front': 56, 'o-front-officer-green-passport': 58, 'hgate-staff-st-m': 108, 'hgate-staff-ow-f': 108, 'ca-front': 102, 't-cafe-java': 132,
          'tk-desk-rtw-f': 114, 'hall-sage': 62,
          'hnl-snorkeler-front': 150, 'hnl-malasada-clerk-front': 153, 'hnl-sunset-traveler-front': 153,   # 2026-12-24 ホノルルの3人(ARTNHEAD と同じ値。素材の説明の等身 0.483/0.477/0.479 × 高さ320px)
          'o-front-woman-blonde-coat': 112,   # タスク252: main の ARTNHEAD(112)と同じ値。表から漏れていて測定の外だった
          't-safari-back': 56, 't-backpacker-back': 56, 't-woman-hijab-back': 56, 't-man-dashiki-back': 56, 'ca-back': 109,   # 2026-12-19 シンガポール増量: 話し相手に借りる後ろ姿の絵。前向きの同じ人の絵(t-*-front=56・ca-front-274=114)と同じ形なので、頭も同じ値(art.js の ARTNHEAD と同じ)
          'n144-r_santa': 25}   # タスク252: サンタ(31×45・頭25px幅。整数7倍で描く)。素材の頭の値   # tk-desk-rtw-f は desk_star(h114)と同じ形の青い制服。hall-sage は賢者(帽子の上端〜ひげの下)
NPC.update(NPC237)
LO, HI, DY = 1.0, 1.1, 60
EPS = .005      # 測定の丸め(NEAREST の整数拡大・息の上下)で頭の比・全身比が最大 ±0.005 ぶれるため、判定の端にだけ許す(タスク201)
FULL_MIN = .97  # タスク201(キング決定 2026-12-12): 後ろ姿ペアでは、大人NPCの全身(見えている高さ)がキングの全身の 0.97 倍以上
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))), 'art'))
import people1224 as _P1224   # 2026-12-24 作り直しの117人: ファイル名の h<数字> は前の絵の頭pxのまま(倍率を変えないため)なので、頭は新しい絵の実測を使う
def nhead(n):
    if _P1224.is_redraw(n): return _P1224.head(n)
    m = re.match(r'(?:n\d+|fr19)h(\d+)-', n)
    if m: return int(m.group(1))
    if n in NPC: return NPC[n]
    if n.startswith('n144-r_'): return 25   # 2026-12-23 ロヴァニエミの48pxの絵(帽子の上端〜あご)
    if n.startswith('n131-rvn-'): return 56            # prep_npc131.py の目標(ロヴァニエミの係員)
    if n.startswith('n131-'): return 74                # prep_npc131.py の目標(ドーハ)。タスク171の表は 70 で、ずれていた
    if n.startswith('n131s-'): return 25
    if re.match(r'^(?:t|w)-(?!.*-sit-)(?!.*-back(?:-|$)).*front', n) or n.endswith('-keeper'): return 56   # 汎用の前向きの立ち絵(146〜153の h56 差し替え版と同じ頭)。タスク237: 'back' だと backpacker まで外れていた
    if n.startswith('w-back-'): return 50              # タスク237: 背景を歩く後ろ向きの人(列・人ごみ)。目で測った値(表 NPC237 に個別の値)
    if n.startswith('t2-'): return 110                 # タスク237: 背の高い旅行者(t2-、252px)
    if n.startswith('t-') and '-sit-front' in n: return 80   # タスク237: 座る旅行者
    return None
def pairs(M):
    out = []
    for key, rec in sorted(M.items()):
        figs = rec['figs'] if isinstance(rec, dict) else rec; cfg = rec.get('cfg', {}) if isinstance(rec, dict) else {}
        pt = set(n.split('/')[-1].replace('.png', '') for n in cfg.get('pt', [])); sit = set(n.split('/')[-1].replace('.png', '') for n in cfg.get('sit', []))
        kg = [f for f in figs if f['n'] in KING]
        if not kg: continue
        K = max(kg, key=lambda f: f['vis']); kh = KING[K['n']] * K.get('kmin', K['k'])   # 息の拡大が入らない縮尺
        LL = [f for f in figs if 'lulu' in f['n']]; L = max(LL, key=lambda f: f['vis']) if LL else None
        for f in figs:
            h = nhead(f['n'])
            if not h or f['n'] in KING or 'lulu' in f['n']: continue
            dy = f['bot'] - K['bot']
            cls = 'sit' if ('sit' in f['n'] or f['n'] in sit) else 'same' if abs(dy) <= DY else 'counter' if dy <= -150 else 'back' if dy < 0 else 'front'
            out.append({'partner': f['n'] in pt, 'cutfig': f['cut'], 'scene': key, 'king': K['n'], 'kh': round(kh, 1), 'npc': f['n'], 'r': round(h * f.get('kmin', f['k']) / kh, 3), 'dy': round(dy), 'cls': cls,
                        'full': None if f['cut'] or K['cut'] else round(f['vis'] / K['vis'], 3),
                        'lfull': None if f['cut'] or not L or L['cut'] else round(f['vis'] / L['vis'], 3), 'back': K['n'].endswith('-back')})
    return out
if __name__ == '__main__':
    M = {}
    for a in sys.argv[1:]:
        if a.endswith('.json'): M.update(json.load(open(a, encoding='utf-8'))['M'])
    P = pairs(M)
    print('場面 %d・キングが描かれた場面 %d・組 %d' % (len(M), sum(1 for v in M.values() if any(f['n'] in KING for f in v['figs'])), len(P)))
    from collections import Counter
    print('分類', Counter(p['cls'] for p in P))
    for c in ('same', 'back', 'counter', 'front', 'sit'):
        rs = sorted(p['r'] for p in P if p['cls'] == c)
        if rs: print(c, len(rs), '最小 %.3f 中央 %.3f 最大 %.3f 範囲外 %d' % (rs[0], rs[len(rs) // 2], rs[-1], sum(1 for r in rs if not (LO - EPS <= r <= HI + EPS))))
    print('--- 範囲外(全分類)')
    for p in P:
        if not (LO - EPS <= p['r'] <= HI + EPS): print('%-34s %-28s %-16s r=%.3f dy=%4d %-7s %s%s' % (p['scene'], p['npc'], p['king'], p['r'], p['dy'], p['cls'], '話し相手' if p['partner'] else '背景', ' 切れ' if p['cutfig'] else ''))
