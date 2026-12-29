# -*- coding: utf-8 -*-
"""くっつき方の物の絵(32x32 のドット絵。仮の絵)。単語カードと同じ道具(wordart/pix.py)で作り、1枚の帯 tour/assets/art/stick1229-items.png にまとめる。並びは KEYS(js の絵の番号)。
絵の元: Noto Color Emoji(Apache License 2.0。words/NOTICE.txt と同じ)＋図形。人の絵は作らない(友達・家族・仲間・自分は、いまある絵をそのまま縮めて使う)。
使い方: python3 tour-src/stick1229_art.py [一覧.png]"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); A = os.path.join(ROOT, 'tour', 'assets', 'art')
OUT = os.path.join(A, 'stick1229-items.png')
def cal(c, n):   # こよみ: 上の帯の色と、印の数(曜日が違うと分かるだけ)
    return [('rrect', '#fffaf0', 22, 26, 138, 142, 10), ('rect', c, 22, 26, 138, 60), ('rect', '#3a2a1a', 46, 14, 56, 40), ('rect', '#3a2a1a', 104, 14, 114, 40)] + [('rect', c if i == n else '#c9bfa5', 34 + (i % 4) * 25, 74 + (i // 4) * 30, 34 + (i % 4) * 25 + 16, 74 + (i // 4) * 30 + 18) for i in range(8)]
E = lambda ch, s=146: [('e', ch, 80, 80, s)]
R = {
 'walk': E('👟'), 'beach': E('🏖️'), 'shop': E('🛍️'), 'milk': E('🥛'), 'tokyo': E('🗼'), 'station': E('🚉'), 'sea': E('🌊'), 'house': E('🏠'),
 'sugar': [('poly', '#ffffff', [(24, 74), (64, 56), (104, 74), (64, 92)]), ('poly', '#dfe6ef', [(24, 74), (64, 92), (64, 138), (24, 120)]), ('poly', '#c3cedb', [(64, 92), (104, 74), (104, 120), (64, 138)]), ('poly', '#ffffff', [(66, 36), (102, 20), (138, 36), (102, 52)]), ('poly', '#dfe6ef', [(66, 36), (102, 52), (102, 92), (66, 76)]), ('poly', '#c3cedb', [(102, 52), (138, 36), (138, 76), (102, 92)])],
 'here': E('🪑'), 'togo': E('🥡'), 'floor3': E('🏢'), 'web': [('rrect', '#2a3550', 14, 22, 146, 118, 10), ('rect', '#8ec9f0', 24, 32, 136, 108), ('rect', '#ffe08a', 32, 40, 78, 72), ('rect', '#ff7a4d', 86, 40, 128, 52), ('rect', '#fffaf0', 86, 58, 128, 66), ('rect', '#fffaf0', 86, 72, 118, 80), ('rect', '#5bbf8a', 32, 80, 128, 100), ('rect', '#2a3550', 66, 118, 94, 134), ('rect', '#2a3550', 46, 132, 114, 142)],
 'cafe': E('☕'), 'home': E('🏡'), 'laptop': E('💻'), 'nine5': E('🕘'), 'dog': E('🐕'), 'phone': E('📱', 140), 'music': E('🎵', 136), 'food': E('🍜'), 'travel': E('🧳', 140), 'train': E('🚃'), 'lunch': E('🍱'),
 'radio': E('📻'), 'rain': E('🌧️'), 'free': E('🎈', 140), 'bed': E('🛏️'), 'headph': E('🎧'), 'tea': E('🍵'), 'drink': E('🍹'), 'hotel': E('🏨'), 'corner': E('🚏', 142), 'trip': E('🗺️'), 'rome': E('🏛️'), 'plane': E('✈️'), 'ship': E('🚢'), 'river': E('🏞️'), 'park': E('🌳'), 'market': E('🧺'),
 'bus': E('🚌'), 'line': [('rect', '#ffb300', 20, 24, 34, 130), ('rect', '#ffb300', 126, 24, 140, 130), ('rect', '#ffb300', 73, 24, 87, 130), ('poly', '#c0392b', [(30, 42), (76, 66), (76, 82), (30, 58)]), ('poly', '#c0392b', [(130, 42), (84, 66), (84, 82), (130, 58)]), ('rect', '#7a5a10', 10, 130, 44, 142), ('rect', '#7a5a10', 63, 130, 97, 142), ('rect', '#7a5a10', 116, 130, 150, 142)],
 'airport': E('🛫'), 'cook': E('🍳'), 'animal': E('🦒'), 'names': E('📛', 140), 'stars': E('🌟', 140), 'key': E('🔑', 140), 'dinner': E('🍽️'), 'room': E('🚪', 146),
 'roof': [('poly', '#c0503a', [(80, 14), (150, 78), (134, 92), (80, 44), (26, 92), (10, 78)]), ('rect', '#8a5a34', 112, 18, 128, 56), ('rect', '#f4e4bc', 34, 88, 126, 142), ('rect', '#8ec9f0', 64, 100, 96, 124)],
 'morning': E('🌅'), 'after': E('☀️', 140), 'evening': E('🌇'), 'night': E('🌙', 136), 'sun': cal('#e8590c', 0), 'mon': cal('#2f6db5', 1), 'fri': cal('#7a4fc0', 5), 'spring': E('🌸', 142), 'noon': E('🕛'), 'days3': E('🗓️'), 'week': E('🎡'), 'min10': E('⏱️', 142),
}
OLD = {'people': 'words/passengers.png', 'foot': 'words/footprints.png', 'team': 'words/colleagues.png', 'family': 'words/grandmother.png'}      # いまある単語カードの絵
HEAD = {'myself': ('room-king-idle.png', .47), 'friends': ('npc/fr19h90-hon.png', .56)}                          # いまある人物の絵の頭だけ(縮めるだけ)
KEYS = sorted(list(R) + list(OLD) + list(HEAD))
def head(p, k):
    from PIL import Image
    im = Image.open(os.path.join(A, p)).convert('RGBA'); im = im.crop(im.getbbox()); im = im.crop((0, 0, im.width, int(im.height * k))); im = im.crop(im.getbbox())
    s = 30 / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.NEAREST); o = Image.new('RGBA', (32, 32)); o.paste(im, ((32 - im.width) // 2, 31 - im.height), im); return o
def main():
    sys.path.insert(0, os.path.join(HERE, 'wordart')); import pix; from PIL import Image
    ims = [pix.render(R[k]) if k in R else Image.open(os.path.join(A, OLD[k])).convert('RGBA') if k in OLD else head(*HEAD[k]) for k in KEYS]
    o = Image.new('RGBA', (32 * len(ims), 32))
    for i, im in enumerate(ims): o.paste(im, (32 * i, 0))
    o.save(OUT, optimize=True); print(len(ims), os.path.getsize(OUT))
    if len(sys.argv) > 1: pix.sheet(list(zip(KEYS, [''] * len(ims), ims)), sys.argv[1], '', 12, 120, 3)
if __name__ == '__main__': main()
