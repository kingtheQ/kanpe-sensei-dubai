# -*- coding: utf-8 -*-
"""アテネ・フランクフルト・ロンドンのホテル: 場所の絵と、選ぶ行(Check-in など)が合っているか(キング 2027-01-02「同じように直す」。チューリッヒは test_zurhotel0102.py)
  1 ▶の画面と Check-in・Check-out はロビー。ほかの行は行の名前の場所の絵
  2 Check-in のフロント係は、ロビーのカウンターの向こうに立つ。頭の大きさは Check-out の係と同じ(描いた絵での大きさは test_talkfit1225)
  3 Check-in の導入文は「ロビー」。窓の外・部屋の中とは言わない。2回目からのフロントの場面も同じ
  4 行の並びと名前・場所は今までどおり
  5 リスボン・ニューヨーク・シドニーの Check-in もロビー"""
import json, os, re, sys
sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
sys.path.insert(0, os.path.join(R, 'tour-src'))
import ath_data, fra_data, lon_data, rv1223_ath, rv1223_fra
ng = 0
def chk(n, ok, d=''):
    global ng; ng += (not ok); print(('OK  ' if ok else 'NG  ') + n, '' if ok else d)
T = {  # 町: (ホテル, フロント係, チェックアウトの係, 台本, [(場面, 場所, 行の名前, 絵)])
 'athens': ('ahotel', 'a_front', 'a_checkout', ath_data, [('ath_hotel1', 'ahotel', 'Check-in', 'athens-hotel-lobby.png'), ('ath_x_hotel_roof', 'aroof', 'Rooftop', 'athens-hotel-roof.png'),
            ('ath_hotel2', 'ahotel', 'Breakfast', 'athens-hotel-breakfast.png'), ('ath_hotel3', 'ahotel', 'Check-out', 'athens-hotel-lobby.png')]),
 'frankfurt': ('fhotel', 'f_front', 'f_checkout', fra_data, [('fra_hotel1', 'fhotel', 'Check-in', 'fra-lobby.png'), ('fra_x_hotel_night_skyline', 'fnight', 'Our room', 'fra-night-window.png'),
            ('fra_hotel_breakfast', 'fhotel', 'Breakfast', 'fra-breakfast.png'), ('fra_hotel_checkout', 'fhotel', 'Check-out', 'fra-lobby.png')]),
 'london': ('uhotel', 'l_front', 'l_out', lon_data, [('lon_hotel1', 'uhotel', 'Check-in', 'lon-hotel-lobby.png'), ('lon_x_hotel_night_tea', 'unight', 'Our room', 'london-hotel-v1.png'),
            ('lon_hotel_breakfast', 'uhotel', 'Breakfast', 'lon-hotel-breakfast.png'), ('lon_hotel_checkout', 'uhotel', 'Check-out', 'lon-hotel-lobby.png')])}
for c, (h, fr, co, mod, rows) in T.items():
    s = rd('tour/%s/index.html' % c); ci = rows[0][0]; got = {}
    for v, _, _, _ in rows:
        m = re.search(r"'%s'\)return'(\w+)'" % v, s) or re.search(r'function artIdFor\(S\).*?["\']?%s["\']?: ?["\'](\w+)["\']' % v, s)
        got[v] = m and re.search(r"^ART\.%s=\{bg:'([^']+)'" % m.group(1), s, re.M).group(1)
    chk('1 %s: 4つの行の絵が、行の名前の場所と合う' % c, got == {r[0]: r[3] for r in rows}, got)
    chk('1 %s: 絵のファイルがある' % c, all(os.path.exists(os.path.join(R, 'tour/assets/art', r[3])) for r in rows))
    d = json.loads(re.search(r'var D=(\{"h":.*?\});if\(!D\)return null;', s).group(1)); g = d['h'][h]
    chk('1 %s: ▶の画面の絵は、先頭の行(Check-in)の絵 = ロビー' % c, g[0][0] == ci and '_art({vid:D.h[S.pl.id][0][0]' in s)
    lob = next(l for l in s.split('\n') if l.startswith('ART.') and "bg:'%s'" % rows[0][3] in l)
    zs = re.search(r"clerk:\{[^}]*zs:\{([^}]*)\}", lob).group(1); np = re.search(r"npcS:\{([^}]*)\}", lob).group(1)
    z = {k: float(x) for k, x in re.findall(r"(\w+): ?([\d.]+)", zs)}; n = dict(re.findall(r"(\w+):'([^']+)'", np))
    head = lambda k: int((re.search(r'h(\d+)-', n[k]) or [0, 56])[1]) * z[k]
    chk('2 %s: Check-in と Check-out の係は、カウンターの向こう(clerk)・頭の大きさも同じ' % c, fr in z and co in z and fr in n and co in n and abs(head(fr) / head(co) - 1) < .01, (z, n))
    D = []; mod.add(D); x = next(q for q in D if q['id'] == ci)
    chk('3 %s: 導入文はロビー' % c, 'ホテルのロビー' in x['intro'] and '窓' not in x['intro'] and '部屋。' not in x['intro'] and x['intro'] in s, x['intro'])
    chk('4 %s: 行の並びと名前は今までどおり' % c, [tuple(r[:3]) for r in g] == [r[:3] for r in rows], g)
# 5 リスボン・ニューヨーク・シドニー(ホテルの▶の画面は無い): Check-in も Check-out と同じロビー(2027-01-02 キング「同じように直す」)
import lis_data, nyc_data, syd_data
for c, mod, ci, out, fr, co, f in (('lisbon', lis_data, 'lis_hotel1', 'lis_hotel_checkout', 'l_front', 'l_cko', 'lis-hotel-lobby.png'), ('newyork', nyc_data, 'nyc_hotel1', 'nyc_hotel_checkout', 'n_front', 'n_out', 'nyc-hotel-lobby.png'),
                                   ('sydney', syd_data, 'syd_hotel1', 'syd_hotel_checkout', 's_front', 's_cko', 'syd-hotel-lobby.png')):
    s = rd('tour/%s/index.html' % c); a = s[s.index('function artIdFor(S)'):][:6000]; got = [(re.search(r'[\'"]?%s[\'"]?: ?[\'"](\w+)[\'"]' % v, a) or [0, ''])[1] for v in (ci, out)]
    lob = next((l for l in s.split('\n') if l.startswith('ART.%s={' % got[0])), '')
    chk('5 %s: Check-in と Check-out は同じロビーの絵' % c, got[0] == got[1] and "bg:'%s'" % f in lob, got)
    chk('5 %s: どちらの係も、カウンターの向こう(clerk)' % c, all(re.search(r'clerk:\{[^}]*zs:\{[^}]*%s' % k, lob) and re.search(r"npcS:\{[^}]*%s:'" % k, lob) for k in (fr, co)), lob[:400])
    D = []; mod.add(D); x = next(q for q in D if q['id'] == ci)
    chk('5 %s: 導入文はロビー' % c, 'ロビー' in x['intro'] and '窓' not in x['intro'] and x['intro'] in s, x['intro'])
for nm, m, b in (('athens', rv1223_ath, 'ath_hotel1'), ('frankfurt', rv1223_fra, 'fra_hotel1')):
    L = [q for v in vars(m).values() if isinstance(v, list) for q in v if isinstance(q, dict) and q.get('base') == b]
    chk('3 %s: 2回目からのフロントの場面も、窓の外を言わない' % nm, len(L) >= 1 and all('ロビー' in q['intro'] and '窓' not in q['intro'] for q in L), [q['intro'] for q in L])
print('\n' + ('全部OK' if not ng else 'NG %d件' % ng)); sys.exit(1 if ng else 0)
