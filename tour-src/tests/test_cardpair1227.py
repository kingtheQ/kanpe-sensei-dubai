# -*- coding: utf-8 -*-
"""発音カード ee·i の2組を reach/rich・seat/sit に替えたことの確認(ブラウザは使わない)。使い方: python3 tour-src/tests/test_cardpair1227.py
2026-12-27 キング「替えてmainに入れて」。遊ぶ人に見える・聞こえる所に、下品な言葉が残っていないかも見る(カードの表・できあがったページ・声の一覧)。"""
import glob, hashlib, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC); sys.path.insert(0, os.path.join(SRC, 'art'))
from PIL import Image
import phocard_data
import cards1227 as K
bad = []


def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)


c = [x for x in phocard_data.payload() if x['id'] == 'pair-ee'][0]
chk('カードの6語', c['words'] == ['reach', 'rich', 'seat', 'sit', 'sheep', 'ship'] == K.WORDS, c['words'])
chk('つまずき検出の語も同じ6語', c['ex'] == sorted(K.WORDS), c['ex'])
chk('例文はそのまま', c['sentence'] == 'What time does the ship leave?', c['sentence'])
full = open(os.path.join(ROOT, 'docs/materials/phonics-cards-v3/full-set-list.md'), encoding='utf-8').read()
row = [l for l in full.splitlines() if l.startswith('| 41 |')][0]
for w, i in K.IPA.items(): chk('配置表の発音記号が、カードの絵を描いた記号と同じ: %s' % w, '%s /%s/' % (w, i) in row)

CAMP = os.path.join(ROOT, 'tour/assets/art/camp'); op = lambda n: Image.open(os.path.join(CAMP, n)).convert('RGB')
p = op('card-pair-ee-v3.png')
chk('絵の大きさは前と同じ', p.size == (1080, 1920))
chk('seat のマスは card-ea の seat と画素まで同じ', p.crop(K.box(3)).tobytes() == op('card-ea-v3.png').crop(K.box(2)).tobytes())
chk('sit のマスは card-i の sit と画素まで同じ', p.crop(K.box(4)).tobytes() == op('card-i-v3.png').crop(K.box(5)).tobytes())
q = p.copy()
for n in (1, 2, 3, 4): q.paste((0, 0, 0), K.box(n))
chk('4マスの外(見出し・sheep・ship・例文)は、替える前のカードと画素まで同じ', hashlib.sha256(q.tobytes()).hexdigest()[:16] == '74ade27195b46ae4', hashlib.sha256(q.tobytes()).hexdigest()[:16])
chk('カードの絵の版は、目で見て確かめたもの', hashlib.sha256(p.tobytes()).hexdigest()[:16] == '75567d0e3188fdce', hashlib.sha256(p.tobytes()).hexdigest()[:16])

# 下品な言葉。文字はそのまま書かず、1つずらした字で持つ
RUDE = [''.join(chr(ord(x) - 1) for x in w) for w in ('cjudi', 'tiju', 'gvdl', 'dvou', 'cbtubse', 'btt', 'bttipmf', 'ejdl', 'qjtt', 'tmvu', 'xipsf')]
R = re.compile(r'(?<![a-z0-9+/=])(?:%s)(?:es|s|ing|ed|y)?(?![a-z0-9+/=])' % '|'.join(RUDE), re.I)
hit = [(x['id'], w) for x in phocard_data.payload() for w in x['words'] + [x['sentence']] if R.search(w)]
chk('43枚のカードの語と例文に、下品な言葉が無い', not hit, hit)
pages = sorted(set(sum([glob.glob(os.path.join(ROOT, g), recursive=True) for g in ('index.html', 'tour/**/index.html', 'world/**/index.html', 'guam/**/index.html', 'dubai/**/index.html', 'ownvoice/**/index.html', 'privacy/**/index.html')], [])))
hit = []
for f in pages:
    t = re.sub(r'data:[a-z]+/[\w.+-]+;base64,[A-Za-z0-9+/=]+', '', open(f, encoding='utf-8').read())
    hit += [(os.path.relpath(f, ROOT), m.group(0), t[max(0, m.start() - 20):m.end() + 20]) for m in R.finditer(t)][:3]
chk('できあがったページに、下品な言葉が無い(%dページ)' % len(pages), len(pages) >= 18 and not hit, hit[:6])
print('\n%s' % ('ALL OK' if not bad else 'NG %d: %s' % (len(bad), bad))); sys.exit(1 if bad else 0)
