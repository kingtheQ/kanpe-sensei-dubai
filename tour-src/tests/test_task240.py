# -*- coding: utf-8 -*-
"""タスク240(恒常テスト・ブラウザ不要): 会話の見せ方を全場面でそろえる。
  キングの指摘(2026-12-15)のうち 1・4・5・6・7:
   1 自動で進む会話には「つぎへ」ボタンを置かない(▼を出し、メッセージ欄のタップで先へ)。押すまで待つ会話だけボタンを置く。
   4 文字だけの会話でも、話している人を明るく・少し動かし、相手を暗くする。メッセージ欄の枠と名前札を話す人の色に(ルル黄・キング青・相手橙)。
   5 サファリの台詞を絵に合わせる(高い木はない。キリンが一番背が高い)。
   6 場面の切り替え(暗転・間)のあいだも新しい絵のまま(古いドット絵を一瞬出さない)。
   7 選択肢は文字だけ。1つずつ読み上げない。選んだあとに選んだ文だけ声にする。
  生成ページを node で動かして確かめる(tests/talk240_harness.js):
   R7 14ページ: 選択肢が出ているあいだ選択肢の文は声にならない / 選んだ文は声になる / 選ばなかった文は声にならない
   R1 ナイロビのホテルの文字だけの会話(プール・バー・閉まっているバー・部屋): つぎへが出ない・▼が出る・押さずに最後まで進む・タップで次へ
   R4 15ページ(エンディングも): 名前札ごとに枠の印(t240-lulu / king / npc)と「話している」合図。数値(暗さ・色)は TK240 の1か所
   R6 14ページの絵のある全場面: 暗転(fade)・間(wait)のあいだも ARTframe が絵を描く。絵の場面の切り替えの動きは fade・wp228 だけ
  ソースの確認:
   S1 読み上げの輪(rd)が生成ページに残っていない / S2 自動で進む行の「つぎへ」は歌の前の1行(songNotice)と曲が鳴らないときの songnext だけ
   S3 カラオケの掛け合いに Next ボタンがない / S4 サファリの台詞 / S5 世界マップの選択肢も読み上げない
  実機(声・光り方・動き)はブラウザがないので見ていない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task240.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
def rd(p): return open(p, encoding='utf-8').read()
PAGES = ['nbo', 'doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']
def page(pg): return os.path.join(ROOT, 'tour', '' if pg == 'nbo' else pg, 'index.html')

# ---------- 動かして確かめる ----------
r = subprocess.run(['node', os.path.join(HERE, 'talk240_harness.js'), ROOT, '6'], capture_output=True, text=True, timeout=1500)
ok(r.returncode == 0, 'R0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])
for pg in PAGES:
    ok(not D['boot'][pg], 'R0 %s 起動でエラーがない' % pg, D['boot'][pg])

# R7 選択肢
for pg in PAGES:
    O = D['opts'][pg]
    ok(O['n'] >= 3, 'R7 %s 選択肢のある場面を3つ以上ためした(%d)' % (pg, O['n']), O['nopick'])
    ok(not O['during'], 'R7 %s 選択肢が出ているあいだ、選択肢の文は声にならない' % pg, O['during'])
    ok(not O['after'], 'R7 %s 選んだ文は声になる' % pg, O['after'])
    ok(not O['other'], 'R7 %s 選ばなかった文は声にならない' % pg, O['other'])

# R1 自動で進む会話
for nm, A in D['auto'].items():
    ok(A['next'] == [], 'R1 %s 自動で進む会話に「つぎへ」「Next」ボタンがない' % nm, A['next'])
    ok(A['tap'] > 0, 'R1 %s 自動で進む行に ▼ が出る' % nm, A)
    ok(A['end'] not in (None, 'listen'), 'R1 %s 押さずに最後の台詞まで進む(終わりの状態: %s)' % (nm, A['end']), A)
    ok(A['tapSkip'] is True, 'R1 %s メッセージ欄のタップで次の台詞へ進む' % nm, A)
    ok(A['lines'] >= 3, 'R1 %s 台詞が順に出た(%d行)' % (nm, A['lines']), A)
    ok(not A['errs'], 'R1 %s エラーがない' % nm, A['errs'])

# R4 話している人
for pg in PAGES + ['ending']:
    T = D['talk'][pg]
    tk = T.get('tk') or {}
    ok(tk.get('dim') == 0.45 and tk.get('col', {}).get('lulu') == '#ffe600' and len(set((tk.get('col') or {}).values())) == 3,
       'R4 %s 暗さ0.45・色はルル黄(#ffe600)と3色ちがう(TK240)' % pg, tk)
    for key, kind, lulu, npc in [('lulu:Lulu', 'lulu', True, False), ('lulu:ルル', 'lulu', True, False), ('king:King', 'king', False, False),
                                 ('king:キング', 'king', False, False), ('npc:Taxi driver', 'npc', False, True), ('none', None, False, False)]:
        x = T.get(key) or {}
        cls = 't240-' + kind if kind else ''
        ok(not x.get('err') and x.get('w') == kind and x.get('cls') == cls and x.get('lulu') is lulu and x.get('npc') is npc
           and x.get('after') == [False, False],
           'R4 %s 名前札「%s」: 印 %s・話している合図(ルル %s / 相手 %s)・読む時間のあと合図が消える' % (pg, key.split(':')[-1], cls or 'なし', lulu, npc), x)

# R6 切り替え
for pg in PAGES:
    F = D['fade'][pg]
    ok(F['art'] >= 8 and not F['pixel'], 'R6 %s 絵のある場面で暗転・間のあいだも絵を描く(%d回)' % (pg, F['art']), F['pixel'][:6])
    ok(set(F['kinds']) <= {'fade', 'wp228'}, 'R6 %s 絵の場面の切り替えの動きは fade・wp228 だけ(ほかが増えたら絵での見せ方を決める)' % pg, F['kinds'])

# ---------- ソースと生成ページ ----------
for pg in PAGES + ['ending']:
    s = rd(page(pg)) if pg != 'ending' else rd(os.path.join(ROOT, 'tour', 'ending', 'index.html'))
    ok('function rd(i)' not in s and 'say(cueText(T.opts[' not in s, 'S1 %s 選択肢を順に読み上げる輪が残っていない' % pg)
    ok('function talk240(' in s, 'S1 %s 話している人の仕組み(talk240)が入っている' % pg)
    if pg != 'ending':
        ok('function pick240(' in s and 'pick240(T)' in s, 'S1 %s 選んだあとは選んだ文の見本(pick240)' % pg)
        ok('var REC240=' in s, 'S1 %s 絵の場面の話す人の場所(art240)が入っている' % pg)

song = rd(os.path.join(SRC, 'song.js'))
nb = [ln for ln in song.splitlines() if re.search(r"el\('button'[^)]*'つぎへ", ln)]
ok(all(('songNotice' in ln) or ('songnext' in ln) for ln in nb) and len(nb) == 2,
   'S2 song.js の「つぎへ」ボタンは歌の前の1行(songNotice)と、曲が鳴らないときの songnext の2つだけ', nb)
ok(song.count('autoTap240(') >= 4, 'S2 song.js の自動で進む行は ▼ とタップ(autoTap240)', song.count('autoTap240('))
box = rd(os.path.join(SRC, 'box.js'))
ok('boxAdNext' not in box and 'Next ▶' not in box, 'S3 カラオケの掛け合い(自動で進む)に Next ボタンがない')
stay = rd(os.path.join(SRC, 'stay_data.py'))
ok('tall tree' not in stay and 'under that tree' not in stay and 'look at the road' not in stay.lower(),
   'S4 サファリの台詞に、絵にない「高い木」「木の下のライオン」「道のシマウマ」がない')
ok('taller than the trees' in stay, 'S4 サファリ: キリンは木より背が高い(絵のとおり)')
nbo = rd(page('nbo'))
ok('taller than the trees' in nbo and 'tall tree' not in nbo, 'S4 生成ページにも新しいサファリの台詞が入っている')
world = rd(os.path.join(ROOT, 'world', 'index.html'))
ok('ASK210.q+\' \'+ASK210.stay' not in world, 'S5 世界マップの「泊まる/行く」の選択肢を読み上げない')
carl = rd(os.path.join(SRC, 'carl.js'))
ok('function carlSaid(' in carl and 'say(CARL.choice.read,1,1,function(){if(CE&&!CE.picked)' not in carl,
   'S5 カールの手紙の選択肢は読み上げず、選んだ文だけキングが言う')

print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
