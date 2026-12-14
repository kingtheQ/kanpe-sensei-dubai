# -*- coding: utf-8 -*-
"""タスク221(恒常テスト・ブラウザ不要): 賢者の広間を王の間ふうに描き直し、チケット選びを「くらべて考える」2枚にした。
  キング決定 2026-12-14:「デモ画像は方向の参考で、そのまま使わず、他の背景と同じビット感で描き直す。地球儀の回転と炎の揺れは別素材で動かす。
  チケットの比較数字は公式情報で確認できたものだけ。チェックモードで確認できるようにし、恒常テストを足す」
    A 絵: 背景は 1536×960・2×2 のドット・128色以内・シャンデリアなし。炎と地球儀は背景に焼きこまず、別の絵(コマ送り)で動かす。描く道具(draw_sage_hall.py)から同じ絵が出る
    B 置き方: art.js の ART.sage が新しい絵を使い、炎12本の位置が描く道具と一致。水晶は 116 の DREC.glow() のまま(声を預かる仕組みはそのまま)
    C チケット選び: 問い・2枚(英語名・カタカナ・世界一周・最初の便・くらべる1項目)・共通の決まり。押すと save.win.tk が入って窓口の流れへ
    D 数字は公式で確認できたものだけ(2・15・3・6・16)。出典は公式の URL。画面に「復習」「テスト」「測定」は出ない
    E チェックモード: 賢者の広間の入口と一覧に「チケット選び(見るだけ)」。見るだけでは記録を変えず地図へ戻る
  生成ページを node で動かして確かめる(tests/pick221_harness.js)。画面の見え方(ブラウザ・実機)は確かめていない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task221.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.path.insert(0, os.path.join(ROOT, 'tour-src', 'art', 'sage221'))
from PIL import Image
import draw_sage_hall as DS
import pick221_data as PD
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
ART = os.path.join(ROOT, 'tour', 'assets', 'art')
BG, GL, FL = (os.path.join(ART, f) for f in ('sage-hall-bg-v2.png', 'sage-hall-globe-v2.png', 'sage-hall-flame-v2.png'))

# ---- A 絵 ----
for f in (BG, GL, FL): ok(os.path.exists(f), 'A 絵がある ' + os.path.basename(f))
bg = Image.open(BG).convert('RGB')
ok(bg.size == (1536, 960), 'A 背景は 1536×960(ほかの背景と同じ)', bg.size)
half = bg.resize((768, 480), Image.NEAREST)
ok(half.resize((1536, 960), Image.NEAREST).tobytes() == bg.tobytes(), 'A 背景は 2×2 のドット(ほかの背景と同じ粗さ)')
nc = len(half.getcolors(1 << 16) or range(1 << 16))
ok(nc <= 128, 'A 背景は 128色以内(%d色)' % nc, nc)
ok(DS.bg().convert("RGB").tobytes() == half.tobytes(), 'A 描く道具 draw_sage_hall.py から同じ背景が出る(デモ画像は使っていない)')
FLC = {DS.hx(c) for c in ('#ff8a1e', '#ffd24a', '#fff6c8')}
burnt = [(fx, fy) for fx, fy in DS.FLAMES if any(half.getpixel((x, y)) in FLC for x in range(fx - 3, fx + 4) for y in range(fy - 15, fy + 1) if 0 <= x < 768 and 0 <= y < 480)]
ok(not burnt, 'A 炎は背景に焼きこんでいない(12本の炎の場所に炎の色がない)', burnt)
gl = Image.open(GL); fl = Image.open(FL)
ok(gl.mode == 'RGBA' and gl.size == (72 * 16, 72), 'A 地球儀は別の絵: 72×72 の16コマ', (gl.mode, gl.size))
gf = [gl.crop((i * 72, 0, i * 72 + 72, 72)).tobytes() for i in range(16)]
ok(len(set(gf)) == 16, 'A 地球儀の16コマはどれもちがう(回って見える)')
ok(gl.getpixel((0, 0))[3] == 0, 'A 地球儀のまわりは透明')
ok(fl.mode == 'RGBA' and fl.size == (56, 32), 'A 炎は別の絵: 14×32 の4コマ', (fl.mode, fl.size))
ff = [fl.crop((i * 14, 0, i * 14 + 14, 32)).tobytes() for i in range(4)]
ok(len(set(ff)) == 4, 'A 炎の4コマはどれもちがう(揺れて見える)')
ok(fl.getpixel((0, 0))[3] == 0, 'A 炎のまわりは透明')
ok(not [n for n in os.listdir(ART) if 'chand' in n.lower()], 'A シャンデリアの絵はない(BRIEF: シャンデリアなし)')

# ---- ページを動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'pick221_harness.js'), os.path.join(ROOT, 'tour', 'index.html')], capture_output=True, text=True, timeout=300)
ok(r.returncode == 0, 'C0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('\nNG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1]); M, V = D['main'], D['view']
ok(not M['errs'] and not V['errs'], 'C0 動かしてもエラーなし', M['errs'][:3] + V['errs'][:3])

# ---- B 置き方 ----
A = M['art']
ok(A and A['bg'] == 'sage-hall-bg-v2.png', 'B ART.sage は新しい背景を使う', A and A['bg'])
want = DS.strips_js()
got = A['strips'] if A else []
ok(len(got) == 12 and [(s['img'], s['x'], s['y'], s['n'], s['fw'], s['fh'], s['step']) for s in got] == [(s['img'], s['x'], s['y'], s['n'], s['fw'], s['fh'], s['step']) for s in want],
   'B 炎12本は背景のろうそくの上に置かれ、揺れる速さはばらばら', got[:2])
ok(len({s['step'] for s in got}) >= 6, 'B 炎の揺れる速さがそろっていない(%d通り)' % len({s['step'] for s in got}))
g = A['globe'] if A else {}
ok(g.get('img') == 'sage-hall-globe-v2.png' and g.get('n') == 16 and g.get('fw') == 72 and g.get('period', 0) > 0, 'B 地球儀は16コマで回る', g)
ok(A and A['crystal'] and A['sage'] and A['lulu'] and A['king'] and not A['chand'], 'B 賢者・ルル・キング・水晶がいて、シャンデリアはない')
ok(A and A['lulu']['by'] > A['sage']['by'] + 200 and A['king']['by'] > A['sage']['by'] + 200, 'B キングとルルは下から賢者を見上げる位置', A and (A['sage'], A['lulu'], A['king']))
ARTJS = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
ok('DREC.glow()' in ARTJS[ARTJS.find('function artCrystal'):ARTJS.find('function artCrystal') + 400], 'B 水晶の光は 116 の DREC.glow() のまま(声を預かる仕組みに合う)')
ok("toggle('sage221',id==='sage')" in ARTJS or "on221=(id==='sage'||id==='dream')" in ARTJS, 'B 賢者の広間だけ背景を少し縮める印(sage221)。229で夢の広間も同じ枠')
CSS = open(os.path.join(ROOT, 'tour-src', 'window.css'), encoding='utf-8').read()
ok(re.search(r'body\.sage221 #sceneA\{width:8\d%', CSS) is not None, 'B 背景を少し縮めて、チケットが下に行きすぎない')

# ---- C チケット選び ----
def find(t, cls, out=None):
    out = [] if out is None else out
    if cls in t['cls'].split(): out.append(t)
    for c in t['ch']: find(c, cls, out)
    return out
def text(t): return t['text'] + ''.join(text(c) for c in t['ch'])
T = M['tree']
ok([x['text'] for x in find(T, 'tkq')] == [PD.QUESTION], 'C 問い「%s」が出る' % PD.QUESTION)
cards = find(T, 'tkc')
ok([c['tk'] for c in cards] == ['star', 'ow'] and 'tkc-star' in cards[0]['cls'] and 'tkc-ow' in cards[1]['cls'], 'C 2枚(スター・ワンワールド)。今までの押す場所(tkc-star / tkc-ow)のまま')
for c, k in zip(cards, ('star', 'ow')):
    C = PD.CARDS[k]; s = text(c)
    ok(all(x in s for x in (C['en'], C['kana'], '世界一周', C['key'], C['val'])), 'C %s のカード: 英語名・カタカナ・世界一周・%s %s' % (k, C['key'], C['val']), s)
    ok(len(find(c, 'tkl')) == 1 and '→' in find(c, 'tkl')[0]['text'], 'C %s のカード: 最初の便が出る' % k)
both = find(T, 'tkboth')
ok(len(both) == 1 and all(b in both[0]['text'] for b in PD.BOTH), 'C 2枚に共通の決まりが1行で出る', both and both[0]['text'])
ok(M['win'] and M['win'].get('tk') == 'ow' and 'winStart' in M['calls'] and 'storeSave' in M['calls'], 'C 押すと save.win.tk が入って窓口の流れへ(今までどおり)', (M['win'], M['calls']))

# ---- D 数字と出典 ----
P = M['pick']; PS = json.dumps(P, ensure_ascii=False)
nums = set(re.findall(r'\d+', PS))
ok(nums <= {'2', '15', '3', '6', '16'}, 'D 画面の数字は公式で確認できたものだけ(%s)' % '・'.join(sorted(nums, key=int)), nums)
for b in PD.BANNED: ok(b not in PS and b not in text(T), 'D 画面に「%s」は出ない' % b)
for k, C in PD.CARDS.items():
    ok(C['src'] and all(PD.SOURCES[s][1].startswith('https://') and re.match(r'https://[^/]*(staralliance\.com|oneworld\.com|austrian\.com)/', PD.SOURCES[s][1]) for s in C['src']), 'D %s の数字に公式の出典がある' % k)
ok(re.match(r'\d{4}-\d{2}-\d{2}$', PD.CHECKED) is not None, 'D 確認日がある(%s)' % PD.CHECKED)
REP = os.path.join(ROOT, 'docs', 'pm', 'deliverables', '221-report-v1.md')
ok(os.path.exists(REP) and all(PD.SOURCES[s][1] in open(REP, encoding='utf-8').read() for s in PD.SOURCES), 'D 報告書に出典の URL が全部ある')

# ---- E チェックモード ----
ok(V['dlg'] == {'bg': 'sage', 'hook': 'pick', 'view': True}, 'E チェックモードの場面 pick221(賢者の広間・見るだけ)がある', V['dlg'])
ok(V['win'] is None and 'storeSave' not in V['calls'] and 'showMap' in V['calls'], 'E 見るだけでは記録を変えず地図へ戻る', (V['win'], V['calls']))
PAGE = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
ok("['(221) Ticket choice','pick221']" in PAGE, 'E 賢者の広間のチェックの入口に「(221) Ticket choice」')
ok("'v': 'pick221'" in open(os.path.join(ROOT, 'tour-src', 'chk165_index.py'), encoding='utf-8').read(), 'E チェックの一覧に「チケット選び(見るだけ)」')
pages = []
for dp, dn, fn in os.walk(os.path.join(ROOT, 'tour')):
    if 'index.html' in fn and 'assets' not in dp:
        s = open(os.path.join(dp, 'index.html'), encoding='utf-8').read()
        if 'sage-hall' in s or 'function pickRun' in s:   # 賢者の広間の絵がある都市のページ(maptest・ending は広間なし)
            pages.append((os.path.relpath(dp, ROOT), 'sage-hall-bg-v2.png' in s and 'sage-hall-flame-v2.png' in s and 'sage-hall-globe-v2.png' in s and 'sage-hall-bg-clean' not in s
                          and ('function pickRun' not in s or 'var PICK221={' in s)))
ok(len(pages) >= 14 and all(p[1] for p in pages), 'E 広間のある全ページ(%d)が新しい広間の絵。チケット選びのあるページには比較の中身' % len(pages), [p[0] for p in pages if not p[1]])

print('\nNG %d' % len(fails) if fails else '\nALL OK')
sys.exit(1 if fails else 0)
