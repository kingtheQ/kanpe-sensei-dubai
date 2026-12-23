# Word-card pictures for doh (Doha). Work canvas 160x160.
import sys, math, random
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))); sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import pix
from kit_hnrd import xf

R = {}

R['clothes'] = [
    ('e', '👗', 114, 84, 124),
    ('e', '👖', 48, 116, 82, {'rot': 8}),
    ('e', '👕', 52, 52, 92),
]

R['tooth'] = pix.auto('🦷', 146)


def maze_ops(n=7, x0=10, cell=20, seed=7):
    rnd = random.Random(seed)
    walls_h = [[True] * n for _ in range(n + 1)]   # horizontal walls: (row line r, col c)
    walls_v = [[True] * (n + 1) for _ in range(n)]  # vertical walls: (row r, col line c)
    seen = set()
    stack = [(0, 0)]
    seen.add((0, 0))
    while stack:
        r, c = stack[-1]
        nb = [(r + dr, c + dc) for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= r + dr < n and 0 <= c + dc < n and (r + dr, c + dc) not in seen]
        if not nb:
            stack.pop()
            continue
        nr, nc = rnd.choice(nb)
        if nr != r:
            walls_h[max(r, nr)][c] = False
        else:
            walls_v[r][max(c, nc)] = False
        seen.add((nr, nc))
        stack.append((nr, nc))
    walls_v[0][0] = False          # entrance (top-left, left side)
    walls_v[n - 1][n] = False      # exit (bottom-right, right side)
    ops = []
    for r in range(n + 1):
        for c in range(n):
            if walls_h[r][c]:
                y = x0 + r * cell
                ops.append(('rect', '#33407a', x0 + c * cell - 3, y - 3, x0 + (c + 1) * cell + 3, y + 3))
    for r in range(n):
        for c in range(n + 1):
            if walls_v[r][c]:
                x = x0 + c * cell
                ops.append(('rect', '#33407a', x - 3, x0 + r * cell - 3, x + 3, x0 + (r + 1) * cell + 3))
    return ops


R['maze'] = [('bg', '#f3e6c4')] + maze_ops() + [('ell', '#e0302a', 14, 14, 26, 26)]

R['dunes'] = pix.auto('🏜️', 148)
R['lizard'] = pix.auto('🦎', 148)
R['scorpion'] = pix.auto('🦂', 146)

seeds = []
rnd = random.Random(3)
for i in range(40):
    a = rnd.uniform(0, 2 * math.pi)
    rr = rnd.uniform(0, 26)
    x, y = 110 + rr * math.cos(a), 110 + rr * math.sin(a)
    seeds.append(('ell', '#e0183c', x - 5, y - 5, x + 5, y + 5))
R['pomegranate'] = [
    ('poly', '#8e1424', [(42, 34), (38, 16), (50, 26), (56, 12), (62, 26), (74, 16), (70, 34)]),
    ('ell', '#c22a3a', 8, 28, 104, 124),
    ('ell', '#e0606a', 22, 44, 44, 64),
    ('ell', '#a81c2c', 72, 70, 152, 150),
    ('ell', '#f4e2c4', 78, 76, 146, 144),
    ('line', '#f4e2c4', [(112, 80), (112, 140)], 4),
] + seeds

R['beard'] = pix.auto('🧔', 146)

R['mustache'] = xf([
    ('e', '👃', 80, 38, 66),
    ('poly', '#2a1e18', [(80, 78), (60, 68), (36, 70), (18, 84), (10, 104), (16, 118), (24, 110), (22, 98), (30, 92), (44, 98), (64, 102), (80, 94)]),
    ('poly', '#2a1e18', [(80, 78), (100, 68), (124, 70), (142, 84), (150, 104), (144, 118), (136, 110), (138, 98), (130, 92), (116, 98), (96, 102), (80, 94)]),
    ('line', '#4a3a30', [(60, 80), (40, 82)], 4), ('line', '#4a3a30', [(100, 80), (120, 82)], 4),
], dy=14, s=1.06)

R['grouper'] = [('e', '🐟', 80, 80, 156, {'tint': '#9c6c3c', 'tk': 0.9})] + [
    ('line', '#5a4028', [(x, 64 + abs(x - 90) * 0.2), (x - 4, 112 - abs(x - 90) * 0.2)], 10) for x in (62, 86, 110)] + [
    ('ell', '#e08a3a', x - 4, y - 4, x + 4, y + 4) for (x, y) in ((74, 78), (98, 74), (76, 100), (122, 92), (98, 102))] + [
    ('ell', '#d8b08a', 2, 80, 28, 106), ('line', '#5a4028', [(4, 93), (26, 93)], 4)]

R['thermometer'] = [
    ('e', '☀️', 126, 36, 64),
    ('e', '🌡️', 70, 84, 150),
    ('rect', '#e8403a', 64, 18, 76, 110),
]

R['hourglass'] = pix.auto('⏳', 146)

R['dromedary'] = [
    ('e', '🐪', 80, 82, 152),
    ('ell', '#f4b046', 70, 20, 134, 84),
    ('ell', '#e09a38', 100, 30, 124, 50),
]

R['fort'] = [
    ('rect', '#c89a58', 4, 140, 156, 152),
    ('rect', '#d8b072', 26, 70, 134, 142),
] + [('rect', '#d8b072', x, 60, x + 12, 72) for x in range(30, 130, 20)] + [
    ('rrect', '#c8a062', 6, 40, 44, 142, 10),
    ('rrect', '#c8a062', 116, 40, 154, 142, 10),
] + [('rect', '#c8a062', x, 30, x + 10, 42) for x in (8, 30, 118, 140)] + [
    ('rect', '#4a3424', 20, 64, 28, 82), ('rect', '#4a3424', 132, 64, 140, 82),
    ('rect', '#6a4428', 66, 104, 94, 142), ('ell', '#6a4428', 66, 92, 94, 116),
]

bars = [('line', '#c8a030', [(x, 46), (x, 136)], 5) for x in range(36, 128, 15)]
R['birdcage'] = [
    ('arc', '#c8a030', 70, 2, 90, 20, 180, 360, 5),
    ('line', '#c8a030', [(80, 12), (80, 24)], 5),
    ('pie', '#e8c050', 28, 22, 132, 74, 180, 360),
    ('pie', '#fbf6ea', 38, 32, 122, 70, 180, 360),
] + bars + [
    ('rect', '#c8a030', 28, 46, 132, 52),
    ('line', '#8a5a2a', [(44, 112), (116, 112)], 6),
    ('e', '🐤', 78, 90, 52),
    ('rect', '#b88a20', 22, 134, 138, 150),
]

RECIPES = R
