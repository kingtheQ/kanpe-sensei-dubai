# Honolulu word-card pictures (32x32 pixel art via pix.py). One recipe per word.
import math
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
import pix

SAND = '#f0d690'
SEA = '#3d8fd6'


def star(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def spikes(cx, cy, r0, r1, n, col, width=5):
    out = []
    for i in range(n):
        a = math.radians(i * 360 / n)
        out.append(('line', col, [(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + r1 * math.cos(a), cy + r1 * math.sin(a))], width))
    return out


def _cane_leaves(x, y, a='#4fa046', b='#3f8f3a'):
    """long blade leaves on top of a sugarcane stalk"""
    return [('line', a, [(x, y), (x - 24, y - 14), (x - 46, y + 6)], 7), ('line', b, [(x, y), (x + 20, y - 22), (x + 44, y - 6)], 7),
            ('line', a, [(x, y), (x - 6, y - 30), (x + 8, y - 48)], 7), ('line', b, [(x, y), (x + 26, y + 2), (x + 40, y + 26)], 6)]


RECIPES = {
    'insect': pix.auto('🪲', 146),
    # aunt: a woman with a hibiscus in her hair, holding hands with a small niece
    'aunt': [
        ('e', '🧍\u200d♀️', 58, 80, 150),
        ('e', '🌺', 38, 20, 38),
        ('e', '🧒', 126, 112, 52),
        ('rect', '#2f5fae', 108, 136, 144, 158),
    ],
    'volcano': pix.auto('🌋', 150),
    # green seaweed strands under water
    'seaweed': [('bg', '#8fd0f0'), ('rect', '#8fd0f0', 0, 0, 160, 160),
                ('rect', SAND, 0, 140, 160, 160),
                ('line', '#2f8a3a', [(30, 146), (22, 118), (36, 90), (24, 60), (36, 30)], 14),
                ('line', '#3fa64a', [(70, 146), (80, 112), (66, 80), (80, 46), (70, 14)], 14),
                ('line', '#2f8a3a', [(112, 146), (104, 116), (118, 86), (106, 56)], 14),
                ('line', '#3fa64a', [(142, 146), (150, 120), (138, 96)], 12)],
    'shark': pix.auto('🦈', 150),
    # sandcastle with a little bucket
    'sandcastle': [
        ('ell', '#d8b868', 4, 122, 156, 158),
        ('e', '🏰', 74, 80, 124, {'tint': '#e0c070', 'tk': .9}),
        ('e', '🪣', 136, 128, 40, {'tint': '#e0533a', 'tk': .6}),
    ],
    # orange five-armed starfish on sand
    'starfish': [('bg', SAND), ('rect', SAND, 0, 0, 160, 160),
                 ('poly', '#e8742a', star(80, 84, 76, 30)),
                 ('poly', '#f29a4a', star(80, 84, 40, 18)),
                 ('ell', '#b8501a', 74, 78, 86, 90), ('ell', '#b8501a', 76, 40, 84, 48), ('ell', '#b8501a', 40, 72, 48, 80),
                 ('ell', '#b8501a', 112, 72, 120, 80), ('ell', '#b8501a', 52, 112, 60, 120), ('ell', '#b8501a', 100, 112, 108, 120)],
    # pink scallop-type seashell (fan with ribs)
    'seashell': [
        ('pie', '#f2a0b0', 14, 20, 146, 152, 200, 340),
        ('poly', '#f2a0b0', [(80, 86), (20, 66), (140, 66)]),
        ('poly', '#e07890', [(60, 120), (100, 120), (110, 150), (50, 150)]),
        ('line', '#d0607a', [(80, 120), (28, 54)], 5), ('line', '#d0607a', [(80, 120), (54, 30)], 5),
        ('line', '#d0607a', [(80, 120), (80, 22)], 5), ('line', '#d0607a', [(80, 120), (106, 30)], 5),
        ('line', '#d0607a', [(80, 120), (132, 54)], 5),
    ],
    # glowing lava flowing down black rock
    'lava': [('bg', '#2b2420'), ('rect', '#2b2420', 0, 0, 160, 160),
             ('poly', '#4a3a30', [(0, 40), (50, 20), (110, 30), (160, 10), (160, 160), (0, 160)]),
             ('line', '#f2581a', [(60, 26), (70, 60), (52, 96), (70, 130), (60, 160)], 22),
             ('line', '#f2581a', [(120, 24), (112, 70), (128, 110), (118, 160)], 16),
             ('line', '#ffc23a', [(62, 30), (70, 60), (54, 96), (70, 130), (62, 160)], 8),
             ('line', '#ffc23a', [(120, 30), (113, 70), (127, 110), (119, 160)], 5),
             ('ell', '#f2581a', 6, 120, 30, 136)],
    # black spiky ball on a rock
    'sea urchin': [
        ('ell', '#7f8690', 10, 120, 150, 160),
    ] + spikes(80, 80, 20, 70, 16, '#2b2030', 7) + [
        ('ell', '#3a2a40', 42, 42, 118, 118),
        ('ell', '#5a4060', 56, 52, 84, 76),
    ],
    # big whale jumping out of the water
    'humpback': [
        ('e', '🐋', 82, 68, 138, {'rot': 28}),
        ('rect', SEA, 4, 120, 156, 156),
        ('poly', '#ffffff', [(30, 122), (44, 100), (56, 118), (70, 96), (84, 120), (100, 100), (112, 120), (126, 104), (136, 122)]),
    ],
    # tall green sugarcane stalks with joints
    'sugarcane': [op for x in (40, 80, 120) for op in (('rect', '#9a5a8a', x - 8, 44, x + 8, 156),)
                  + tuple(('rect', '#5e2e50', x - 9, y, x + 9, y + 5) for y in range(60, 150, 22))]
    + _cane_leaves(40, 48) + _cane_leaves(80, 40) + _cane_leaves(120, 50),
    # green gecko on a light wall
    'gecko': [('e', '🦎', 80, 80, 150, {'rot': 30})],
    'conch': pix.auto('🐚', 148),
    # grey smooth piece of driftwood lying on sand
    'driftwood': [
        ('ell', SAND, 0, 110, 160, 158),
        ('poly', '#a89a86', [(6, 120), (26, 106), (66, 100), (106, 92), (126, 76), (146, 62), (156, 70), (142, 88), (156, 96), (152, 108),
                             (120, 110), (80, 122), (36, 132), (10, 136)]),
        ('poly', '#a89a86', [(60, 104), (46, 78), (58, 74), (74, 100)]),
        ('line', '#7a6e5e', [(24, 124), (110, 104)], 5), ('line', '#7a6e5e', [(56, 122), (136, 100)], 4), ('ell', '#7a6e5e', 88, 104, 100, 114),
    ],
    # blue fish with big wing-like fins gliding over waves
    'flying fish': [
        ('poly', '#9ad0f4', [(70, 66), (90, 6), (110, 20), (96, 70)]),
        ('poly', '#9ad0f4', [(60, 80), (30, 120), (66, 116), (84, 84)]),
        ('e', '🐟', 80, 72, 118, {'tint': '#2f6fc0', 'tk': .7}),
        ('line', SEA, [(4, 140), (24, 130), (44, 140), (64, 130), (84, 140), (104, 130), (124, 140), (144, 130), (158, 138)], 8),
        ('line', '#ffffff', [(40, 76), (20, 82)], 4), ('line', '#ffffff', [(46, 88), (26, 96)], 4),
    ],
    # brown myna with black head, yellow beak and yellow eye patch
    'myna': [
        ('poly', '#3a2a20', [(110, 80), (156, 104), (150, 116), (108, 100)]),
        ('ell', '#7a5030', 36, 56, 124, 120),
        ('ell', '#22201e', 14, 16, 76, 74),
        ('poly', '#f2c230', [(18, 40), (-4, 48), (18, 56)]),
        ('ell', '#f2c230', 34, 30, 58, 52), ('ell', '#10131f', 40, 36, 50, 46),
        ('ell', '#5a3820', 64, 66, 118, 104), ('ell', '#f4f4f4', 96, 84, 112, 96),
        ('line', '#f2c230', [(66, 118), (62, 148)], 6), ('line', '#f2c230', [(90, 118), (94, 148)], 6),
        ('line', '#f2c230', [(50, 148), (74, 148)], 5), ('line', '#f2c230', [(84, 148), (106, 148)], 5),
    ],
    # green round bumpy fruit hanging on a branch with a big leaf
    'breadfruit': [
        ('line', '#6b4420', [(10, 20), (150, 14)], 8),
        ('line', '#6b4420', [(80, 18), (80, 40)], 5),
        ('poly', '#2f8a3a', [(96, 18), (150, 30), (138, 46), (154, 60), (128, 70), (138, 86), (110, 74), (100, 40)]),
        ('ell', '#8ac046', 30, 36, 130, 136),
    ] + [('ell', '#6fa83a', x, y, x + 12, y + 12) for x, y in [(50, 54), (76, 50), (100, 62), (44, 82), (70, 78), (96, 90), (60, 106), (86, 112)]],
    # wide banyan tree with many hanging roots
    'banyan': [
        ('rect', '#6aa84f', 0, 146, 160, 156),
        ('ell', '#3f8f3a', 0, 8, 160, 80),
        ('ell', '#5aac4a', 14, 4, 90, 54), ('ell', '#5aac4a', 76, 10, 150, 58),
        ('rect', '#6b4420', 66, 60, 94, 150),
    ] + [('line', '#7a5030', [(x, 64), (x + (2 if x % 2 else -2), 148)], 4) for x in (14, 28, 42, 54, 106, 118, 132, 146)],
    # metal water canteen with cap and shoulder strap
    'canteen': [
        ('line', '#6b4420', [(56, 40), (20, 10), (4, 60), (40, 150), (60, 120)], 7),
        ('rrect', '#3d7fd0', 48, 40, 112, 152, 18), ('rect', '#2f5fae', 48, 70, 112, 78), ('rect', '#2f5fae', 48, 124, 112, 132),
        ('rrect', '#9aa3ad', 54, 14, 106, 44, 8), ('rect', '#7f8690', 54, 30, 106, 36),
        ('rect', '#d6e8f8', 60, 86, 70, 116),
    ],
}
