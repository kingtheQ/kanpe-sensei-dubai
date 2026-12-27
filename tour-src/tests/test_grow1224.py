# -*- coding: utf-8 -*-
"""2026-12-24(恒常テスト・ブラウザ不要): キングとルルの成長と選択肢を全都市へ広げた(キングの依頼書 task-5)。
  キングの依頼:「全都市で選択肢を点検する: 後半の都市ほど step/wow が増えているか、koko が困った場面だけに出ているか、
  選択肢が全部同じ温度になっていないか。選択肢の量を増やす(必須の往復は増やさない)。ルルの応援・お尻叩きを増やし、
  直近と同じ言葉が出ない形を守る。ルルのおっちょこちょいが旅の後半で少しずつ表れる。キングの心の声が多すぎて勉強感になっていないか点検する。」
  見ること:
    T  都市ごとの数(場面・選択のある場面・気持ちの選択・base/step/wow/koko・心の声・おっちょこちょい)。後半ほど step/wow が増える
    R  決まり: 段階に合うカード・ここぞは困った場面だけ・同じ温度だけの選択がない・心の声(1都市2つまで・後半0・勉強の言葉なし)・
       ルルは英語・ルルのいない場面にルルの一言なし・おっちょこちょいは中盤から(中盤1・後半2)・ニューヨークの「わざと？」
    H  ページを node で動かす(tests/grow1222_harness.js g1224): 前半・中盤・後半のカード・心の声・ここぞが光る・選んだ文だけ声・
       反応→ルルの一言・寄り道の番のあとのルルのおっちょこちょい
    N  増えた台詞の本数と文字数(音声ファイル化の見積もり用に表示するだけ)
  応援が直近10個・お尻叩きが直近5つと同じ言葉を出さないことは test_grow1222.py(H16・H19b)が見る。
  マイク(声が通ったか)は実機でしか分からないので、発音が通ったところから進める(未確認)。
  実行: python3 -I -B tour-src/tests/test_grow1224.py(先に python3 tour-src/build.py)"""
import copy, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
sys.dont_write_bytecode = True
fails = []
count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)

import data, cardlabel_data, wplane228_data, grow1222_data as GR, grow1224_data as G4
D0 = copy.deepcopy(data.D); wplane228_data.apply(D0); cardlabel_data.apply(D0)
D = copy.deepcopy(D0); GR.apply(D)
by0 = dict((x['id'], x) for x in D0); by = dict((x['id'], x) for x in D)
EARLY, MID, LATE = GR.STAGE_CITIES[1:5], GR.STAGE_CITIES[5:10], GR.STAGE_CITIES[10:15]

# ---- T 都市ごとの数 ----
rows = G4.table(D, GR)
rows0 = G4.table(D0, GR)
print('都市  場面 選択(前→後) 気持ち(前→後)  base step wow koko 心の声 おっちょこちょい')
for c, r in rows.items():
    print('%-4s %4d  %3d→%3d   %3d→%3d   %4d %4d %3d %4d %4d %4d' % (c, r['scenes'], rows0[c]['choice'], r['choice'], rows0[c]['feel'], r['feel'],
                                                             r['base'], r['step'], r['wow'], r['koko'], r['kj'], r['clumsy']))
for c in EARLY:
    r = rows[c]
    ok(r['feel'] >= 7 and r['step'] == 0 and r['wow'] == 0, 'T1 前半 %s: 気持ちの選択7場面以上・一歩出る/思ってもいなかったは0' % c, dict(r))
for c in MID:
    r = rows[c]
    ok(r['feel'] >= 9 and r['step'] >= 9 and r['wow'] == 0, 'T2 中盤 %s: 気持ちの選択9場面以上・一歩出る9枚以上・思ってもいなかったは0' % c, dict(r))
for c in LATE:
    r = rows[c]
    ok(r['feel'] >= 11 and r['step'] >= 4 and r['wow'] >= 4, 'T3 後半 %s: 気持ちの選択11場面以上・一歩出る4枚以上・思ってもいなかった4枚以上' % c, dict(r))
def avg(cs, f): return sum(f(rows[c]) for c in cs) / float(len(cs))
bold = [avg(S, lambda r: (r['step'] + r['wow']) / float(max(1, r['feel']))) for S in (EARLY, MID, LATE)]
ok(bold[0] < bold[1] < bold[2], 'T4 後半ほど一歩出る・思ってもいなかったカードが多い(1場面あたり 前半<中盤<後半)', bold)
wow = [avg(S, lambda r: r['wow']) for S in (EARLY, MID, LATE)]
ok(wow[0] == 0 == wow[1] and wow[2] >= 6, 'T5 思ってもいなかったカードは後半だけ', wow)
ok(rows['bkk']['wow'] >= rows['nyc']['wow'], 'T6 後半の中でも後の都市ほど思ってもいなかったカードが多い(ニューヨーク<=バンコク)', (rows['nyc']['wow'], rows['bkk']['wow']))
for c in GR.STAGE_CITIES[1:]:
    ok(rows[c]['choice'] > rows0[c]['choice'], 'T7 %s 選択のある場面が増えた' % c, (rows0[c]['choice'], rows[c]['choice']))

# ---- R 決まり ----
ok(all(len(by[k]['pairs']) == len(by0[k]['pairs']) for k in by0 if k != 'bkk_x_pty_elephant'), 'R1 必須の往復は増えない(バンコクの象の打ち明け以外)')
feel_turns = [(x, p) for x in D for p in x['pairs'] if isinstance(p, dict) and p.get('feel')]
for x, p in feel_turns:
    sid = x['id']; st = G4._stage(sid, x, GR); gs = [o.get('g') for o in p['opts']]
    ok('base' in gs, 'R2 %s いつものカードがある' % sid, gs)
    if 'koko' in gs: ok(G4._trouble(sid, x), 'R3 %s ここぞは困った場面だけ' % sid)
    if st == 0: ok(not ({'step', 'wow'} & set(gs)), 'R4 %s 前半に一歩出る・思ってもいなかったカードを置かない' % sid, gs)
    if st == 1: ok('wow' not in gs and ('step' in gs or 'koko' in gs or sid in GR.SCENES or sid.startswith('fr_')), 'R5 %s 中盤: 一歩出るカードがある(同じ温度だけにしない)・思ってもいなかったは置かない' % sid, gs)
    if st == 2: ok({'step', 'wow', 'koko'} & set(gs), 'R6 %s 後半: 一歩出る・思ってもいなかった・ここぞのどれかがある' % sid, gs)
    ok(len(set(o['fj'] for o in p['opts'])) == len(p['opts']), 'R7 %s カードの文字がみなちがう' % sid)
STUDY = ('覚え', '単語', '発音', '練習', '文法', '正しく', 'ヒント', '復習', 'テスト', '測定')
kjs = [(x['id'], p['kj']) for x, p in feel_turns if p.get('kj')]
for c in GR.STAGE_CITIES:
    n = sum(1 for sid, k in kjs if G4._city(sid, GR) == c)
    ok(n <= 2 and (c not in LATE or n == 0), 'R8 %s 心の声は1都市2つまで・後半は0' % c, n)
ok(all(len(k) <= 20 and not any(w in k for w in STUDY) for sid, k in kjs), 'R9 心の声は20字まで・勉強の言葉なし', kjs)
ok(len(kjs) <= 14, 'R10 心の声は全部で14まで(勉強感にしない)', len(kjs))
NOLULU = set(x['id'] for x in D if x.get('lvis') == 0 or x.get('nohelp') or x.get('shop'))
for x in D:
    for p in x['pairs']:
        if not isinstance(p, dict): continue
        rls = [p['rl']] if p.get('rl') else []
        rls += [o['rl'] for o in p.get('opts') or [] if o.get('rl')]
        for r in rls:
            if r[1] == 'Lulu':
                ok(not re.search(r'[\u3040-\u30ff\u3400-\u9fff]', r[0]), 'R11 %s ルルは英語だけ' % x['id'], r[0])
                ok(x['id'] not in NOLULU, 'R12 %s ルルのいない場面にルルの一言を置かない' % x['id'])
cl = [(x['id'], p['rl'][0]) for x in D for p in x['pairs'] if isinstance(p, dict) and p.get('rl') and not p.get('opts')]
for c in GR.STAGE_CITIES:
    n = sum(1 for sid, t in cl if G4._city(sid, GR) == c)
    want = 0 if c == 'hnd' else (1 if c in EARLY or c in MID else 2)   # 2026-12-26(監査の9位・キング): 前半の4都市にも1つずつ
    ok(n == want, 'R13 %s ルルのおっちょこちょいは 羽田0・前半1・中盤1・後半2' % c, n)
ok(all('_x_' in sid for sid, t in cl), 'R14 おっちょこちょいは寄り道の場面だけ(必須の進行を延ばさない)')
ok(not any(re.search(r'\b(human|dream)\b', t, re.I) for sid, t in cl if G4._city(sid, GR) in MID), 'R15 中盤のおっちょこちょいは、まだ人間へのあこがれを口にしない(さりげなく)')
ok(sum(1 for sid, t in cl if re.search(r'\bhumans?\b', t, re.I)) >= 3, 'R16 後半のおっちょこちょいに、人間へのあこがれが少しずつ見える')
pz = [o for o in (by['nyc_rv_gct_pizza']['pairs'][3].get('opts') or []) if 'わざと' in o['fj']]
ok(len(pz) == 1 and pz[0]['rep'][2] == 'Lulu' and pz[0]['g'] in ('step', 'wow'), 'R17 ニューヨーク: ルルのまちがいに「わざと？」と聞くカード・ルルが答える', pz)
banned = [w for M in G4._mods() for e in getattr(M, 'FEEL', []) + getattr(M, 'KOKO', []) for o in e.get('opts', []) + e.get('add', []) for w in ('復習', 'テスト', '測定') if w in o['fj']]
ok(not banned, 'R18 カードに「復習」「テスト」「測定」が無い', banned)

# ---- H ページを動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'grow1222_harness.js'), ROOT, 'g1224'], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
H = json.loads(r.stdout.strip().splitlines()[-1])
for k, v in H.items():
    ok(not v.get('err') and not v.get('errs'), 'H1 %s 動かして止まらない' % k, (v.get('err'), v.get('errs')))
def gs(v): return [b['g'] for b in v['btns']]
def lulu(v): return [s[0] for s in v.get('said') or [] if s[1] == 'lulu']
e, m, l, k, hn, c1, c2 = H['early'], H['mid'], H['late'], H['koko'], H['hnl'], H['clumsy'], H['clumsy2']
ok(e['stage'] == 0 and gs(e) == ['base', 'base', 'base'] and e['kj'], 'H2 前半(ナイロビ): いつものカード3枚と心の声', (gs(e), e['kj']))
ok(e['btns'][0]['k'] == 'keep' and 'King, not so far out! Sit, sit!' in lulu(e), 'H3 前半: 1枚目は台本の文・選んだあとルルが心配する', lulu(e))
ok(m['stage'] == 1 and gs(m) == ['base', 'step', 'step'], 'H4 中盤(ローマ): 一歩出るカードが出る', gs(m))
ok(m['said'][0][0] == 'My English is getting better. Really!' and m['said'][0][1] == 'native', 'H5 選んだ文だけ見本の声', m['said'][:1])
ok(l['stage'] == 2 and 'wow' in gs(l) and any('わざと' in b['lb'] for b in l['btns']), 'H6 後半(ニューヨーク): 思ってもいなかったカードと「わざと？」', gs(l))
ok(k['stage'] == 1 and [b['cls'] for b in k['btns'] if b['g'] == 'koko'] == ['dq koko1222'] and len(k['btns']) == 4, 'H7 困った場面(ローマの友だち・チューリッヒで)にここぞが光る', k['btns'])
ok(any(s.startswith('King, so smooth!') for s in lulu(k)), 'H8 ここぞのあとルルが驚く', k['said'])
ok(hn['stage'] == 2 and gs(hn) == ['base', 'wow', 'koko'], 'H9 ホノルルの荷物: いつも・思ってもいなかった・ここぞ', gs(hn))
ok(c1['said'][-1] == ['Oops! I said hello to the door. It did not answer!', 'lulu'] and c1['tiAfter'] == 2, 'H10 中盤の寄り道: 番のあとにルルのおっちょこちょい→次の番へ', c1['said'])
ok(c2['said'][-1][1] == 'lulu' and 'sandwich' in c2['said'][-1][0], 'H11 後半の寄り道: ルルのおっちょこちょい', c2['said'])

# ---- N 増えた台詞(表示だけ) ----
newk, newn, newl = [], [], []
for M in G4._mods():
    for ent in getattr(M, 'FEEL', []) + getattr(M, 'KOKO', []):
        for o in ent.get('opts', []) + ent.get('add', []):
            if o.get('keep'): continue
            newk.append(o['y'].replace('*', ''))
            if o.get('rep'): (newl if len(o['rep']) > 2 and o['rep'][2] == 'Lulu' else newn).append(o['rep'][0])
            if o.get('rl'): newl.append(o['rl'] if isinstance(o['rl'], str) else o['rl'][0])
    newl += [ent['rl'] for ent in getattr(M, 'CLUMSY', [])]
pr = [p if isinstance(p, str) else p[0] for p in GR.PRAISE][40:] + GR.NAG[6:]
def chars(L): return sum(len(s) for s in L)
print('N 増えた英語の台詞: キング %d本(%d字) / 相手 %d本(%d字) / ルル %d本(%d字) / ルルの応援・お尻叩き %d本(%d字) / 合計 %d本(%d字)' % (
    len(newk), chars(newk), len(newn), chars(newn), len(newl), chars(newl), len(pr), chars(pr),
    len(newk) + len(newn) + len(newl) + len(pr), chars(newk) + chars(newn) + chars(newl) + chars(pr)))

print('%s %d/%d' % ('OK' if not fails else 'NG', count[0] - len(fails), count[0]))
sys.exit(1 if fails else 0)
