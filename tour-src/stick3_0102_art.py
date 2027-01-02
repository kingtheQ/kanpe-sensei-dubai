# -*- coding: utf-8 -*-
"""くっつき方 試作3(stick3_0102.js)の物の絵。32x32 のドット絵(仮の絵)を1枚の帯 tour/assets/art/stick3-0102-items.png にまとめる。並びは KEYS。
絵の元: Noto Color Emoji(Apache License 2.0。words/NOTICE.txt と同じ)。人・ロゴ・旗は描かない。使い方: python3 tour-src/stick3_0102_art.py [一覧.png]"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), 'tour', 'assets', 'art', 'stick3-0102-items.png')
EM = dict(walk='👟', swim='🛟', ride='🚲', drive='🚗', drink='🍹', dog='🐕', cat='🐈', lion='🦁', elephant='🐘', umbrella='☂️', moon='🌕', sun='☀️', cloud='☁️', snowman='⛄', earth='🌍', saturn='🪐', cookie='🍪', car='🚙', heart='❤️', camera='📷', penguin='🐧', lowsun='🌞')
KEYS = sorted(EM)
def main():
    sys.path.insert(0, os.path.join(HERE, 'wordart')); import pix; from PIL import Image
    ims = [pix.render([('e', EM[k], 80, 80, 146)]) for k in KEYS]; o = Image.new('RGBA', (32 * len(ims), 32))
    for i, im in enumerate(ims): o.paste(im, (32 * i, 0))
    o.save(OUT, optimize=True); print(len(ims), os.path.getsize(OUT))
    if len(sys.argv) > 1: pix.sheet(list(zip(KEYS, [''] * len(ims), ims)), sys.argv[1], '', 11, 100, 3)
if __name__ == '__main__': main()
