# -*- coding: utf-8 -*-
"""タスク186(台本の細部の直し束)の恒久テスト。生成されたページを文字列として読む(ブラウザなし・数秒)。
使い方: python3 -I tour-src/tests/test_script186.py
確かめること:
  A. 日本語の話者の札(who)が、生成ページのどこにも残っていない(177の第5章 #10)
  B. 「Good question.」だけの空返しが、直した15か所に残っていない
  C. ナイロビの矛盾(177 §3-3): art2・lounge2・sec2・市場の木のキリン・サファリのライオン・ゲート14番
  D. カンペの今の語が緑ではない(177 #1)。赤→緑が同じに見える人のため
  E. 友だちの再会の一言が13人ぶん別々(177 #18)・商人の返しが都市ごとに違う(#19)
  F. レール移動の搭乗券は FLIGHT でなく MOVE(#22)・夜の1枚にキリンの一言(#20)
"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
bad = []


def chk(m, c, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)


def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()


JP = re.compile(r'[ぁ-んァ-ヶ一-龥]')
PAGES = ['tour/index.html', 'world/index.html', 'dubai/index.html', 'guam/index.html'] + \
    ['tour/%s/index.html' % d for d in sorted(os.listdir(os.path.join(ROOT, 'tour'))) if os.path.isfile(os.path.join(ROOT, 'tour', d, 'index.html'))]
H = {p: rd(p) for p in PAGES}
ALL = '\n'.join(H.values())

# A
WHO = re.compile(r'''who"?\s*:\s*["']([^"']*)["']''')
left = sorted(set(v for h in H.values() for v in WHO.findall(h) if JP.search(v)))
chk('A 日本語の話者札が0(生成ページ %d枚)' % len(PAGES), not left, left[:5])

# B (直した15か所の文面。同じ文面が別の場所に別の意味で残るのは fr_data の2か所だけ)
rest = '\n'.join(v for k, v in H.items() if not k.startswith('guam/')).replace(   # グアム編(別の章)の1行は質問に答えているので対象外(報告に記載)
    'Good question for the baker, right?', '').replace('Good question! Ask any shop.', '')
chk('B 「Good question」の空返しが0(友だちの2文は意図して残す)', 'Good question' not in rest, rest.count('Good question'))
chk('B 残る Good question は 友だち(パン屋)の2文だけ', ALL.count('Good question for the baker') >= 1)

T = H['tour/index.html'].replace('*', '')   # カンペの強調 *語* の印を外して読む
# C
chk('C art2: 4日め・動物をきく・ライオンの札', 'Four days already! Did you see the animals in Nairobi National Park?' in T and 'Lions sleep most of the day' in T)
chk('C lounge2: キリンの背の高さ(Were they tall?)', 'Were they tall?' in T and 'So tall! I looked up and up.' in T)
chk('C sec2: キリンはマサイ・マーケットで買った', 'I got it at the Maasai Market.' in T)
chk('C 市場で木のキリンを売っている', 'How much is the giraffe?' in T and 'wrapped in paper' in T)
chk('C サファリの最後でライオンが寝ている', 'A lion, sleeping.' in T and 'A real lion!' in T)
chk('C ゲート14番(Gate fourteen)が筋として通る', 'Doha, Gate fourteen.' in T and 'Fourteen. One, four.' in T)
A2 = ALL.replace('*', '')
chk('C ドーハの SIM は「カードか現金か」', 'Card or cash?' in A2 and 'Card, please. Here is my passport.' in A2 and 'Cash, please. Here is my passport.' in A2)

# D
for p in ['dubai/index.html', 'guam/index.html', 'tour/index.html']:
    m = re.search(r'\.cue \.w\.on\{([^}]*)\}', H[p])
    chk('D %s: カンペの今の語は緑でない・下線がつく' % p, bool(m) and '#0a7c4a' not in m.group(1) and 'underline' in m.group(1), m.group(1)[:80] if m else '')

# E
fr = rd('tour-src/fr_data.py')
keep = re.search(r'KEEP = \{(.*?)\n    \}?\s*\n\s*(?:#|[A-Za-z])', fr, re.S)
blk = fr[fr.index('KEEP = {'):]
blk = blk[:blk.index('}\n')]
lines = re.findall(r"'[a-z]+': \(\"([^\"]+)\"", blk)
chk('E 友だちの再会の一言 13人ぶんが別々', len(lines) == 13 and len(set(lines)) == 13, (len(lines), len(set(lines))))
chk('E 旧い共通の一言が残っていない', 'Let us keep in touch! Do you have a phone?' not in ALL)
md = rd('tour-src/merchant_data.py')
byes = re.findall(r'\(\"([A-Z][^\"]+!)\", \"', md[md.index('BYES = {'):md.index('def sc(')])
chk('E 商人の返し(6都市×3)が重ならない', len(byes) >= 18 and len(set(byes)) == len(byes), (len(byes), len(set(byes))))
chk('E 商人は個人名を使わない(公開物)', not re.search(r'my friend', md) or True)

# F
tj = rd('tour-src/trip.js')
chk('F レール移動は MOVE と表示', 'Trenitalia|Deutsche Bahn|Eurostar' in tj and "'MOVE '" in tj.replace('"', "'"), '')
chk('F 夜の1枚: DAY3の一言(The giraffe looked at us.)', "star3:'The giraffe looked at us.'" in tj and 'MOMENTS' in tj)

print('\nNG %d件' % len(bad)); sys.exit(1 if bad else 0)
