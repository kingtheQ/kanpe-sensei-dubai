# -*- coding: utf-8 -*-
"""くっつき方 3パターン(stick2_1229.js)の物の絵。32x32 のドット絵(仮の絵)を1枚の帯 tour/assets/art/stick2-1229-items.png にまとめる。並びは KEYS。
絵の元: Noto Color Emoji(Apache License 2.0。words/NOTICE.txt と同じ)。人・ロゴ・旗は描かない。使い方: python3 tour-src/stick2_1229_art.py [一覧.png]"""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(os.path.dirname(HERE), 'tour', 'assets', 'art', 'stick2-1229-items.png')
EM = dict(walk='👟', swim='🛟', run='🎽', ride='🚲', drive='🚗', drink='🍹', hike='🥾', pocket='👖', bag='🎒', box='📦', bath='🛁', bed='🛏️', car='🚙', garden='🌻', house='🏠', tokyo='🗼', sea='🌊', sky='☁️', space='🪐', world='🌍',
 bird='🕊️', plane='✈️', sat='🛰️', moon='🌕', comet='☄️', galaxy='🌌', coffee='☕', snow='⛄', rain='☔', water='💧', kitchen='🍳', mirror='🪞', school='🏫', office='🏢', hospital='🏥', train='🚃', bus='🚌', taxi='🚕', ship='🚢', hotel='🏨', room='🚪',
 bank='🏦', park='🌳', forest='🌲', river='🏞️', mountain='⛰️', city='🏙️', morning='🌅', evening='🌇', spring='🌸', summer='🍉', winter='❄️', fall='🍁', love='❤️', book='📖', movie='🎬', dream='💭', japan='🗾', hat='🎩', cup='🥤', soup='🍲', zoo='🦁',
 castle='🏰', dark='🌑', sun='☀️', shop='🏪', restaurant='🍽️', airport='🛫', station='🚉', museum='🏛️', music='🎵', phone='📱', dog='🐕', star='🌟', fire='🔥', web='💻', trip='🗺️', friends='🎈', team='🧰', home='🏡', tea='🍵', days='📅')
KEYS = sorted(EM)
def main():
    sys.path.insert(0, os.path.join(HERE, 'wordart')); import pix; from PIL import Image
    ims = [pix.render([('e', EM[k], 80, 80, 146)]) for k in KEYS]; o = Image.new('RGBA', (32 * len(ims), 32))
    for i, im in enumerate(ims): o.paste(im, (32 * i, 0))
    o.save(OUT, optimize=True); print(len(ims), os.path.getsize(OUT))
    if len(sys.argv) > 1: pix.sheet(list(zip(KEYS, [''] * len(ims), ims)), sys.argv[1], '', 14, 100, 3)
if __name__ == '__main__': main()
