# -*- coding: utf-8 -*-
"""2026-12-27(恒常テスト・ブラウザ不要): 知らない人の会話は、場面に合う場所だけに出る。上達の褒め言葉は、その土地のスタッフ本人の絵と声で出る。
キングの実機の報告(2026-12-27、ロヴァニエミの郵便局):
  1. 旅行者が突然「What is this fruit called?」と聞いてきた。画面に果物はなかった。
  2. ペンを借りる旅行者がスーツ姿で、郵便局の職員に見えた。
  3. 「Short and clear. Good English.」の褒め言葉の絵が別の人で、誰が言っているのか分からなかった。旅行者同士で英語を褒めるのも変。
確かめること:
  A 全ページ・全場面・全話題の総当たりで、場面に合わない話題が0。郵便局のような屋内で、果物の話は出ない。
  B じっさいに何千回も起こして、合わない話題・客室や車内に入ってくる人が0。
  C 文が「その場に見える物」を指すなら、その物の札がある絵だけ。絵に描かれない小物を「これ・それ」と指さない。
  D 褒め言葉は、スタッフの場面だけ・話した本人の絵。旅行者・ほかの客の台詞にも、英語を褒める文がない。
  E ペンを借りる旅行者は、旅行者だと分かる絵(冬の帽子とリュック)。
絵が場面に合って見えるか・声は、ブラウザと実機でしか分からない(test_strangerfit1227_ui.py・キングの実機)。
使い方: python3 -I -B tour-src/tests/test_strangerfit1227.py(先に python3 tour-src/build.py)"""
import collections, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC); sys.dont_write_bytecode = True
import enc1220_data as E
import enc1224_data as P
import enc1227_data as F
import speaker_gender as SG
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:900]))
    if not c: fails.append(m)

r = subprocess.run(['node', os.path.join(HERE, 'strangerfit1227_harness.js'), ROOT], capture_output=True, text=True, timeout=900)
ok(r.returncode == 0 and r.stdout.strip(), 'R0 全ページを node で動かせた', r.stderr[-600:])
if fails: print('NG'); sys.exit(1)
O = json.loads(r.stdout.strip().splitlines()[-1])
ok(len(O) >= 14 and not [k for k, v in O.items() if v['errs'] or not v['r']], 'R1 %dページぜんぶ、起動のエラーなし' % len(O), dict((k, v['errs']) for k, v in O.items() if v['errs']))
SC = [(pg,) + tuple(x) for pg, v in O.items() for x in v['r']['sc']]     # (ページ, 場所, 場面, 絵, out/in/tr, 夜, 都市, 個室か, 出てよい話題, [[国, 話題]])
GO = [(pg,) + tuple(x) for pg, v in O.items() for x in v['r']['go']]     # (ページ, 行き先, 絵, 話題, 国, 歩く人, 文, 締め, lit=0/can=1)
TP = dict((t['k'], t) for t in E.TOPICS)
CITY = lambda bg: F.BGCITY[bg.split('-')[0]]

# ---- 表の形
ok(set(F.ZONE) == set(P.PLACE), 'T1 背景の絵(%d枚)ぜんぶに、場所の種類と見える物の札がある' % len(F.ZONE), sorted(set(F.ZONE) ^ set(P.PLACE))[:5])
ok(all(set(t) <= set(F.TAGJA) and z in F.ZJA for z, t in F.ZONE.values()), 'T2 札と場所の種類は、決めた言葉だけ')
ZS = set(z for z, _ in F.ZONE.values())
ok(not [k for k, c in F.COND.items() if not set((c['z'] or []) + (c['nz'] or [])) <= ZS or not set(c['all'] + c['any'] + c['no']) <= set(F.TAGJA)], 'T3 話題の条件に、表に無い場所や札がない')
ok(len(SC) >= 400 and len(set(x[3] for x in SC)) >= 300, 'T4 知らない人の場面が借りられる場面 %d・絵 %d枚を総当たりした' % (len(SC), len(set(x[3] for x in SC))))
print('INFO 話題 %d x 場面 %d x 国 %d = %d 通り' % (len(TP), len(SC), len(E.NAT), len(TP) * len(SC) * len(E.NAT)))

# ---- A 総当たり
bad = []
for x in SC:
    pg, pl, v, bg, t, n, city, pr, okk, by = x
    z = F.ZONE.get(bg)
    if not z or pr: continue
    for nat, L in by:
        want = [k for k in TP if t in TP[k]['at'] and not (n and TP[k]['day']) and F.fine(k, bg, city, nat, 'yjacket')]
        if L != want: bad.append((v, bg, nat, sorted(set(L) ^ set(want))[:4]))
ok(not bad, 'A1 ゲームの中の判定は、1枚ずつ見て決めた表と全部同じ(合わない話題は0)', bad[:4])
ok(all(bool(x[7]) == (F.ZONE.get(x[3], ('', ''))[0] == 'private') for x in SC), 'A2 客室・車内・ゴンドラ・個室は「知らない人が入らない所」になっている')
PO = [x for x in SC if x[3] == 'rovaniemi-postoffice-v1.png']
ok(PO and all('fruit' not in x[8] and 'eat' not in x[8] and 'menu' not in x[8] for x in PO), 'A3 ロヴァニエミの郵便局では、果物・食べ物・メニューの話は出ない(キングの実機 2026-12-27)', [x[2] for x in PO])
FR = set(x[3] for x in SC if 'fruit' in x[8])
ok(FR == {'honolulu-supermarket-bit.png', 'lis-market.png', 'rome-market.png'}, 'A4 果物の話が出てよいのは、果物が見えている食べ物の市場・店の3枚だけ', sorted(FR))
IND = [x for x in SC if x[4] in ('in', 'tr') and F.ZONE.get(x[3], ('', ''))[0] != 'foodmarket']
ok(len(IND) > 200 and not [x[2] for x in IND if 'fruit' in x[8]], 'A5 郵便局・ホテル・博物館・空港など、市場でない屋内(%d場面)で果物の話は0' % len(IND), [x[2] for x in IND if 'fruit' in x[8]][:5])
few = [(x[3], len(x[8])) for x in SC if not x[7] and len(x[8]) < 30]
ok(not few, 'A6 どの場所でも、出せる話題が30種以上ある(しぼりすぎて同じ話ばかりにならない)', few[:5])
nb = O['nairobi']['r']['nobg']
ok(nb and not [k for k in nb if any(F.COND.get(k, F._c())[q] for q in ('z', 'nz', 'all', 'any', 'no'))], 'A7 表に無い新しい絵では、場所や見える物を問わない話題だけ', nb)

# ---- B じっさいに起こす
ok(len(GO) > 4000 and all(x[2] for x in GO), 'B1 どの場所へ行くときも、知らない人の場面を起こせた(%d回)' % len(GO), [x[:2] for x in GO if not x[2]][:4])
G2 = [x for x in GO if x[2]]
ok(not [x for x in G2 if F.ZONE.get(x[2], ('', ''))[0] == 'private'], 'B2 客室・車内・個室に、知らない人は入ってこない', [x[:4] for x in G2 if F.ZONE.get(x[2], ('', ''))[0] == 'private'][:4])
mis = [x[:6] for x in G2 if x[2] in F.ZONE and not (F.fine(x[3], x[2], CITY(x[2]), x[4], x[5]) and P.PLACE[x[2]] in TP[x[3]]['at'])]
ok(not mis, 'B3 %d回起こして、場面に合わない話題は0' % len(G2), mis[:4])
CK = dict(zip([c[0] for c in E.CLOSE], F.close_kinds(E.CLOSE)))
ok(not [x for x in G2 if x[7] and CK[x[7]] == 't' and TP[x[3]]['kind'] != 'ask'], 'B4 「手伝ってくれてありがとう」の締めは、何かを聞いてきた人だけ', [x[3] for x in G2 if x[7] and CK[x[7]] == 't' and TP[x[3]]['kind'] != 'ask'][:4])
ok(not [x for x in G2 if x[7] and CK[x[7]] == 'g' and (F.ZONE.get(x[2], ('', ''))[0] in ('cabin', 'ride') or x[3] == 'seat')], 'B5 座った人・乗り物の中の人は「もう行かなきゃ」と言わない')
ok(not [x for x in G2 if F.COND.get(x[3], F._c())['ni'] and x[8] and x[6] != TP[x[3]]['can']], 'B6 とっさの一言(くつひもがほどけてる など)の前に、自己紹介をはさまない')

NV = dict((n['k'], n.get('never')) for n in E.NAT)
ok(not [x for x in G2 if NV[x[4]] and NV[x[4]] == CITY(x[2])], 'B7 その都市の国の人が「旅行で来ました」と言わない(ロンドンでロンドンの人 など)', [x[:5] for x in G2 if NV[x[4]] and NV[x[4]] == CITY(x[2])][:4])

# ---- C 文が指している物は、画面に見えている
POINT = [(r'\bthis fruit\b', 'R'), (r'\bthis menu\b', 'M'), (r'\b(that food|food over there)\b', 'F'), (r'\bin front of this\b', 'P'), (r'\bsitting here\b', 'S'), (r'\bin that tree\b', 'T'), (r'\bon the grass\b', 'K'),
         (r'\bthat cloud\b', 'C'), (r'\bthis word\b', 'N'), (r'\bend of the line\b', 'L'), (r'\b(this view|best spot)\b', 'V'), (r'\bwaiting (here|for this)\b', 'A')]
allt = lambda t: [t['lit'], t['can']] + [q for o in t['o'] for q in (o['y'], o['rep'])]
for rx, tag in POINT:
    ks = [k for k, t in TP.items() if any(re.search(rx, s, re.I) for s in allt(t))]
    b2 = [(k, x[3]) for x in SC if not x[7] for k in ks if k in x[8] and tag not in F.ZONE[x[3]][1]]
    ok(ks and not b2, 'C1 「%s」と指す話(%s)は、%sが見えている絵だけ' % (rx.replace('\\b', ''), '・'.join(ks), F.TAGJA[tag]), b2[:4])
UNSEEN = re.compile(r"\b(this|that|my|your) (glove|balloon|ice cream|poster|bird|duck|paper|selfie|bracelet|flower|shopping bag|sunglasses|umbrella|sandwich|sock)\b(?! (is|was) (at|in)\b)|\bon your head\b|\bon that poster\b|\bLook at this\b|\bthese shoes\b", re.I)
HAD = {'duck', 'sandwich', 'blue_ice', 'sock'}      # 「今日こんなことがあった・なくした」という話(その場に物は無い)
b3 = [(k, s) for k, t in TP.items() if k not in HAD for s in allt(t) if UNSEEN.search(s)]
ok(not b3, 'C2 絵に描かれていない小物を「これ・それ」と指さない', b3)
ok(all(re.search(r'today|yesterday|at lunch|lost', TP[k]['can']) for k in HAD), 'C3 その場に無い物の話は「今日あった・なくした」話になっている')

# ---- D 上達の褒め言葉
PR = [(pg,) + tuple(x) for pg, v in O.items() for x in v['r']['pr']]     # (ページ, 場面, 話す人, 声, スタッフか, カードの絵, 場面の絵)
NOT = re.compile(r'\b(travel|tourist|passenger|passerby|passing|guest|visitor|diner|family|student|local|villager|resident|commuter|neighbour|stranger|tout|next table|person|man|woman|walker|snorkeler|stargazer|photographer|lulu)\w*\b', re.I)
wrong = [(x[1], x[2]) for x in PR if x[4] and NOT.search(re.sub(r'\broom service\b', '', x[2], flags=re.I)) and not re.search(r'tour guide|tourist information staff|travel counter staff', x[2], re.I)]
ok(not wrong, 'D1 褒め言葉を言ってよい人に、旅行者・ほかの客・通りすがり・客引きが入っていない', wrong[:6])
TJ = open(os.path.join(SRC, 'trip.js'), encoding='utf-8').read()
def table(name):
    i = TJ.index('var ' + name + '={') + len('var ' + name + '='); j = TJ.index('};', i) + 1
    return TJ[i:j]
GR = dict((m.group(1), re.findall(r"'([a-z]{3}_\w+)'", m.group(2))) for m in re.finditer(r"([a-z]+_\w+):(\[\[.*?\]\])", re.sub(r'/\*.*?\*/', '', table('GROUPS'), flags=re.S)))
RQ = dict((m.group(1), re.findall(r"'(\w+)'", m.group(2))) for m in re.finditer(r"([A-Z]{3}):\[([^\]]*)\]", table('REQ210')))
byv = dict((x[1], x) for x in PR)
CA = dict((c, [byv[v] for g in G[1:] for v in GR.get(g, []) if v in byv]) for c, G in RQ.items())
CA = dict((c, L) for c, L in CA.items() if L)
show = [x for L in CA.values() for x in L if x[4] and x[5]]
ok(len(CA) == 14 and all(sum(1 for x in L if x[4] and x[5]) >= 3 for L in CA.values()), 'D2 14都市どこでも、褒め言葉を言えるスタッフの場面が3つ以上ある(褒め言葉が消えていない)', dict((c, sum(1 for x in L if x[4] and x[5])) for c, L in CA.items()))
ok(len(show) >= 100 and all(x[5] == x[6] for x in show), 'D3 カードの絵は、いま話した本人の絵と同じ(%d場面)' % len(show), [x[1:] for x in show if x[5] != x[6]][:5])
ART_DIR = os.path.join(ROOT, 'tour', 'assets', 'art')
fpng = lambda n: os.path.join(ART_DIR, (n[1:] if n.startswith('@') else 'npc/' + n) + '.png')
ok(all(os.path.isfile(fpng(x[5])) for x in show), 'D4 カードの絵のファイルが、ぜんぶある', [x[5] for x in show if not os.path.isfile(fpng(x[5]))][:5])
rv = O['rovaniemi']['r']['rvn']
w = dict(rv.get('want') or [])
ok(rv.get('here') == 'RVN' and rv.get('on') and w == {'rvn_post1': True, 'rvn_post2': False, 'rvn_village2': False, 'rvn_hotel2': False, 'rvn_reindeer1': True, 'rvn_santa1': True},
   'D5 ロヴァニエミ: 郵便局の係の人・トナカイの世話係・サンタの場面のあとは出る。ペンの旅行者・村人・夜の旅行者の場面のあとは出ない', rv)
ok('up212Staff(S0)&&(!artOn212()||!!up212Pic(S0))' in TJ and 'srSay(voice,U.e' in TJ and '},sp,pitch,k,false)}' in TJ, 'D6 声は、話した本人(sp)の声のまま')
LAUD = re.compile(r"\byour english (is|sounds?)\b|\bspeak english (so |very |really )?well\b|\bgood english\b|\byour (accent|pronunciation) is\b|\byou sound like a local\b|\btalk like (a|an) \w+ now\b|\byour (thai|greek|italian|german|portuguese|swahili) is\b|\bsay it (so |very )?well\b|\bspeak very clearly\b|\blearned it well\b", re.I)
STAFF = re.compile(r'\b(staff|seller|clerk|vendor|server|desk|owner|shopkeeper|keeper|barista|cashier|boatman|guide|receptionist|porter|valet|room service|santa claus|officer|volunteer|teacher|crew)\b', re.I)
LI = [(pg,) + tuple(x) for pg, v in O.items() for x in v['r']['li']]
b4 = sorted(set((x[1], x[2], x[3]) for x in LI if LAUD.search(x[3]) and not STAFF.search(x[2] or '') and not re.match(r'[a-z]{3}_sch_', x[1])))
ok(len(LI) > 4000 and not b4, 'D7 旅行者・ほかの客・通りすがりの人の台詞(全%d文)に、英語や発音を褒める文がない' % len(LI), b4[:6])
et = [s for t in TP.values() for s in allt(t)] + [s for c in E.CLOSE for s in c] + E.NO_BYE + E.OPENERS + E.INTRO
for R_ in list(E.REUNION.values()): et += [x for _, me in R_['hi'] for p in me for x in p] + [x for q, a in R_['ask'] for p in a for x in p] + [x for p in R_['bye'] for x in p]
et += [x for q, a in E.REUNION_ASK for p in a for x in p] + [x for p in E.REUNION_ME for x in p] + [x for L in E.CITY_ASK.values() for q, a in L for p in a for x in p]
ok(not [s for s in et if LAUD.search(s) or re.search(r'your english|you sound great|good luck with your english', s, re.I)], 'D8 知らない人・友達の台詞にも、英語を褒める文がない', [s for s in et if LAUD.search(s) or re.search(r'your english|you sound great', s, re.I)])

# ---- E ペンを借りる旅行者
pen = [x for x in PR if x[3] == 'r_poststand']
ok(pen and all(x[6] == 'n1217h131-z_lost' and x[2] == 'Traveler' for x in pen), 'E1 郵便局でペンを借りる旅行者は、冬の帽子とリュックの人(スーツの人ではない)', pen)
ok(not [x[1:] for x in PR if x[6] and x[6].startswith('w-front-man-suit') and re.search(r'^(traveler|tourist)', x[2] or '', re.I)], 'E2 旅行者の役に、スーツの人の絵を使っていない', [x[1:] for x in PR if x[6] and x[6].startswith('w-front-man-suit') and re.search(r'^(traveler|tourist)', x[2] or '', re.I)])
ok("'rvn:r_poststand': 'n1217h131-z_lost'" in open(os.path.join(SRC, 'speaker_gender.py'), encoding='utf-8').read() and SG.SPRITE_GENDER['n1217h131-z_lost'][0] == 'm', 'E3 絵の性別は、声(男の人)と同じ')

print('\n' + ('ALL OK' if not fails else 'NG %d' % len(fails)))
sys.exit(1 if fails else 0)
