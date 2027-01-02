# -*- coding: utf-8 -*-
"""タスク228(恒常テスト・ブラウザ不要): 羽田の出発ゲートで、木の飛行機を拾う場面が見える。
  キングの依頼 2026-12-14:「羽田の出発に面白いイベントがありません。既存の秘密イベント(出発ゲートで木の飛行機を拾い、
  帰国時に持ち主に返す)の拾う場面を、プレイヤーが覚えられる分かりやすい場面にしてください。
  機内の場面の分かりやすさはそのままにしてください。恒常テストも足してください。」
  これまで: 拾うのは画面に何も出ず、カバンの記録に「ひろった もの」と出るだけだった(タスク043/059)。
  いま: 出発ゲートの最後の会話のあと 8.6 秒の場面(会話の番は増やさない)。
    隣のベンチの親子(お父さんと男の子)が別の便に呼ばれて走っていく → 男の子の手から木の飛行機が落ちる → きらっ →
    まん中の額に「青いしっぽの、木の飛行機」が大きく出る → ぽんと消えてルルのポケットへ。文字だけ4行(声なし)。
    最後の一言「また会えたら、返そうね。」で、あとで返せることだけを匂わせる(28日目の羽田・持ち主の言葉は出さない)。
  生成ページを node で動かして確かめる(tests/wplane228_harness.js):
    G  ゲートの場面(oneworld / スターアライアンス): 本物の advance() で、最後の会話のあと場面→Clear!→保存の keep.hnd1
    C  文字4行・順番・声なし・帰国のことを言いすぎない
    F  絵: 男の子が持つ→落ちる→額に大きく→消える。木と青のしっぽの色・画面の中
    S  効果音: きらっ(ding)・額(sparkle)・ぽん(poof)が1回ずつ
    P  機内の場面(hnd_plane_*)はそのまま(場面なし・keep なし・5往復)、ほかの場面は wp228 を使わない
    R  返す場面へのつながり: 28日目の羽田は keep.hnd1 があるときだけ・持ち主の英語の言葉(青いしっぽの木の飛行機・息子・このゲート)
    B  カバンの記録の文字・全ページ
  実機(スマホの見え方・音)は確認できない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task228.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []
count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()

root = sys.argv[1] if len(sys.argv) > 1 else ROOT
r = subprocess.run(['node', os.path.join(HERE, 'wplane228_harness.js'), root], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])

CAPS = ['となりのベンチの親子が、べつの便に呼ばれて走っていく。',
        'ルル：あっ！ 男の子が、何か落としたよ！',
        'ルル：青いしっぽの、木の飛行機…。',
        'ルル：もう行っちゃった…。だいじに持っておこう。また会えたら、返そうね。']

# ---- G: ゲートの場面 ----
for k in ('ow', 'star'):
    g = D[k]
    ok(not g.get('err') and not g['errs'], 'G0 %s エラーなし' % k, (g.get('err'), g['errs']))
    ok(g['turns'] == 4, 'G1 %s 会話の番は4(増やさない。2026-12-21 羽田の短縮 候補4で5→4)' % k, g['turns'])
    inter = json.loads(g['inter'])
    ok(len(inter) == 1 and inter[0]['anim'] == 'wp228' and inter[0]['after'] == g['turns'] - 1,
       'G2 %s 拾う場面は最後の会話のあと(after=4)' % k, inter)
    ok(inter and inter[0]['ms'] == 8600, 'G3 %s 長さ 8.6 秒' % k, inter and inter[0]['ms'])
    ok(g['tInter'] is not None and g['tInter'] <= 300, 'G4 %s 最後の会話のすぐあとに始まる' % k, g['tInter'])
    ok(g['tClear'] is not None and 8300 <= g['tClear'] <= 9200, 'G5 %s 場面のあとに Clear!(約8.6秒)' % k, g['tClear'])
    ok(g['tDone'] is not None and g['tDone'] <= 11000, 'G6 %s 場面が終わる' % k, g['tDone'])
    ok(json.loads(g['keep'] or 'null') == {'hnd1': 1}, 'G7 %s 終わると保存の keep.hnd1(返す場面の鍵)' % k, g['keep'])
    ok(g['anim'] and g['wrap'], 'G8 %s 絵の部品(ANIM.wp228・ARTframe の包み)がある' % k)
    # ---- C: 文字 ----
    shown = [m[0] for m in g['msgs'] if m[2] == 'inter']
    ok(shown == CAPS, 'C1 %s 文字4行が順番どおり(場面のあいだ)' % k, shown)
    ok(g['said'] == [], 'C2 %s 声なし(ルルの合いの手は文字だけ・タスク223)' % k, g['said'])
    caps = [c['t'] for c in inter[0]['cap']]
    ok(all('say' not in c for c in inter[0]['cap']), 'C3 %s 文字に声の指定がない' % k)
    ok([c['at'] for c in inter[0]['cap']] == sorted(c['at'] for c in inter[0]['cap']) and inter[0]['cap'][-1]['at'] <= 6000,
       'C4 %s 最後の行は 6 秒までに出る(読む時間)' % k, [c['at'] for c in inter[0]['cap']])
    txt = ''.join(caps)
    ok(not re.search(r'28|羽田に戻|帰国|持ち主|息子', txt), 'C5 %s 秘密: 帰ってからのことは言わない' % k, txt)
    ok('返そう' in txt and '木の飛行機' in txt and '青いしっぽ' in txt, 'C6 %s 「青いしっぽの木の飛行機」と「返そうね」の匂わせ' % k, txt)

# ---- F: 絵 ----
F = D['frames']; C = D['consts']['C']
def cols(p): return set(x[0] for x in F[p])
def rects(p, cs): return [x for x in F[p] if x[0] in cs]
WOOD = {C['lt'], C['md'], C['dk']}; BLUE = {C['bl'], C['bd']}
ok(D['consts']['MS'] == 8600, 'F0 絵の長さと場面の長さが同じ', D['consts'])
for p in ('0.5', '1.2', '2', '2.8', '4.2', '5.4'):
    ok(WOOD & cols(p) and BLUE & cols(p), 'F1 %ss 木の色と青いしっぽが見える' % p)
    pl = rects(p, WOOD | BLUE)
    ok(pl and min(x[1] for x in pl) >= 0 and max(x[1] + x[3] for x in pl) <= 1536 and min(x[2] for x in pl) >= 0 and max(x[2] + x[4] for x in pl) <= 960,
       'F2 %ss 飛行機は画面(1536×960)の中' % p)
def planebox(p):
    pl = rects(p, BLUE); return (min(x[1] for x in pl), min(x[2] for x in pl), max(x[1] + x[3] for x in pl), max(x[2] + x[4] for x in pl))
b05, b28 = planebox('0.5'), planebox('2.8')
ok(b05[1] < b28[1] and b28[3] >= 920, 'F3 男の子の手(0.5s)から床(2.8s)へ落ちる', (b05, b28))
ok(C['tire'] and '#c9a03a' not in cols('2.8') and '#c9a03a' in cols('4.2') and '#c9a03a' in cols('5.4'), 'F4 額(金の枠)は 3.3〜5.5 秒だけ')
big = planebox('4.2')
ok(big[2] - big[0] >= 150, 'F5 額の中の飛行機は大きい(しっぽの幅 %dpx)' % (big[2] - big[0]), big)
ok(not (WOOD & cols('5.7')) and not (WOOD & cols('6.5')), 'F6 5.6 秒でぽんと消える(ルルのポケットへ)')
ok(len(F['8.4']) == 0, 'F7 最後は何も描かない(Clear! の前)', len(F['8.4']))
ok(D['fgOk'] is True, 'F8 古い画面(絵が読めないとき)でも落ちない', D['fgOk'])

# ---- S: 効果音 ----
ok(D['fxTick'] == ['ding', 'sparkle', 'poof'], 'S1 効果音 きらっ→額→ぽん が1回ずつ', D['fxTick'])

# ---- P: 機内はそのまま・ほかの場面は使わない ----
ok(sorted(D['others'].keys()) == ['hnd_gate_ow', 'hnd_gate_star'], 'P1 wp228 を使うのはゲートの2場面だけ', D['others'])
for pl in D['plane']:
    ok(pl['inter'] == 0 and pl['keep'] is None and pl['turns'] == 5 and pl['flow2'] == 1 and pl['conv'] == 1,
       'P2 %s 機内の場面はそのまま(場面なし・keep なし・5往復)' % pl['k'], pl)
    ok(pl['intro'] == '機内。ライトがうすくなって、客室乗務員が小さな声で声をかけてくれた。', 'P3 %s 機内の最初の文はそのまま' % pl['k'], pl['intro'])

# ---- R: 返す場面へのつながり ----
H = read('tour/index.html')
ok("GCOND={hnd_ret:function(){var t=readTour();return !!(t.keep&&t.keep.hnd1)}}" in H, 'R1 28日目の羽田(返す場面)は keep.hnd1 があるときだけ')
m = re.search(r'"hnd_return": \{.*?"lines": (\[.*?\])\}', H)
ret = m.group(1) if m else ''
for w in ('wooden airplane with a blue tail', 'My son', 'at this gate', 'bag'):
    ok(w in ret, 'R2 返す場面の英語に「%s」(拾う場面と合う)' % w)
ok('wooden airplane' in H and "28:'We gave the little wooden airplane back.'" in H, 'R3 28日目の日記の一行もそのまま')
src = read('tour-src/wplane228_data.py')
ok("keep') == 'hnd1'" in src or "['keep'] == 'hnd1'" in src, 'R4 データ: 場面を足すのは keep=hnd1 の場面だけ')

# ---- B: カバンの記録・全ページ ----
ok("' わすれもの：あおい しっぽの きの ひこうき'" in read('tour-src/build.py'), 'B1 カバンの記録「ひろった/かえした わすれもの：あおい しっぽの きの ひこうき」')
pages = []
for dp, dn, fn in os.walk(os.path.join(root, 'tour')):
    if 'index.html' in fn and "sSec('ルルのポケット')" in open(os.path.join(dp, 'index.html'), encoding='utf-8').read():   # 段の名前: 2027-01-02 15:43 キング「「ルルのポケット」に統一で。」(もとは「ルルの カバンの きろくちょう」→ 同じ日の朝「ルルのカバン」)
        pages.append(os.path.join(dp, 'index.html'))   # ゲームのページだけ(maptest などの試しのページは除く)
ok(len(pages) == 15, 'B2 ゲームのページは15', len(pages))
ok(not [q for q in pages if re.search('きろくちょう|ルルの ?カバン|カバンが光', open(q, encoding='utf-8').read())], 'B2b 設定の段は「ルルのポケット」だけ。前の名前はどのページにも残っていない')
for pth in pages:
    t = open(pth, encoding='utf-8').read(); rel = os.path.relpath(pth, root)
    ok('わすれもの：あおい しっぽの きの ひこうき' in t and 'ちいさな わすれもの' not in t, 'B3 %s カバンの記録の文字' % rel)
    if rel == os.path.join('tour', 'index.html'):
        ok('ANIM.wp228=' in t, 'B4 %s 拾う場面の絵が入っている' % rel)
    else:
        ok('ANIM.wp228=' not in t, 'B4 %s 都市のページには入れない(羽田はトップだけ)' % rel)

print('%s %d/%d' % ('OK' if not fails else 'NG', count[0] - len(fails), count[0]))
sys.exit(1 if fails else 0)
