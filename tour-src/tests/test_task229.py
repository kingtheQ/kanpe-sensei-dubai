# -*- coding: utf-8 -*-
"""タスク229(恒常テスト・ブラウザ不要): 夢の場面。
  キングの依頼 2026-12-14:
   「夢の場面の賢者の絵柄が、元の賢者のキャラと合っていません。…現在の賢者のデザインと粒の大きさにそろえて描き直してください。
     キングとルルも現在のデザインにそろえたビット感にして、機内で寝たあと…機内のライトが暗くなって、まぶたが閉じて、
     画面がぼやけて夢に入るつなぎを入れてください。夢の中は賢者の広間と水晶で、言葉が実際に浮かんで流れる見た目にしてください。」
   「羽田は日本語なので、間違えた単語の練習にはなりません。賢者が英語で短い豆知識を言う場面にしてください。…
     最初の夢は豆知識と約束だけにし、後の夢で実際に発音できなかった言葉を浮かべてください。恒常テストも足してください。」
  A 絵: 夢の背景は 1536×960・2×2 のドット・128色以内。描く道具(draw_dream.py)から同じ絵が出る。炎と地球儀は別の絵
  P 全14ページ: 夢の場面(dream_1)は夢の広間の絵。人物は賢者の広間と同じ素材・同じ位置。夢の賢者の声は賢者(222)のまま
  F 最初の夢: 持ち越しの語があっても、豆知識と約束だけ(練習の語なし・浮かぶ語なし)。語は次の夢へ残る
  S 後の夢: 言えなかった言葉を練習し、その語が水晶から浮かんで流れる。練習中の語は水晶の上に大きく止まる
  T つなぎ: 明かりが暗く → まぶた → ぼやけて夢。合計 2.9 秒。夢の場面は真っ暗になってから始まる。タップで飛ばせる
  N 範囲外: 語がなく最初の夢も見たあとは、今までどおり夢は出ない
  W 文言: 豆知識の数字は出典つき。画面に「復習」「テスト」「測定」を出さない
  見え方(色・ぼやけ・流れる速さ)は実機で確認する(ここでは確かめられない)。
  実行: python3 -I -B tour-src/tests/test_task229.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art', 'dream229'))
from PIL import Image
import draw_dream as DD
def px(img): return list(img.get_flattened_data()) if hasattr(img, 'get_flattened_data') else list(img.getdata())
import conv_data as CD
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()
ART = os.path.join(ROOT, 'tour', 'assets', 'art')

# ---- A 絵 ----
im = Image.open(os.path.join(ART, 'sage-dream-bg-v1.png')).convert('RGB')
ok(im.size == (1536, 960), 'A 夢の背景は 1536×960', im.size)
half = im.resize((768, 480), Image.NEAREST)
ok(half.resize((1536, 960), Image.NEAREST).tobytes() == im.tobytes(), 'A 2×2 のドット(賢者の広間と同じ粒)')
ok(len(set(px(im))) <= 128, 'A 128色以内', len(set(px(im))))
ok(DD.bg().convert('RGB').tobytes() == half.tobytes(), 'A 描く道具 draw_dream.py から同じ背景が出る')
sh = Image.open(os.path.join(ART, 'sage-hall-bg-v2.png')).convert('RGB').resize((768, 480), Image.NEAREST)
diff = sum(1 for a, b in zip(px(sh), px(half)) if a != b)
ok(diff > 768 * 480 * .5, 'A 夢の色になっている(広間と同じ絵のままではない)', diff)
for name, fn, size in (('sage-dream-globe-v1.png', DD.globe_strip, (72 * 16, None)), ('sage-dream-flame-v1.png', DD.flame_strip, (14 * 4, 32))):
    f = Image.open(os.path.join(ART, name)).convert('RGBA')
    ok(f.width == size[0] and (size[1] is None or f.height == size[1]), 'A %s のコマの大きさが広間と同じ' % name, f.size)
    ok(fn().convert('RGBA').tobytes() == f.tobytes(), 'A %s は描く道具から同じ絵が出る' % name)
ART_LIST = read('docs/pm/deliverables/art-fix-list-v1.md') if os.path.exists(os.path.join(ROOT, 'docs/pm/deliverables/art-fix-list-v1.md')) else ''
ok('sage-dream-bg-v1' in ART_LIST, 'A 描いた絵は art-fix-list に記録した')

# ---- P/F/S/T/N 生成ページを node で動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'dream229_harness.js'), ROOT], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
D = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else {}
ok('fatal' not in D, 'H1 道具がとちゅうで止まらない', D.get('fatal'))
if r.returncode or 'fatal' in D:
    print('NG %d / %d' % (len(fails), count[0])); sys.exit(1)
P = D['pages']
ok(len(P) == 14, 'P 全14ページを見た', len(P))
for p, v in P.items():
    ok(not v['errs'], 'P %s 起動でエラーなし' % p, v['errs'])
    ok(v['dream'] == 'dream', 'P %s 夢の場面は夢の広間の絵' % p, v['dream'])
    ok(v['other'] != 'dream', 'P %s ほかの場面は夢の絵にならない' % p, v['other'])
    hd, hs = json.loads(v['hall'] or '{}'), json.loads(v['sageHall'] or '{}')
    ok(hd and all(hd.get(k) == hs.get(k) for k in ('sage', 'lulu', 'king', 'crystal')) and hd['sage']['n'] == 'hall-sage', 'P %s 賢者・ルル・キングは賢者の広間と同じ素材・同じ位置' % p, v['hall'])
    ok(v['bg'] == 'sage-dream-bg-v1.png' and v['flames'] == v['sageFlames'] == 12 and set(v['flameImg'].split(',')) == {'sage-dream-flame-v1.png'}, 'P %s 夢の背景と夢の炎(12本・広間と同じ場所)' % p)
    ok(v['alias'] == 'sage', 'P %s 夢の賢者の声は賢者の声(222)のまま' % p, v['alias'])
    ok(v['total'] == 2900, 'P %s つなぎは 2.9 秒' % p, v['total'])

F = D['first']; FD = F['d'] or {}
ok(not F['errs'], 'F 最初の夢でエラーなし', F['errs'])
ok(FD.get('first229') == 1 and FD.get('vid', 'dream_1') and FD.get('dream') == 1, 'F 持ち越しの語があっても、最初の夢になる')
ns = [l['n'] for l in FD.get('lines', []) if 'n' in l]
ok(len(ns) == 2 and 'three thousand' in ns[0] and 'travel easier' in ns[1] and 'promise' in ns[1] and 'practice them here' in ns[1], 'F 賢者の英語は豆知識と約束の2つだけ', ns)
ok(all('jp' in l and l['jp'] for l in FD.get('lines', [])), 'F どの行にも日本語の字幕')
ok(not any('dw' in l for l in FD.get('lines', [])) and FD.get('words') == [], 'F 最初の夢は練習の語なし・浮かぶ語なし')
ok(len(FD.get('lines', [])) == 4 and all(('n' in a) and ('y' in b) for a, b in zip(FD['lines'][::2], FD['lines'][1::2])), 'F 賢者の行のあとに、キングの返事が必ずある(会話が飛ばない)')
ok(F['dr'] == 1, 'F 最初の夢を見た印(save.dr229)')
ok('latte' in F['missed'] and 'boarding pass' in F['missed'], 'F 言えなかった語は消えず、次の夢へ残る')
ok(sum(len(re.findall(r'\b\w+\b', n)) for n in ns) <= 50, 'F 賢者の英語は短い(2行で50語以内)')

S = D['second']; SD = S['d'] or {}
ok(SD.get('first229') == 0, 'S 2回目は練習の夢')
dws = [l.get('dw') for l in SD.get('lines', []) if 'dw' in l]
ok(dws == ['latte', 'boarding pass'], 'S 言えなかった言葉を練習する', dws)
ok(SD.get('lines') and SD['lines'][0]['n'].startswith('Welcome back.') and SD['lines'][0]['jp'].startswith('おかえり。'), 'S 賢者が「言えなかった言葉」を練習すると告げてから始まる')
ok(not any('three thousand' in (l.get('n') or '') for l in SD.get('lines', [])), 'S 豆知識はくり返さない')
ok([w[0] for w in SD.get('words', [])] == ['latte', 'boarding pass'], 'S その語が夢の中に浮かぶ(words)')
ok(S['list1'] == {'all': ['latte', 'boarding pass'], 'hot': 'latte'}, 'S 練習中の語は水晶の上に大きく(hot)', S['list1'])
ok(S['list2']['hot'] == '' and len(S['list2']['all']) == 2, 'S キングの番では、どの語も流れるだけ')
ok(S['list3'] == {'all': [], 'hot': ''}, 'S 夢でない場面では語を浮かべない')
pos = S['pos']
for i in range(3):
    q = [x for x in pos if x['i'] == i]
    ok(all(x['x'] % 4 == 0 and x['y'] % 4 == 0 for x in q), 'S 語%d は4ドット刻みで動く(絵と同じ粒)' % i)
    ok(all(0 <= x['a'] <= 1 for x in q), 'S 語%d の濃さは 0〜1' % i)
    seg = sorted(q, key=lambda x: x['p'])
    ok(seg[0]['x'] > seg[-1]['x'] and seg[0]['y'] > seg[-1]['y'], 'S 語%d は水晶から左上へ流れる' % i)
    ok(all(x['a'] < 1 for x in q if x['p'] < .1 or x['p'] > .85) and max(x['a'] for x in q) == 1, 'S 語%d はふわっと出て、ふわっと消える' % i)
    ok(all(0 <= x['x'] <= 1536 and 0 <= x['y'] <= 960 for x in q), 'S 語%d は画面の中' % i)
p0 = {x['te']: x['p'] for x in pos if x['i'] == 0}; p1 = {x['te']: x['p'] for x in pos if x['i'] == 1}
ok(all(abs(p0[t] - p1[t]) > .1 for t in p0), 'S 語どうしは時間をずらして流れる(重ならない)')
ok(S['dwp'] == 9 and S['dwz'] == 4, 'S 1語が流れきるのは9秒・文字は4倍のドット')

T = F
ok(T['overlay'] == 1 and T['kids'] and T['kids'][0] == ['dm', 'ld lt', 'ld lb'], 'T つなぎ: 暗くなる膜と、上下のまぶた')
ok(T['svAt0'] == 0 and T['svBefore'] == 0, 'T 暗くなる・まぶたが閉じるあいだは、まだ夢を始めない(機内のまま)')
ok(len(T['sv']) == 1 and T['sv'][0]['vid'] == 'dream_1' and T['sv'][0]['at'] == 1800, 'T まぶたが閉じきったとき(0.9+0.9秒)に夢が始まる', T['sv'])
ok(S['sv'] and S['sv'][0]['at'] == 1800, 'T 2回目の夢も同じつなぎ')
ok(D['tap']['had'] and D['tap']['sv'] == [300], 'T タップすると、すぐ夢へ', D['tap'])
N = D['none']
ok(N['sv'] == 0 and N['done'] == 1 and N['overlay'] == 0, 'N 語がなく最初の夢も見たあとは、夢もつなぎも出ない(今までどおり)', N)
L = D['seal']
ok(L[0]['n'] == 'SEAL' and 'three thousand' in L[2]['n'], 'L 声を預かる(116)と重なったら、預かる行が先、そのあと豆知識と約束', [x.get('n') for x in L])

# ---- 中身(ソース) ----
CONV = read('tour-src/conv.js'); ARTJS = read('tour-src/art.js')
m = re.search(r'var DIN229=\{dim:(\d+),lid:(\d+),blur:(\d+)\}', CONV)
ok(m and sum(map(int, m.groups())) == 2900, 'T つなぎの長さは1か所(DIN229)で決まる')
ok("dreamIn229(function(){startVid(pl,'dream_1','ev')})" in CONV, 'T 夢の始まりは、いつもつなぎを通る')
ok('if(H.words&&H.crystal)artDreamWords(H.crystal)' in ARTJS, 'S 浮かぶ言葉は水晶のある夢の広間で描く')
ok('imageSmoothingEnabled=false' in ARTJS[ARTJS.find('function artDreamWords'):ARTJS.find('function artDreamWords') + 900], 'S 文字はぼかさずドットのまま拡大')
ok("hall:{sage:{n:'hall-sage'" in ARTJS[ARTJS.find(' dream:{bg:'):ARTJS.find(' dream:{bg:') + 1200], 'S 夢の賢者は広間の賢者と同じ絵(以前のむらさきの旅人ではない)')

# ---- W 文言 ----
src = CD.__file__ and read('tour-src/conv_data.py')
ok('Nation' in src and 'Canadian Modern Language Review' in src, 'W 豆知識の数字に出典がある')
txt = json.dumps([CD.DREAM229_FIRST, CD.DREAM229_OPEN], ensure_ascii=False)
ok('%' not in txt and '95' not in txt, 'W 確かめた数字(約3000)だけを言う。割合は出さない')
for w in ('復習', 'テスト', '測定'):
    ok(w not in txt, 'W 夢の文言に「%s」がない' % w)

print('%s %d / %d' % ('OK' if not fails else 'NG', count[0] - len(fails), count[0]))
sys.exit(1 if fails else 0)
