# -*- coding: utf-8 -*-
"""チューリッヒのホテル: 場所の絵と、選ぶ行(Check-in など)が合っているか(キング 2027-01-02「部屋の絵なのにCheck-inを選ぶ形になっている所は、場所と選択肢が合うように」)
  1 ▶の画面と Check-in・Check-out はロビー、Breakfast は食堂、The hallway は廊下の絵
  2 Check-in のフロント係は、ロビーのカウンターの向こうに立つ
  3 Check-in の導入文は「ロビー」。部屋の前・窓の外とは言わない
  4 「ほかの場所・順番・鍵・台本」は変わっていない(行の並びと、場所の場面の並び)"""
import json, os, re, sys
sys.dont_write_bytecode = True
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); rd = lambda p: open(os.path.join(R, p), encoding='utf-8').read()
ng = 0
def chk(n, ok, d=''):
    global ng; ng += (not ok); print(('OK  ' if ok else 'NG  ') + n, '' if ok else d)
s = rd('tour/zurich/index.html')
m = next(json.loads(x) for x in re.findall(r'function artIdFor\(S\)\{var v=String\(S&&S\.vid\|\|\'\'\),m=(\{.*?\});', s) if 'zur_hotel1' in x)
bg = lambda v: re.search(r"^ART\.%s=\{bg:'([^']+)'" % m[v], s, re.M).group(1)
want = {'zur_hotel1': 'zur-lobby.png', 'zur_hotel_checkout': 'zur-lobby.png', 'zur_hotel_breakfast': 'zur-breakfast.png', 'zur_x_hotel_night_quiet': 'zur-corridor.png'}
got = {v: bg(v) for v in want}; chk('1 4つの行の絵が、行の名前の場所と合う', got == want, got)
chk('1 絵のファイルがある', all(os.path.exists(os.path.join(R, 'tour/assets/art', f)) for f in want.values()))
d = json.loads(re.search(r'var D=(\{"h":.*?\});if\(!D\)return null;', s).group(1)); rows = d['h']['zhotel']
chk('1 ▶の画面の絵は、先頭の行(Check-in)の絵 = ロビー', rows[0][0] == 'zur_hotel1' and '_art({vid:D.h[S.pl.id][0][0]' in s and bg(rows[0][0]) == 'zur-lobby.png')
lob = re.search(r"^ART\.zurlob=.*$", s, re.M).group(0)
chk('2 Check-in と Check-out の係は、カウンターの向こう(clerk)', re.search(r"clerk:\{[^}]*zs:\{[^}]*z_front", lob) and re.search(r"clerk:\{[^}]*zs:\{[^}]*z_checkout", lob) and re.search(r"npcS:\{[^}]*z_front:'", lob), lob)
sys.path.insert(0, os.path.join(R, 'tour-src')); import zur_data
D = []; zur_data.add(D); x = next(q for q in D if q['id'] == 'zur_hotel1')
chk('3 導入文はロビーのフロント', 'ロビーのフロント' in x['intro'] and '部屋の前' not in x['intro'] and '窓' not in x['intro'] and x['intro'] in s, x['intro'])
chk('4 行の並びと名前は今までどおり', [(r[0], r[1], r[2]) for r in rows] == [('zur_hotel1', 'zhotel', 'Check-in'), ('zur_x_hotel_night_quiet', 'znight', 'The hallway'), ('zur_hotel_breakfast', 'zhotel', 'Breakfast'), ('zur_hotel_checkout', 'zhotel', 'Check-out')], rows)
# 5 ローマも同じ: Check-in・Check-out の絵はロビー。部屋は「Our room」の行(キング 2027-01-02)
p = rd('tour/rome/index.html')
chk('5 rome: Check-in と Check-out はロビーの絵', '"rom_hotel1": "cbromhot"' in p and '"rom_hotel_checkout": "cbromhot"' in p)
import rom_data, rv1223_rom
D = []; rom_data.add(D); x = next(q for q in D if q['id'] == 'rom_hotel1')
L = [q for v in vars(rv1223_rom).values() if isinstance(v, list) for q in v if isinstance(q, dict) and q.get('base') == 'rom_hotel1']
chk('5 rome: 導入文(2回目からも)はロビー', all('ロビー' in q['intro'] and '窓' not in q['intro'] for q in [x] + L), [q['intro'] for q in [x] + L])
import hotel1225_data as H
chk('6 部屋の台詞は lulu と king だけ・短い英文', all(w in ('lulu', 'king') and re.fullmatch(r"[A-Za-z ,.!?']{1,48}", t) for r in H.ROOMS.values() for w, t in r['lines']))
for c, h in (('zurich', 'zhotel'), ('rome', 'mhotel'), ('athens', 'ahotel')):
    p = rd('tour/%s/index.html' % c); chk('6 %s: Our room の絵は客室' % c, '"art":"%s"' % H.ROOMS[h]['art'] in p and 'S.room1225)return S.room1225' in p)
print('\n' + ('全部OK' if not ng else 'NG %d件' % ng)); sys.exit(1 if ng else 0)
