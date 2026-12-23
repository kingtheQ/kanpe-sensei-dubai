# -*- coding: utf-8 -*-
"""単語カードの絵(1語1枚・32x32のドット絵)を作り直す(2026-12-23 キング「単語カードの絵はクロードに任せてよい。おちゃが一覧で目視して世界観がずれるものを弾く」)。
使い方:
  python3 tour-src/wordart/make.py                 全部の語の絵を tour/assets/art/words/<語>.png に書く
  python3 tour-src/wordart/make.py --sheets DIR    あわせて都市ごとの一覧(コンタクトシート)を DIR/<都市>.png に書く
  python3 tour-src/wordart/make.py beard dunes      その語だけ作り直す(おちゃに弾かれた絵の差し替え)
レシピ: tour-src/wordart/recipes/<都市>.py の RECIPES(語 → 操作の並び。操作は pix.py の説明)。
絵の元: Noto Color Emoji の絵文字(Apache License 2.0 / SIL OFL 1.1。tour/assets/art/words/NOTICE.txt)を土台に、図形を重ねてドット絵に落とす。
必要なもの: Pillow と Noto Color Emoji のフォント(/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf。pix.FONT_PATH)。"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, HERE); sys.path.insert(0, SRC); sys.dont_write_bytecode = True
import pix
import cafe242_data as C
from word_ipa_data import WORD_IPA

OUT = os.path.join(ROOT, 'tour', 'assets', 'art', 'words')


def recipes(code):
    spec = importlib.util.spec_from_file_location('wordart_' + code, os.path.join(HERE, 'recipes', code + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.RECIPES


def main(argv):
    sheets = None
    if '--sheets' in argv:
        i = argv.index('--sheets'); sheets = argv[i + 1]; argv = argv[:i] + argv[i + 2:]
        os.makedirs(sheets, exist_ok=True)
    only = set(argv)
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for (code, _pg, en, _pre) in C.CITY:
        R = recipes(code)
        items = []
        for (w, _e, _f) in C.WORDS[code]:
            im = pix.render(R[w])
            if not only or w in only:
                im.save(os.path.join(OUT, pix.fname(w)), optimize=True)
                n += 1
            items.append((w, WORD_IPA[w], im))
        if sheets:
            G = C.GROUP[code]
            labeled = [('%s [%s]' % (w, G[w]), ipa, im) for (w, ipa, im) in items]
            pix.sheet(labeled, os.path.join(sheets, code + '.png'),
                      '%s  %d words   [A]=first visit lines  [B]=revisit lines  [C]=cafe  [D]=repeat play' % (en, len(items)))
    print('wrote', n, 'pictures')


if __name__ == '__main__':
    main(sys.argv[1:])
