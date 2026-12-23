# London word-card pictures (32x32 pixel art via pix.py). One recipe per word.
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))))
import pix

OL = '#10131f'


def rain_lines(x0, y0, x1, y1, step, length, col, width=4, slant=6):
    out = []
    row = 0
    y = y0
    while y < y1:
        x = x0 + (row % 2) * step // 2
        while x < x1:
            out.append(('line', col, [(x, y), (x - slant, y + length)], width))
            x += step
        y += step
        row += 1
    return out


RECIPES = {
    # one-wheeled cycle: juggler on top of a single wheel on a pole
    'unicycle': [
        ('ell', '#2b2b30', 46, 100, 114, 158), ('ell', '#c9ccd2', 58, 112, 102, 146),
        ('line', '#2b2b30', [(80, 112), (80, 146)], 6), ('line', '#2b2b30', [(58, 129), (102, 129)], 6),
        ('rect', '#8a8f99', 75, 78, 85, 128),
        ('rrect', '#2b2b2b', 58, 72, 102, 84, 4),
        ('e', '🤹', 80, 40, 92, {'crop': (0, 0, 1, 0.75)}),
    ],
    'raven': [('e', '🐦\u200d⬛', 80, 82, 146), ('poly', '#2a2a30', [(18, 52), (4, 60), (20, 64)])],
    # grey cloud with very light, thin, sparse rain
    'drizzle': [('bg', '#e2ebf3'), ('rect', '#e2ebf3', 0, 0, 160, 160),
                ('e', '☁️', 80, 46, 136, {'tint': '#7c8794', 'tk': .75})] + rain_lines(26, 86, 150, 150, 26, 12, '#3a68b8', 4, 3),
    # street musician with guitar and open case with coins
    'busker': [
        ('e', '🧍', 54, 80, 150),
        ('e', '🎸', 62, 92, 96, {'rot': 30, 'tint': '#8a5a2a', 'tk': .7}),
        ('poly', '#5a3a22', [(100, 124), (156, 124), (152, 156), (104, 156)]),
        ('rect', '#a23a3a', 106, 130, 150, 150),
        ('ell', '#f2c94c', 112, 134, 124, 146), ('ell', '#f2c94c', 128, 136, 140, 148),
    ],
    # castle on an island surrounded by a ring of water
    'moat': [
        ('ell', '#3d8fd6', 6, 92, 154, 156), ('ell', '#7cc0f0', 14, 100, 146, 150),
        ('ell', '#6aa84f', 34, 104, 126, 140),
        ('e', '🏰', 80, 72, 92),
        ('line', '#ffffff', [(20, 140), (36, 140)], 3), ('line', '#ffffff', [(124, 142), (140, 140)], 3),
    ],
    # bridge with two towers and the middle lifting up
    'drawbridge': [
        ('rect', '#3d8fd6', 4, 118, 156, 156),
        ('rect', '#8d8f96', 14, 30, 46, 120), ('poly', '#5b6270', [(10, 30), (30, 4), (50, 30)]),
        ('rect', '#8d8f96', 114, 30, 146, 120), ('poly', '#5b6270', [(110, 30), (130, 4), (150, 30)]),
        ('rect', '#2f3a56', 24, 44, 36, 64), ('rect', '#2f3a56', 124, 44, 136, 64),
        ('rect', '#7a4a26', 0, 92, 46, 106), ('rect', '#7a4a26', 114, 92, 160, 106),
        ('poly', '#7a4a26', [(46, 92), (62, 46), (74, 50), (60, 106), (46, 106)]),
        ('poly', '#7a4a26', [(114, 92), (98, 46), (86, 50), (100, 106), (114, 106)]),
        ('e', '⛵', 80, 102, 46),
    ],
    'raindrop': pix.auto('💧', 140),
    # pair of green rubber boots
    'wellies': [
        ('e', '👢', 58, 82, 128, {'tint': '#2f8a3a', 'tk': .8}),
        ('e', '👢', 104, 86, 128, {'tint': '#2f8a3a', 'tk': .8}),
    ],
    # performer on tall stilts
    'stilts': [
        ('e', '🧍', 80, 30, 62, {'crop': (0, 0, 1, 0.55)}),
        ('rect', '#2f5fae', 60, 52, 78, 94), ('rect', '#2f5fae', 84, 52, 102, 94),
        ('rect', '#d94040', 60, 60, 78, 68), ('rect', '#d94040', 84, 60, 102, 68),
        ('rect', '#d94040', 60, 76, 78, 84), ('rect', '#d94040', 84, 76, 102, 84),
        ('rect', '#a0703c', 62, 92, 74, 156), ('rect', '#a0703c', 88, 92, 100, 156),
        ('rect', '#6b4420', 52, 104, 74, 112), ('rect', '#6b4420', 88, 104, 110, 112),
    ],
    # small brown bird with orange-red breast
    'robin': [
        ('e', '🐦', 80, 80, 140, {'tint': '#8a6a4a', 'tk': .85}),
        ('ell', '#e8622a', 22, 58, 74, 112),
    ],
    'badger': pix.auto('🦡', 150),
    # round metal bin with lid
    'dustbin': [
        ('poly', '#a7adb6', [(34, 50), (126, 50), (118, 150), (42, 150)]),
        ('rect', '#7f8690', 50, 56, 56, 146), ('rect', '#7f8690', 76, 56, 84, 148), ('rect', '#7f8690', 104, 56, 110, 146),
        ('ell', '#8a919c', 24, 34, 136, 58), ('ell', '#b9bfc8', 30, 30, 130, 50),
        ('rrect', '#5b6270', 66, 16, 94, 34, 6), ('erase', 72, 22, 88, 30),
    ],
    # golden royal chair with red cushion
    'throne': [
        ('poly', '#e0a82e', [(44, 70), (44, 26), (62, 12), (80, 24), (98, 12), (116, 26), (116, 70)]),
        ('rect', '#b8262e', 56, 30, 104, 82),
        ('rect', '#e0a82e', 30, 80, 130, 100),
        ('rrect', '#b8262e', 38, 72, 122, 92, 6),
        ('rect', '#c58f1e', 36, 98, 50, 150), ('rect', '#c58f1e', 110, 98, 124, 150),
        ('rect', '#e0a82e', 22, 64, 38, 106), ('rect', '#e0a82e', 122, 64, 138, 106),
        ('ell', '#f6d35b', 72, 4, 88, 20),
    ],
    # yellow trumpet flower
    'daffodil': [
        ('line', '#3f8f3a', [(80, 90), (82, 154)], 8),
        ('poly', '#4fa046', [(84, 150), (112, 96), (92, 150)]),
        ('poly', '#f5d63c', [(80, 14), (96, 46), (132, 40), (108, 66), (124, 98), (88, 82), (60, 104), (66, 72), (30, 58), (64, 44)]),
        ('ell', '#f08a1c', 62, 40, 100, 78), ('ell', '#c8640c', 70, 48, 92, 70),
    ],
    # bright green parakeet on a branch
    'parakeet': [
        ('line', '#7a5028', [(10, 136), (150, 128)], 10),
        ('e', '🦜', 80, 72, 128, {'tint': '#3cc24a', 'tk': .6}),
    ],
    # black folded umbrella with curved handle
    'brolly': [('e', '🌂', 80, 80, 150, {'tint': '#2a2d36', 'tk': .85})],
    # jester: face with two-colour three-point hat with bells
    'jester': [
        ('e', '🙂', 80, 104, 88),
        ('poly', '#d93a3a', [(40, 76), (14, 30), (66, 60), (80, 10), (80, 76)]),
        ('poly', '#2f8a3a', [(80, 76), (80, 10), (94, 60), (146, 30), (120, 76)]),
        ('rect', '#f2c94c', 38, 70, 122, 80),
        ('ell', '#f2c94c', 4, 20, 24, 40), ('ell', '#f2c94c', 70, 0, 90, 18), ('ell', '#f2c94c', 136, 20, 156, 40),
    ],
    # round roofed music stage in a park
    'bandstand': [
        ('rect', '#6aa84f', 6, 140, 154, 156),
        ('poly', '#2f7a4a', [(80, 10), (146, 56), (14, 56)]),
        ('rect', '#ffffff', 14, 56, 146, 66),
        ('rect', '#ffffff', 22, 66, 30, 124), ('rect', '#ffffff', 60, 66, 68, 124), ('rect', '#ffffff', 92, 66, 100, 124), ('rect', '#ffffff', 130, 66, 138, 124),
        ('rect', '#b55a3a', 10, 120, 150, 142),
        ('e', '🎺', 80, 98, 40),
    ],
    # purple spiky flower
    'thistle': [
        ('line', '#3f7f3a', [(80, 90), (80, 156)], 8),
        ('poly', '#4f9a46', [(80, 120), (40, 100), (52, 118), (36, 124), (80, 136)]),
        ('poly', '#4f9a46', [(80, 132), (124, 110), (112, 128), (128, 134), (80, 146)]),
        ('poly', '#9b4fc8', [(50, 50), (56, 14), (66, 44), (74, 8), (82, 44), (92, 8), (98, 44), (108, 14), (112, 50)]),
        ('ell', '#9b4fc8', 52, 28, 110, 56),
        ('ell', '#5fa84a', 54, 48, 106, 100),
        ('line', '#2f6a2a', [(58, 60), (104, 92)], 3), ('line', '#2f6a2a', [(104, 60), (58, 92)], 3),
        ('line', '#2f6a2a', [(54, 74), (40, 70)], 4), ('line', '#2f6a2a', [(106, 74), (120, 70)], 4),
    ],
}
