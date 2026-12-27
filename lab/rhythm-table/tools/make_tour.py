#!/usr/bin/env python3
"""都市の曲(tour_songs.py)から、mp3 と都市ごとの時刻表 cities/<都市>.json を作る。使い方: python3 make_tour.py <声のしくみのフォルダ> <clap.mp3> <出力先 audio> [曲の名前…]
 曲の名前を足すと、その曲だけ作り直す。曲のならび(cities/list.js)も書く。"""
import sys, os, json, fcntl, tempfile
import make_groove as G, tour_kit as K, tour_songs as S
def main():
    only = sys.argv[4:]; CD = os.path.join(G.OUT, '..', 'cities'); os.makedirs(CD, exist_ok=True); os.makedirs(G.OUT, exist_ok=True)
    for city, c in S.CITY.items():
        for i, x in enumerate(c['songs'], 1):
            k = '%s%d' % (city, i)
            if only and k not in only: continue
            G.worst.clear(); s = K.Tour(k, x, c['crowd']).make(); d = s.save(); G.worst.sort(); print('   ', k, s.rep, 'cells', s.N, '縮み', [(a, b) for a, b, _ in G.worst if a < .62][:6], flush=True)
            p = os.path.join(CD, city + '.json')
            with open(os.path.join(tempfile.gettempdir(), 'tour.lock'), 'w') as L:   # 同時に作っても混ざらないように
                fcntl.flock(L, fcntl.LOCK_EX); a = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}; a[k] = d; json.dump({q: a[q] for q in sorted(a)}, open(p, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    with open(os.path.join(tempfile.gettempdir(), 'tour.lock'), 'w') as L:   # ページの都市の一覧(3曲そろった都市だけ)
        fcntl.flock(L, fcntl.LOCK_EX); q = []
        for city in ('tokyo', 'nairobi', 'doha', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok', 'rovaniemi'):
            if city == 'nairobi': q.append(dict(id=city, jp='ナイロビ')); continue
            c = S.CITY[city]; p = os.path.join(CD, city + '.json'); a = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
            if len(a) == 3: q.append(dict(id=city, jp=c['jp'], songs=[['%s%d' % (city, i), x['title'], x['sub']] for i, x in enumerate(c['songs'], 1)]))
        open(os.path.join(CD, 'list.js'), 'w', encoding='utf-8').write('/* tools/make_tour.py が作る。3曲そろった都市だけ */\nvar TOURS=' + json.dumps(q, ensure_ascii=False, separators=(',', ':')) + ';\n')
if __name__ == '__main__': main()
