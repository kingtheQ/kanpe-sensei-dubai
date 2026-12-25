#!/usr/bin/env python3
"""地球儀のパズルの地図(1440x720 の1枚の絵)と、ピースの表を作る。
使い方: python3 make_map.py <Natural Earth の geojson のフォルダ> <出力先>
 - 国の形・湖・都市の場所: Natural Earth 1:50m (パブリックドメイン。https://github.com/nvkelso/natural-earth-vector)
 - 絵の R=色の番号 / G=ピースの番号(0=なし) / B=0。画面の色は src/globe.js の COL。
 - ピースにする国のほかは国境を描かない(国境に争いのある所を、このページが決めたように見せない)。"""
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
NE, OUT = sys.argv[1], sys.argv[2]
W, H, K = 2880, 1440, 2   # 0.125度。引いて見るときは1つおきに使う
PIECES = {  # 記号: (英語の名前, 光る都市, まとまりに入れる広さ(度)。遠い島や海外の土地はピースに入れない)
 'JPN': ('Japan', 'Tokyo', 16), 'THA': ('Thailand', 'Bangkok', 12), 'IND': ('India', 'New Delhi', 24), 'EGY': ('Egypt', 'Cairo', 12), 'TUR': ('Turkey', 'Istanbul', 12),
 'GRC': ('Greece', 'Athens', 6), 'ITA': ('Italy', 'Rome', 8), 'FRA': ('France', 'Paris', 9), 'ESP': ('Spain', 'Barcelona', 8), 'MAR': ('Morocco', 'Marrakesh', 10),
 'ARG': ('Argentina', 'Buenos Aires', 25), 'CHL': ('Chile', 'Santiago', 22), 'BOL': ('Bolivia', 'La Paz', 12), 'PER': ('Peru', 'Cusco', 14), 'MEX': ('Mexico', 'Mexico City', 16),
 'USA': ('United States', 'New York', 70), 'KEN': ('Kenya', 'Nairobi', 9), 'QAT': ('Qatar', 'Doha', 3), 'FIN': ('Finland', 'Helsinki', 9), 'CHE': ('Switzerland', 'Zürich', 4),
 'DEU': ('Germany', 'Frankfurt', 7), 'GBR': ('United Kingdom', 'London', 9), 'PRT': ('Portugal', 'Lisbon', 5), 'NZL': ('New Zealand', 'Auckland', 11), 'AUS': ('Australia', 'Sydney', 28),
 'NPL': ('Nepal', 'Kathmandu', 7), 'TZA': ('Tanzania', 'Arusha', 10), 'ZMB': ('Zambia', 'Livingstone', 11), 'NAM': ('Namibia', 'Windhoek', 11), 'ZAF': ('South Africa', 'Cape Town', 12),
 'BRA': ('Brazil', 'Rio de Janeiro', 26), 'ECU': ('Ecuador', 'Quito', 6), 'CAN': ('Canada', 'Vancouver', 50), 'KOR': ('South Korea', 'Seoul', 5), 'VNM': ('Vietnam', 'Hanoi', 11),
 'KHM': ('Cambodia', 'Siem Reap', 5), 'UZB': ('Uzbekistan', 'Samarkand', 10), 'JOR': ('Jordan', 'Amman', 5), 'HUN': ('Hungary', 'Budapest', 5), 'CZE': ('Czechia', 'Prague', 5),
 'ISL': ('Iceland', 'Reykjavík', 7), 'CUB': ('Cuba', 'Havana', 8)}
# 日本を出て、世界を1周して日本に帰る順。選び方の元の記事は README.md
ROUTES = [
 ['Classic Route', 'THA IND EGY TUR GRC ITA FRA ESP MAR ARG CHL BOL PER MEX USA'],        # 王道: 経験者の順路でよく出る国を、西回りで
 ['Our Route', 'KEN QAT FIN GRC ITA CHE DEU GBR PRT USA NZL AUS THA'],                      # このゲームのスター券の順(シンガポールは形が小さすぎるので入れない)
 ['Wild Nature Route', 'NPL KEN TZA ZMB NAM ZAF BRA ARG CHL BOL ECU USA CAN NZL AUS'],    # 大自然: ヒマラヤ・サバンナ・滝・ウユニ・ロッキー
 ['Silk Road Route', 'KOR VNM KHM IND UZB JOR TUR HUN CZE DEU FRA GBR ISL CUB CAN']]      # 遺跡と古い町
load = lambda n: json.load(open(os.path.join(NE, n), encoding='utf-8'))['features']
def polys(g): return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
def draw(ps, big=K):
    im = Image.new('L', (W * big, H * big)); d = ImageDraw.Draw(im); f = lambda r: [((x + 180) * W * big / 360, (90 - y) * H * big / 180) for x, y in r]
    for p in ps:
        d.polygon(f(p[0]), fill=1)
        for r in p[1:]: d.polygon(f(r), fill=0)
    return np.array(im).reshape(H, big, W, big).mean((1, 3))
C = {f['properties']['ADM0_A3']: polys(f['geometry']) for f in load('ne_50m_admin_0_countries.geojson')}
land = draw([p for f in load('ne_50m_land.geojson') for p in polys(f['geometry'])]) >= .5
lakes = draw([p for f in load('ne_50m_lakes.geojson') if f['properties'].get('scalerank', 9) <= 1 for p in polys(f['geometry'])]) >= .5
ice = draw(C['GRL'] + C['ATA']) >= .4
lat = 90 - (np.arange(H) + .5) / H * 180; lon = (np.arange(W) + .5) / W * 360 - 180; LON, LAT = np.meshgrid(lon, lat)
rng = np.random.default_rng(12)
def noise(s): n = nd.gaussian_filter(rng.standard_normal((H, W)), s, mode='wrap'); return n / n.std()
n1, n2, n3 = noise(18), noise(8), noise(36)
def box(a, b, c, d, soft=3.5):   # 緯度 a..b 経度 c..d。ふちは雑音でゆらす
    return np.minimum.reduce([LAT - a, b - LAT, LON - c, d - LON]) + soft * n1 * .8 > 0
# 色の番号: 0 海 1 海(経線緯線) 2 浅い海 3 草 4 草(明) 5 森 6 森(濃) 7 砂 8 砂(明) 9 山 10 雪 11 雪(影) 12 北の野 13 湖
c = np.zeros((H, W), np.uint8)
grid = (np.abs((LON + 180) % 30 - 0) < .125) | (np.abs((LON + 180) % 30 - 30) < .125) | (np.abs((LAT + 90) % 30) < .125) | (np.abs((LAT + 90) % 30 - 30) < .125)
grid &= np.abs(LAT) < 80
c[grid] = 1
near = np.zeros((H, W), bool)
for y in range(H):   # 岸から約0.7度を浅い海に(極に近いほど横に広い)
    r = min(120, int(round(3.2 / max(.05, math.cos(math.radians(lat[y])))))); row = land[max(0, y - 2):y + 3].any(0); near[y] = nd.maximum_filter1d(row, 2 * r + 1, mode='wrap')
c[near & ~land] = 2
g = np.where(n2 > .35, 4, 3)
forest = (np.abs(LAT + 1) + 4 * n1 < 11) | ((LAT + 3 * n1 > 53) & (LAT < 70)) | (n3 > 1.15)
g = np.where(forest, np.where(n2 > .3, 5, 6), g)
desert = box(16, 31.5, -17, 36) | box(13, 33, 35, 59) | box(25, 38, 52, 73) | box(36, 47, 53, 70) | box(37, 47, 76, 112) | box(-31, -18, 116, 143) | box(-29, -17, 13, 24) | box(-51, -36, -72, -65) | box(-27, -18, -71, -68, 1.5) | box(27, 42, -118, -104)
g = np.where(desert, np.where(n2 > .2, 8, 7), g)
mount = box(28, 37, 74, 101, 2) | box(-35, 5, -79, -66, 5) & (np.abs(LON + 71 + 5 * np.sin(np.radians(LAT * 6 + 60))) < 2.6) | box(35, 60, -128, -105, 3) & (np.abs(LON + 113 + (LAT - 45) * .75) < 2.6) | box(44.8, 47.3, 6, 14, .6) | box(4, 14, 36, 41, 2)
g = np.where(mount, 9, g)
g = np.where(LAT + 2 * n1 > 69, 12, g)
g = np.where(ice | (LAT + n1 > 78), np.where(n1 > .4, 11, 10), g)
c = np.where(land, g, c); c[lakes & land] = 13
pid = np.zeros((H, W), np.uint8); info = []; VX = np.stack([np.cos(np.radians(LAT)) * np.sin(np.radians(LON)), np.sin(np.radians(LAT)), np.cos(np.radians(LAT)) * np.cos(np.radians(LON))], -1); WT = np.cos(np.radians(LAT))
uv = lambda x, y: np.array([math.cos(math.radians(y)) * math.sin(math.radians(x)), math.sin(math.radians(y)), math.cos(math.radians(y)) * math.cos(math.radians(x))])
TOWN = {}
for f in load('ne_50m_populated_places_simple.geojson'): q = f['properties']; TOWN.setdefault((q['name'], q['adm0_a3']), (round(q['longitude'], 2), round(q['latitude'], 2)))
EXTRA = {'Cusco': (-71.97, -13.52), 'Arusha': (36.68, -3.37), 'Livingstone': (25.86, -17.85), 'Siem Reap': (103.86, 13.36), 'Samarkand': (66.96, 39.65), 'Zürich': (8.55, 47.37), 'Marrakesh': (-8.0, 31.63), 'Frankfurt': (8.68, 50.11), 'Barcelona': (2.18, 41.38), 'Reykjavík': (-21.95, 64.15)}
def size(r): return abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(r, r[1:]))) * math.cos(math.radians(sum(y for _, y in r) / len(r)))
for i, (a, (name, town, keep)) in enumerate(PIECES.items()):
    ps = C[a]; big = max(ps, key=lambda p: size(p[0]))[0]; c0 = sum(uv(x, y) for x, y in big); c0 /= np.linalg.norm(c0); ps = [p for p in ps if p[0] is big or math.degrees(math.acos(max(-1, min(1, float(uv(*p[0][0]) @ c0))))) <= keep]
    if a == 'JPN': ps += [p for f in load('ne_50m_admin_0_breakaway_disputed_areas.geojson') if f['properties']['NOTE_BRK'] == 'Admin. by Russia; Claimed by Japan' for p in polys(f['geometry'])]   # 北方領土は日本の公式の地図に合わせて日本に入れる
    m = draw(ps) >= .5
    if a == 'MAR': m &= LAT > 27.667   # 西サハラは帰属が決まっていないので、どの国のピースにも入れない
    if a in ('USA', 'CAN'): m &= ~lakes   # 五大湖は湖のまま残す
    m &= pid == 0; pid[m] = i + 1; main = m
    if a == 'USA': main = m & (LAT < 49.5) & (LAT > 24) & (LON < -60)
    u = (VX[main] * WT[main][:, None]).sum(0); u /= np.linalg.norm(u); ang = lambda k: float(np.degrees(np.arccos(np.clip(VX[k] @ u, -1, 1)).max())); t = TOWN.get((town, a)) or EXTRA[town]
    info.append({'a': a, 'n': name, 'lon': round(math.degrees(math.atan2(u[0], u[2])), 2), 'lat': round(math.degrees(math.asin(u[1])), 2), 'r': round(ang(main), 2), 'sr': round(min(56, ang(m)), 2), 'c': list(t)})
    print(a, name, info[-1]['lon'], info[-1]['lat'], 'r', info[-1]['r'], info[-1]['sr'], town, t, 'マス', int(m.sum()), '線', len(ps))
IX = {a: i + 1 for i, a in enumerate(PIECES)}
Image.fromarray(np.stack([c, pid, np.zeros_like(pid)], -1).astype(np.uint8)).save(os.path.join(OUT, 'map.png'), optimize=True)
P = [f['properties'] for f in load('ne_50m_populated_places_simple.geojson')]; P = sorted((p for p in P if p['pop_max'] >= 1.2e6), key=lambda p: -p['pop_max'])
json.dump({'pieces': info, 'routes': [{'n': n, 'o': [IX[a] for a in r.split()]} for n, r in ROUTES], 'lights': [[round(p['longitude'], 1), round(p['latitude'], 1), 2 if p['pop_max'] > 6e6 else 1] for p in P]}, open(os.path.join(OUT, 'map.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
print('都市の明かり', len(P), 'map.png', os.path.getsize(os.path.join(OUT, 'map.png')))
