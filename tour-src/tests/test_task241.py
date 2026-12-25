# -*- coding: utf-8 -*-
"""タスク241(キング 2026-12-15・カンペ先生の指摘 2・3・8)の恒常テスト。ブラウザ不要(node の vm で生成ページの script を動かす: lobby241_harness.js)。
(A) ホテルの部屋(hroom)は地図の場所から外し、ロビー(hsong)の選択肢「Our room」に入れた(場面 nbo_room はそのまま)
(B) ロビーの選択肢(プール・バー・部屋)は、1つ終わるとロビーに戻る。外(マップ)へ出るのは「マップに もどる」と出口ボタンだけ。4つの時間帯すべて
(C) 行った所に ✓・次は まだの所を選んだ状態・戻ったときのスタッフの一言は英語だけ。印は今の遊びの間だけ(保存キーを足さない)
(D) 全都市の「中に選択肢がある場所(hub)」の点検: 地図にあるのは 羽田=賢者の広間・ナイロビ=ロビー、ドーハ=タクシー/メトロ・搭乗ゲート(選ぶこと自体が移動=マップへ出る作り)だけ
(E) 24時間ルールで断る場面のチケット: 着いた時刻(=出発できる時刻の24時間前)・出発できる時刻(いちばん大きい)・いまの時刻(小さい)。文字は英語だけ。世界マップのゲートにも出す
使い方: python3 tour-src/tests/test_task241.py"""
import json, os, re, subprocess, sys, datetime
from zoneinfo import ZoneInfo
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE); ROOT = os.path.dirname(SRC)
H = os.path.join(HERE, 'lobby241_harness.js'); TOUR = os.path.join(ROOT, 'tour', 'index.html')
R = []
def chk(name, ok, val=''):
    R.append((name, bool(ok))); print(('OK  ' if ok else 'NG  ') + name + ('' if ok else '  -> ' + str(val)[:400]))
def run(page, mode):
    p = subprocess.run(['node', H, page, mode], capture_output=True, text=True, timeout=300)
    try: return json.loads(p.stdout)
    except Exception: return {'_err': p.stderr[-600:]}
JA = re.compile(r'[぀-ヿ一-鿿]')
CLK = re.compile(r'^\d{1,2}:\d\d [AP]M$')
sys.path.insert(0, SRC)
import song_data, tod_data, onemap_data   # noqa: E402

# ---------- (A) データ ----------
menu = song_data.LOBBY_HUB['menu']
chk('A1 ロビーの選択肢は プール・バー・部屋 の3つ(この順)', [m[1] for m in menu] == ['nbo_pool', 'nbo_bbar', 'nbo_room'], menu)
chk('A2 選択肢の文字と戻りの一言は英語だけ(日本語を足さない)', all(not JA.search(m[0]) for m in menu) and not JA.search(song_data.LOBBY_HUB['back']), menu)
chk('A3 部屋は全時間帯で nbo_room(場所×時間帯の表)', tod_data.HUB_TABLES['hsong']['nbo_room'] == dict((s, 'nbo_room') for s in tod_data.SLOTS))
src_om = open(os.path.join(SRC, 'onemap_data.py'), encoding='utf-8').read()
chk('A4 一枚地図のスポットに hroom がない', "S('hroom'" not in src_om)
o = run(TOUR, 'm')
chk('A5 生成ページが動く(エラーなし・中を見る口あり)', o.get('hooked') == 1 and o.get('errs0') == [], o.get('errs0') or o.get('_err'))
d = o.get('data', {})
chk('A6 地図のどのモード(タブ)にも hroom はない・到着は immig,bag,sim,taxi,hsong', d.get('hroomInModes') is False and d.get('narr') == 'immig,bag,sim,taxi,hsong', d)
chk('A7 場所の索引(PBY)には hroom が残り、部屋の場面 nbo_room を開ける', d.get('hroomPBY') == 'nbo_room', d)
chk('A8 地図のスポット(一枚地図)に hroom がない', 'hroom' not in (d.get('spots') or ''), d.get('spots'))
chk149 = open(os.path.join(SRC, 'chk149_data.js'), encoding='utf-8').read()
rows = re.findall(r'\{"v":"nbo_room"[^}]*\}', chk149)
chk('A9 チェック画面の nbo_room はロビー経由(hub hsong → nbo_room)で開く', rows and all('"k":"hub","p":"hsong","a":"nbo_room"' in r for r in rows), rows)

# ---------- (B)(C) 流れ(4つの時間帯) ----------
PICKS = ['The swimming pool', 'The Balcony Bar', 'Our room']
EXP_SC = {'m': ['nbo_pool1', 'nbo_bar_q', 'nbo_room'], 'd': ['nbo_pool1', 'nbo_bar_q', 'nbo_room'], 'e': ['nbo_song', 'nbo_bar1', 'nbo_room'], 'n': ['nbo_song', 'nbo_bar1', 'nbo_room']}
BACK = song_data.LOBBY_HUB['back']
for slot in ['m', 'd', 'e', 'n']:
    o = o if slot == 'm' else run(TOUR, slot)
    en = o.get('enter', {})
    lab = [x['t'] for x in en.get('labels', [])]
    chk('B1[%s] ロビーの選択肢は 3つ + 「マップに もどる」(4つ)' % slot, lab == PICKS + ['マップに もどる'], lab)
    chk('B2[%s] 入ったときは時間帯のあいさつ(戻りの一言ではない)・最初はプールを選んだ状態' % slot, en.get('st', {}).get('msg') not in ('', BACK) and [x['sel'] for x in en.get('labels', [])] == [True, False, False, False], en)
    for i, q in enumerate(o.get('seq', [])):
        nm = q['pick']
        chk('B3[%s] %s → 場面 %s に入る' % (slot, nm, EXP_SC[slot][i]), q['pressed'] and q['scene'] == EXP_SC[slot][i], q)
        e = q['run']['end']
        chk('B4[%s] %s が終わると ロビーに戻る(マップへ出ない)' % (slot, nm), q['run']['stuck'] == 0 and e['view'] == 'scene' and e['phase'] == 'hub' and e['pl'] == 'hsong', q['run'])
        chk('B5[%s] %s のあと: スタッフの一言は「%s」' % (slot, nm, BACK), e['msg'] == BACK, e['msg'])
        oks = [x['ok'] for x in q['after']['labels']]; sel = [x['sel'] for x in q['after']['labels']]
        chk('B6[%s] %s のあと: 行った所(%d つ)に ✓・「マップに もどる」に ✓ なし' % (slot, nm, i + 1), oks == [True] * (i + 1) + [False] * (3 - i - 1) + [False], oks)
        want = i + 1 if i < 2 else 0
        chk('B7[%s] %s のあと: まだの所(全部行ったら先頭)を選んだ状態' % (slot, nm), sel.index(True) == want, sel)
    chk('B8[%s] 部屋のあと夢(229)の呼び戻しを通ってもロビーへ(夢は部屋から1回・直接開いたときに1回)' % slot, o.get('dream') == 2, o.get('dream'))
    xm = o.get('exitMid', {})
    chk('C1[%s] 場面の途中の出口ボタンは マップへ・ロビーへ戻る印は消える' % slot, xm.get('after', {}).get('view') == 'map' and json.loads(xm.get('lob', '{}')).get('cur') is None and json.loads(xm.get('lob', '{}')).get('backNext') == 0, xm)
    re_ = o.get('reenter', {})
    chk('C2[%s] マップから入り直すと、いつものあいさつ(戻りの一言ではない)・✓ は今の遊びの間残る' % slot, re_.get('msg') != BACK and [x['ok'] for x in re_.get('labels', [])] == [True, True, True, False], re_)
    chk('C3[%s] 「マップに もどる」だけが外(マップ)へ出る' % slot, o.get('mapBtn', {}).get('pressed') and o['mapBtn']['after']['view'] == 'map', o.get('mapBtn'))
    chk('C4[%s] ロビーを通らず直接開いた部屋(チェック画面など)は 今までどおりマップへ' % slot, o.get('direct', {}).get('scene') == 'nbo_room' and o['direct']['end']['view'] == 'map', o.get('direct'))
    chk('C5[%s] 動かしている間のエラーは 地図を描く所(作り物の DOM)だけ' % slot, all('toFixed' in x for x in o.get('errs', []) + o.get('clickErr', [])), o.get('errs'))
song = open(os.path.join(SRC, 'song.js'), encoding='utf-8').read()
chk('C6 保存キー(localStorage)を足していない(ロビーの印はメモリだけ)', 'localStorage' not in song[song.index('var lob241'):song.index('window.__lobbyPick')])
for fn in ['function hearScene', 'function roomRest', 'function songListen']:
    i = song.index(fn); j = song.find('\nfunction ', i + 10); body = song[i:j if j > 0 else len(song)]
    chk('C7 %s の終わりは leave241(ロビーから来たらロビーへ)。showMap を直接呼ばない' % fn.split()[1], 'leave241()' in body and 'showMap()' not in body.replace('later(700,function(){showMap()})', 'X'), fn)

# ---------- (D) 全都市の hub の点検 ----------
EXPECT = {'index': [('sage', False), ('hsong', False)], 'doha': [('dride', True), ('dgate', True), ('dohapt1', True)],   # 2026-12-25 dohapt1=空港の到着ホール(3つから選ぶ)
          'athens': [('ataxi', True), ('agate', True)], 'rome': [('mtaxi', True), ('mdplat', True)], 'bangkok': [('kdgate', True), ('kpattaya', True)],   # 2026-12-21 パタヤ(寄り道)は▶で行き先を選ぶ場所に(キング「入るとパタヤの寄り道7件とホテルへ行ける形」)   # 2026-12-20 バンコクの到着はパタヤ行きのバスだけ(キング「タクシーと空港電車は外して」)。ktaxi は▶の選択の場所ではなくなった
          'newyork': [('nyticket', True), ('nyliberty', True)],   # 2026-12-18 ニューヨーク増量: 自由の女神(寄り道)は「船で近くを通る／島に上陸する」を▶で選ぶ(キングの依頼。選ぶとその場面が始まり、終わるとマップへ出る作り)
          # 2026-12-20 キング「地図の項目は全部行ける場所だけ」: 出発前の出来事(ゲートの変更など。apt_data.MERGE)は丸にせず、起きる場所の▶に入れた
          'frankfurt': [('ftrain', True)], 'honolulu': [('hnboard', True), ('hnrental', True)],   # 2026-12-24 レンタカー: 車を受け取ったあとは「係員と話す／ドライブに出る」を▶で選ぶ(ドライブは任意)
           'lisbon': [('lgate', True)], 'london': [('udgate', True)],
          'rovaniemi': [('rgate', True)], 'sydney': [('sexit', True)], 'zurich': [('ztrain', True)]}
# 2026-12-16: アテネ・ローマ・バンコクの到着のタクシーと電車(地下鉄)も、ドーハと同じ▶の選択の場所にした
pages = ['index'] + sorted(n for n in os.listdir(os.path.join(ROOT, 'tour')) if os.path.isfile(os.path.join(ROOT, 'tour', n, 'index.html')) and n not in ('maptest', 'ending'))
for pg in pages:
    f = TOUR if pg == 'index' else os.path.join(ROOT, 'tour', pg, 'index.html')
    h = run(f, 'hubs')
    got = [(x['id'], x['hubMap']) for x in h.get('hubs', []) if x['onMap']]
    chk('D1 %s: 地図にある「中に選択肢がある場所」は %s' % (pg, EXPECT.get(pg, [])), h.get('errs') == [] and got == EXPECT.get(pg, []), (got, h.get('errs')))

# ---------- (E) チケット ----------
o = run(TOUR, 'm'); t = o.get('ticket') or {}
chk('E1 チケットが作れる・時刻のない断り(到着の手続き中)では作らない', bool(t) and o.get('ticketNull') is True, t)
chk('E2 着いた時刻 = 出発できる時刻の24時間前(ナイロビの時刻)', t.get('arrived') == t.get('expArr') and CLK.match(t.get('arrived') or ''), t)
chk('E3 出発できる時刻(大きい字)= スタッフの台詞と同じ書き方', t.get('until') == t.get('expDep') == (t.get('cls') or {}).get('sr-tk-dt'), t)
chk('E4 いまの時刻は「NOW 時刻」(小さい字)', (t.get('cls') or {}).get('sr-tk-n') == 'NOW ' + (t.get('expNow') or ''), t)
chk('E5 チケットの文字は英語だけ(ARRIVED / YOU CAN DEPART / NOW)', not JA.search(t.get('text', '')) and all(w in t.get('text', '') for w in ['ARRIVED', 'YOU CAN DEPART', 'NOW']), t.get('text'))
# 日付の言葉(today / tomorrow / yesterday)は、その都市の日付で
cls = t.get('cls') or {}
tz = ZoneInfo('Africa/Nairobi'); nowd = datetime.datetime.now(tz).date()
def word(delta_h):
    dd = (datetime.datetime.now(tz) + datetime.timedelta(hours=delta_h)).date()
    return {0: 'today', 1: 'tomorrow', -1: 'yesterday'}.get((dd - nowd).days, '')
dep_w = word(5 + 17 / 60); arr_w = word(5 + 17 / 60 - 24)
chk('E6 出発できる日の言葉(%s)・着いた日の言葉(%s)がつく' % (dep_w, arr_w), cls.get('sr-tk-d', '').endswith(dep_w) and cls.get('sr-tk-a', '').endswith(arr_w), cls)
trip = open(os.path.join(SRC, 'trip.js'), encoding='utf-8').read()
def fs(sel):
    m = re.search(re.escape(sel) + r'\{[^}]*?font-size:([^;}]+)', trip)
    v = m.group(1) if m else ''; n = re.findall(r'(\d+(?:\.\d+)?)px', v)
    return min(float(x) for x in n) if n else 0, v
dt, dtv = fs('.sr-tk-dt'); nw, nwv = fs('.sr-tk-n'); aa, aav = fs('.sr-tk-a')
chk('E7 出発できる時刻の字は いちばん大きい(最小でも 28px 以上): %s' % dtv, dt >= 28 and dt > aa > nw, (dtv, aav, nwv))
chk('E8 いまの時刻の字は小さい(出発の字の半分以下): %s' % nwv, 0 < nw <= dt / 2, (nwv, dtv))
chk('E9 210 の大きな時計(いまの時刻を大きく出す .sr-clock)はもう使わない', '.sr-clock' not in trip and "'sr-clock'" not in trip)
world = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
chk('E10 世界マップのゲートで断られたときも同じチケットを出す(noFlyToday → TRIP.gateTicket)', 'TRIP.gateTicket()' in world[world.index('function noFlyToday'):world.index('function openGate')] and 'gateTicket:gateTicket' in world)
chk('E11 生成ページ(全都市)に新しいチケットが入っている', all('ticket241:tk241' in open(os.path.join(ROOT, 'tour', p, 'index.html') if p != 'index' else TOUR, encoding='utf-8').read() for p in pages))

ng = [n for n, ok in R if not ok]
print('OK %d / %d' % (len(R) - len(ng), len(R)) if not ng else '失敗 %d %s' % (len(ng), ng))
sys.exit(1 if ng else 0)
