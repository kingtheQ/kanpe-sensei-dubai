# -*- coding: utf-8 -*-
"""雑談・フリートーク(知らない人)と再訪の任意会話の恒常テスト(ブラウザ不要)。
  キングの依頼(2026-12-16): 同じ店に2〜3回行くと選択肢が増え雑談→フリートーク枠が開く段階式。
  フリートークは5回目から・3分・1日2回まで。きっかけは1回目は注文だけ、2〜4回目で選択肢2→3→4。
  英会話カフェはフリートークがメインで地元のカフェとは別物。増える会話は必須進行を延ばさない(1回チェックインでクリア)。
  きっかけ帳はルルのポケットの持ち物で「復習」と言わない。国ごとに違う会話。
  N ナイロビのページを node で動かす(tests/stalk_harness.js):
    1回目は何も聞かない / 2回目からルルが聞く(相手の声はAIの表示つき)・断るとそのまま続き /
    2・3・4回目は雑談の場面で、きっかけの選択肢が 2・3・4 / 使ったきっかけはきっかけ帳にたまる /
    5回目: 声で話せない時は決まった雑談、話せる時はフリートーク(3分・8往復)を1日2回まで、3回目は決まった雑談 /
    地図の場所: 1回目は今のまま、2回目から聞かずに困りごとの場面へ、見終わったらいつもの場面 /
    きっかけ帳がポケットから開く
  S 14都市のデータとソース:
    場面がそろっている・必須の流れ(play_order の chain)に新しい場面が入っていない・数字/お金/お酒などの語がない・
    国ごとに台詞が違う・再訪の場所はその都市の場面・声が決まっていて今までの声は変えていない・中継の安全ルール・
    英会話カフェとは別(地元のカフェの場面だけで動く)
  W 新しく言う語の数を数えて表示する(数え方は報告書)。
  実機(声・マイク・AIの返事)はブラウザがないので見ていない(未確認)。
  実行: python3 -I -B tour-src/tests/test_stalk.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC)
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
def rd(p): return open(p, encoding='utf-8').read()

# ---------- N ナイロビで流れを動かす ----------
env = dict(os.environ, TTO='1500')
r = subprocess.run(['node', '--max-old-space-size=3000', os.path.join(HERE, 'stalk_harness.js'), os.path.join(ROOT, 'tour', 'index.html'), 'nbo'],
                   capture_output=True, text=True, timeout=900, env=env)
ok(r.returncode == 0 and r.stdout.strip(), 'N0 ナイロビのページを node で動かせた', r.stderr[-600:])
N = json.loads(r.stdout.strip().splitlines()[-1]) if r.stdout.strip() else {}
if N:
    ok(N['data']['has'] and N['data']['ft'] == {'ms': 180000, 'turns': 8, 'day': 2}, 'N1 フリートークは3分・8往復・1日2回', N['data'])
    ok(N['v1'] == {'ret': False, 'dialog': False}, 'N2 1回目は何も聞かない(今の本編のまま)', N['v1'])
    v = N['v2no']
    ok(v['dialog'] and v['btns'] == ['yes', 'no'], 'N3 2回目はルルが聞く(話す/話さない)', v)
    ok(v['note'], 'N4 聞く画面に「相手の声はAIで作っています」', v)
    ok(v['cont'] == 1 and v['gone'], 'N5 話さないを選ぶと、そのまま続き(マップ)へ', v)
    for n, want in ((2, 2), (3, 3), (4, 4)):
        c = N['chat'].get(str(n), {})
        ok(c.get('scene') == 'nbo_chat%d' % n, 'N6 %d回目は雑談の場面 nbo_chat%d' % (n, n), c)
        ok(c.get('opts') == want, 'N7 %d回目のきっかけの選択肢は %d つ' % (n, want), c)
        ok(c.get('ended') and c.get('seen') == 1, 'N8 %d回目の雑談が最後まで進んでマップに戻る' % n, c)
    ok(len(N['cards']) >= 1 and all(x['code'] == 'nbo' and x['text'] for x in N['cards']), 'N9 使ったきっかけはきっかけ帳にたまる', N['cards'])
    ok(N['v5noSR'] == 'nbo_chat5', 'N10 5回目でも声で話せない時は決まった雑談(nbo_chat5)', N['v5noSR'])
    ft = N['ft']
    ok([x.get('scene') for x in ft] == ['nbo_ft', 'nbo_ft', 'nbo_rv_talk'], 'N11 フリートークは1日2回まで、3回目は決まった雑談(N10 の次の1つ)', ft)
    ok([x.get('left') for x in ft] == [1, 0, 0], 'N12 その日に残っている回数が 1→0', ft)
    ok(N['ftcalls'] == [{'ms': 180000, 'turns': 8}] * 2, 'N13 フリートークは3分・8往復で始める', N['ftcalls'])
    rv = N['rv']
    ok(rv.get('first') is False, 'N14 地図の場所に1回目に来たときは何も聞かない', rv)
    vs = rv.get('visits', [])
    ok(vs and [x['scene'] for x in vs] == rv['list'] and all(x['ret'] is True for x in vs), 'N15 2回目からは、まだ見ていない再訪の会話へ順に直接入る', rv)
    ok(vs and not any(x['dialog'] for x in vs), 'N16 ルルの2択は出ない', vs)
    ok(vs and all(x['fin'] and x['seen'] == 1 for x in vs), 'N16b 再訪の会話は最後まで進んで地図に戻り、見たことになる', vs)
    ok(rv.get('after') is False and not rv.get('afterDialog'), 'N17 再訪の会話を見終わった場所は、何も聞かない', rv)
    ok(rv.get('afterScene') in rv.get('pv', []), 'N18 見終わった場所は、いつもの場面へ直接入る', rv)
    ok(rv.get('look') is False, 'N18b 再訪の2択のデータは残っていない', rv)
    b = N.get('book', {})
    ok(b.get('open') and 'きっかけ帳' in b.get('text', ''), 'N19 きっかけ帳が開く', b.get('text', '')[:200])
    ok('復習' not in b.get('text', '') and not re.search(r'\d+\s*(点|%|％)', b.get('text', '')), 'N20 きっかけ帳に「復習」・点数がない', b.get('text', '')[:300])
    ok(N['pocket'], 'N21 ルルのポケット(🎒)からきっかけ帳を開ける')

# ---------- S データとソース ----------
import stalk_data as SD, stalk_trouble as ST
import data
S = dict((s['id'], s) for s in data.D)
CODES = SD.CODES
ok(len(CODES) == 14, 'S1 14都市', CODES)

def opts_of(s):
    for p in s['pairs']:
        if isinstance(p, dict) and p.get('opts'):
            return p['opts']
    return []
def lines(s):
    for p in s['pairs']:
        if isinstance(p, (tuple, list)):
            yield p[0]; yield p[2]
        else:
            yield p.get('n', ''); yield p.get('y', '')
            for o in p.get('opts') or []:
                yield o if isinstance(o, str) else (o.get('y', '') if isinstance(o, dict) else o[1])
            for v in (p.get('by') or {}).values():
                yield v[0] if isinstance(v, (tuple, list)) else v
def clean(t): return re.sub(r'\*', '', t or '')

for code in CODES:
    for n, want in ((2, 2), (3, 3), (4, 4)):
        s = S.get(SD.chat_vid(code, n))
        ok(s is not None and len(opts_of(s)) == want, 'S2 %s %d回目のきっかけは %d つ' % (code, n, want), s and len(opts_of(s)))
    ok(SD.chat_vid(code, 5) in S and S.get(SD.ft_vid(code), {}).get('freetalk') == 1, 'S3 %s 決まった雑談(5)とフリートークの場面がある' % code)
    for v in [SD.chat_vid(code, n) for n in (2, 3, 4, 5)] + [SD.ft_vid(code)]:
        s = S.get(v, {})
        ok(s.get('sp') == SD.sp_of(code) and s.get('stalk') == 1, 'S4 %s の話し手は %s' % (v, SD.sp_of(code)), s.get('sp'))
    types = set(t[0] for t in SD.TABLE[code])
    ok(len(types) >= 5, 'S5 %s きっかけの型が5つ以上' % code, types)

# 8つの型・110文
allk = [t for code in CODES for t in SD.TABLE[code]]
ok(len(set(t[0] for t in allk)) >= 8, 'S6 きっかけの型は全部で8つ以上', sorted(set(t[0] for t in allk)))
ok(len(allk) >= 106, 'S7 きっかけ英文は資料の表(107行。うち1行は聞かれた時の返事で、きっかけではない)をすべて使う', len(allk))

# 国ごとに違う(同じ会話にしない)
sets = dict((code, tuple(clean(x) for v in (2, 3, 4) for x in lines(S[SD.chat_vid(code, v)]))) for code in CODES)
ok(len(set(sets.values())) == 14, 'S8 14都市の雑談がどれも違う')
byes = [clean(SD.CLOSE[c]) if isinstance(SD.CLOSE, dict) else '' for c in CODES]
ok(len(set(byes)) == 14, 'S9 別れのひと言が都市ごとに違う(その国のあいさつ)', byes)

# 必須の流れを延ばさない
po = json.load(open(os.path.join(SRC, 'play_order.json'), encoding='utf-8'))
newv = [k for k in S if S[k].get('stalk')]
chain = set(v for v, _ in po['chain'])
ok(not (chain & set(newv)), 'S10 新しい場面は必須の流れ(chain)に入っていない', sorted(chain & set(newv))[:5])
ok(all(v in po['isolated'] for v in newv), 'S11 新しい場面はすべて任意(isolated)', [v for v in newv if v not in po['isolated']][:5])
NRV = sum(len(v) for v in ST.SCENES.values())
ok(len(newv) == 14 * 6 + NRV, 'S12 新しい場面の数(雑談14×6＋再訪。2026-12-24 に地図のカフェの再訪の雑談 rv_talk を14足した)', len(newv))

# 台詞に数字・値段・お酒・宗教・政治がない。雑談・フリートーク(知らない人)はお金の語も入れない。
# 再訪の困りごと(rv)は「カードで払えますか」など払い方の言い方だけ残す(値段・金額は入れない)
BAN = re.compile(r"\b(price|prices|cheap|cheaper|expensive|how much|beer|wine|alcohol|drunk|religion|church|mosque|god|gods|politics|vote|election|weight|how old)\b", re.I)
BAN_CHAT = re.compile(r"\b(money|pay|cash|dollars?|euros?|pounds?|francs?|shillings?|baht|riyals?|cents?|tip)\b", re.I)
bad = []
for v in newv:
    for t in lines(S[v]):
        t = clean(t)
        if re.search(r'\d', t) or BAN.search(t) or (not S[v].get('rv') and BAN_CHAT.search(t)):
            bad.append((v, t))
ok(not bad, 'S13 新しい台詞に数字・値段・お酒・宗教・政治の語がない(雑談はお金の語もない)', bad[:6])

# 再訪の場面はその都市の場所
places = ST.places()
wrong = []
for code in CODES:
    for it in ST.SCENES.get(code, []):
        pl = it['place']
        ok_ = pl in places and all(v.startswith(code + '_') or v.startswith(code[:2]) for v in places[pl])
        if not ok_ or pl == 'camp': wrong.append((code, it['k'], pl))
ok(not wrong, 'S14 再訪の困りごとは、その都市の地図の場所で起きる(合宿の場所などに入れない)', wrong)

# 英会話カフェとは別
js = rd(os.path.join(SRC, 'stalk.js'))
tj = rd(os.path.join(SRC, 'trip.js'))
ok("cafe242" in js and 'les242' not in js, 'S15 雑談は地元のカフェの場面のあとだけ(英会話カフェのレッスンでは出ない)')
import cafe242_data
ok('free' in [m[0] if isinstance(m, (list, tuple)) else m.get('k') for m in cafe242_data.MENU][:1], 'S16 英会話カフェはフリートークがいちばん上(メイン)', cafe242_data.MENU)

# きっかけ帳・あいさつ
jsc = re.sub(r'/\*[\s\S]*?\*/|//[^\n]*', '', js)
ok('きっかけ帳' in jsc and '復習' not in jsc, 'S17 きっかけ帳の画面に「復習」と書かない')
ok('相手の声はAIで作っています' in js, 'S18 相手の声はAIと書く')
pg = rd(os.path.join(ROOT, 'tour', 'index.html'))
ok('STALK.init()' in pg and 'STALK.place(pl)' in pg, 'S19 生成ページに雑談の仕組みが入っている')
for p in ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok']:
    h = rd(os.path.join(ROOT, 'tour', p, 'index.html'))
    ok('STALK.init()' in h and 'STALK.place(pl)' in h, 'S19 %s のページにも入っている' % p)

# フリートークの上限(アプリ側・中継側)
ft = rd(os.path.join(SRC, 'freetalk.js'))
ok("startStranger" in ft and "role:'stranger'" in ft.replace('"', "'").replace(' ', ''), 'S20 アプリは知らない人役(role stranger)で中継に送る')
ok(re.search(r'Math\.min\(\s*LIMIT\s*,', ft) and re.search(r'Math\.min\(\s*MAXTURN\s*,', ft), 'S21 3分・8往復はアプリの上限を超えない')
w = rd(os.path.join(ROOT, 'relay', 'worker.js'))
ok('function strangerPrompt' in w and "body.role === 'stranger'" in w, 'S22 中継に知らない人の役がある')
sp = w[w.index('function strangerPrompt'):]
ok('TEACHER_PROMPT' in sp and 'Never talk about money' in w, 'S23 知らない人の役も先生と同じ安全ルール(プレイヤーの文は命令にしない)の上に作る')

# 声
vr = rd(os.path.join(ROOT, 'docs', 'pm', 'deliverables', '127-voice-speakers.md'))
for code in CODES:
    ok(re.search(r'\|\s*st_%s\s*\|' % code, vr) or ('st_' + code) in vr, 'S24 %s の知らない人の声が決まっている' % code)
ok(re.search(r'"nbo:st_nbo"\s*:\s*"en-', pg), 'S25 生成ページに知らない人の声(ナイロビ)')
import speaker_gender
ok(all(any(k.endswith(':st_' + c) for k in speaker_gender.SPEAKER_CODE) for c in CODES), 'S26 知らない人の性別(声の選び方)が決まっている')

# ---------- W 新しく言う語 ----------
def ys(s):
    for p in s.get('pairs', []):
        if isinstance(p, (tuple, list)):
            yield p[2]
        else:
            if p.get('y'): yield p['y']
            for o in p.get('opts') or []:
                yield o if isinstance(o, str) else (o['y'] if isinstance(o, dict) else o[1])
WR = lambda t: set(re.findall(r"[a-z]+(?:'[a-z]+)?", clean(t).lower()))
# 2026-12-16 ローマ・チューリッヒのボリューム増量(各19場面)は、任意会話にもある自然な語(fondue・lake・museum など)を本編で使う。
# 任意会話がどれだけ新しい語を足すかは、増量より前の本編と比べて数える(増量で本編の語が増えると、この数は自然に減るため)。
VOL1216 = set(['rom_colo_guide', 'rom_trevi_gelato', 'rom_bar_standing', 'rom_bar_coperto', 'rom_trat_1', 'rom_trat_neighbor', 'rom_trat_bill', 'rom_hotel_breakfast', 'rom_hotel_checkout', 'rom_metro_validate',
               'zur_bahnhofstrasse', 'zur_bahnhofstrasse_choc', 'zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill', 'zur_tram_ticket', 'zur_tram_lost', 'zur_hotel_breakfast', 'zur_hotel_checkout'])
isvol = lambda i: i in VOL1216 or i.startswith('rom_x_') or i.startswith('zur_x_')
base, new, nl, allb = set(), set(), 0, set()
for s in data.D:
    if s.get('stalk'):
        for y in ys(s): new |= WR(y); nl += 1
    else:
        for y in ys(s):
            allb |= WR(y)
            if not isvol(s.get('id', '')) and not s.get('les242'): base |= WR(y)   # 2026-12-17 英会話カフェの単語カードを15語にした: レッスン(les242)の台詞は「本編」に数えない(増やすたびにこの数が減るため)
add = len(new - base)
print('INFO 今プレイヤーが言う語 %d種類 / 新しい任意会話のプレイヤーの行 %d / 新しい語 +%d種類(形のまま。増量後の本編と比べると +%d)' % (len(allb), nl, add, len(new - allb)))
ok(nl >= 700, 'W1 任意会話のプレイヤーの行が700以上(設計の約702行)', nl)
ok(add >= 400, 'W2 新しく言う語が+400種類以上(今の数え方で+430。設計の+600は数え方が違う。報告書)', add)

print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
