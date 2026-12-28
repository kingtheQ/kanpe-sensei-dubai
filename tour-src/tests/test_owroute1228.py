# -*- coding: utf-8 -*-
"""2026-12-28 owroute1228(恒常テスト・ブラウザ不要): キング「ワンワールドを、既存の遊べる町へつなぎ直して、短い旅の先まで遊べる形にしてください。」
  A 道順: oneworld の14区間・遊べる町10・乗り継ぎだけの空港。全部の区間に、直行便を公式のページで確かめた記録(EVID)がある。券の決まり(区間の数・大陸ごとの数)の中
  B 遊べる町の数: 券の画面に出る数の元(区間×場面のある町)が10。スターは15のまま。窓口が数える大陸は、道順の大陸と同じ
  C 「次の町」の案内: 両方の券で、町ごとに、行かない町・もう1つの券だけの町の名前が、台詞・場所の札・見出しに1つも出ない(わけのある言葉は PASS に書く)。次の町の名前は必ず出る
  D 着いた町で、スターと同じ場面・単語カードがそのまま使える(場面の数・単語が同じ。言いかえた行の形も同じ)
  E スター券: 区間・表・台詞・札が1文字も変わっていない
  通しで1周する・24時間・鍵・前からの記録は test_owstay1224.py と test_mapkey1224.py。画面は test_owlap1224_ui.py
  実行: python3 -I -B tour-src/tests/test_owroute1228.py(先に python3 -B tour-src/build.py)。OWROUTE_TABLE=<ファイル> で、照合表(Markdown)を書き出す"""
import hashlib, json, os, re, subprocess, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import ow1224_data, window_data
fails = []; n = [0]
def ok(c, m, info=''):
    n[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:700]), flush=True)
    if not c: fails.append(m)
r = subprocess.run(['node', os.path.join(HERE, 'owroute1228_harness.js'), ROOT], capture_output=True, text=True, timeout=300)
if r.returncode: raise SystemExit('node の実行に失敗: ' + r.stderr[-900:])
O = json.loads(r.stdout); TR = O['trip']; LEGS, IMPL, AIRP, DLG = TR['LEGS'], TR['IMPL'], TR['AIRP'], O['dlg']

# ---- A 道順 ----
ROUTE = 'HND DOH NBO DOH HEL RVN HEL LON JFK HNL SYD SIN KUL BKK HND'.split()
ok([LEGS['ow'][0][0]] + [l[1] for l in LEGS['ow']] == ROUTE and all(a[1] == b[0] for a, b in zip(LEGS['ow'], LEGS['ow'][1:])), 'A1 oneworld は14区間: ' + '→'.join(AIRP[c]['n'] for c in ROUTE), LEGS['ow'])
# 直行便を確かめた公式のページ(確認日 2026-12-28。詳しい文と公開日は報告書 owroute1228)。区間を足す・変えるときは、確かめてからここに足す
EVID = {
    ('HND', 'DOH'): 'https://www.qatarairways.com/press-releases/en-WW/265574-qatar-airways-expands-global-network-with-return-to-helsinki-and-tokyo-haneda/',
    ('DOH', 'NBO'): 'https://www.qatarairways.com/en-us/destinations/flights-to-nairobi/from-doha.html',
    ('NBO', 'DOH'): 'https://www.qatarairways.com/en/destinations/flights-to-doha/from-nairobi.html',
    ('DOH', 'HEL'): 'https://www.qatarairways.com/press-releases/en-WW/265574-qatar-airways-expands-global-network-with-return-to-helsinki-and-tokyo-haneda/',
    ('HEL', 'RVN'): 'https://www.finavia.fi/en/newsroom/2026/route-listing-where-can-you-fly-finavia-airports-during-winter-season-2026-2027',
    ('RVN', 'HEL'): 'https://www.visitrovaniemi.fi/plan/getting-here/flights-to-rovaniemi/',
    ('HEL', 'LON'): 'https://www.finnair.com/en/destinations/europe/united-kingdom/london',
    ('LON', 'JFK'): 'https://www.britishairways.com/content/information/partners-and-alliances/our-transatlantic-joint-business',
    ('JFK', 'HNL'): 'https://www.alaskaair.com/status/829/2026-12-28',
    ('HNL', 'SYD'): 'https://www.qantas.com/en-au/where-we-fly/international-flight-routes',
    ('SYD', 'SIN'): 'https://www.qantas.com/en-au/where-we-fly/international-flight-routes',
    ('SIN', 'KUL'): 'https://www.malaysiaairlines.com/sg/en/plan-trip/destinations/flights-to-malaysia/flights-from-singapore-to-kuala-lumpur.html',
    ('KUL', 'BKK'): 'https://www.malaysiaairlines.com/my/en/plan-trip/destinations/flights-to-thailand/flights-from-kuala-lumpur-to-bangkok.html',
    ('BKK', 'HND'): 'https://press.jal.co.jp/en/items/uploads/_JAL%20Group%20Announces%20FY2026%20Winter%20Schedule%20on%20International%20and%20Domestic%20Network.pdf'}
pairs = [(l[0], l[1]) for l in LEGS['ow']]
ok(set(pairs) == set(EVID) and all(u.startswith('https://') for u in EVID.values()), 'A2 全部の区間(%d)に、直行便を確かめた公式のページがある' % len(pairs), set(pairs) ^ set(EVID))
MEMBER = {'Qatar Airways', 'Finnair', 'British Airways', 'Hawaiian Airlines', 'Qantas', 'Malaysia Airlines', 'Japan Airlines'}
ok({l[2] for l in LEGS['ow']} == MEMBER and not any(len(l) > 4 and l[4] for l in LEGS['ow']), 'A3 どの区間も oneworld の会社・別切符なし', {l[2] for l in LEGS['ow']} ^ MEMBER)
# 券の決まり(oneworld Explorer 2026-02-27 版): 3〜16区間、大陸の中の区間は アジア4・欧州中東4・アフリカ4・北米6・南西太平洋4 まで
CONT = {'HND': 'アジア', 'SIN': 'アジア', 'KUL': 'アジア', 'BKK': 'アジア', 'DOH': '欧州・中東', 'HEL': '欧州・中東', 'RVN': '欧州・中東', 'LON': '欧州・中東', 'NBO': 'アフリカ', 'JFK': '北米', 'HNL': '北米', 'SYD': '南西太平洋'}
CAP = {'アジア': 4, '欧州・中東': 4, 'アフリカ': 4, '北米': 6, '南西太平洋': 4}; within = {k: sum(1 for a, b in pairs if CONT[a] == CONT[b] == k) for k in CAP}
ok(3 <= len(pairs) <= 16 and all(within[k] <= CAP[k] for k in CAP), 'A4 券の決まりの中: %d区間(上限16)・大陸の中の区間 %s' % (len(pairs), within), within)
CHINA = [AIRP[c]['n'] for c in dict.fromkeys(ROUTE) if c not in IMPL]
ok(CHINA == ['ヘルシンキ', 'クアラルンプール'], 'A5 場面のない空港は、通り過ぎるだけの2つ', CHINA)

# ---- B 遊べる町の数 ----
TOWN = {tk: [c for c in dict.fromkeys(['HND'] + [l[1] for l in LEGS[tk]]) if c in IMPL] for tk in LEGS}
ok(len(TOWN['ow']) == 10 and len(TOWN['star']) == 15 and set(TOWN['ow']) <= set(TOWN['star']), 'B1 遊べる町: oneworld 10(%s)・スター 15' % '・'.join(AIRP[c]['n'] for c in TOWN['ow']), TOWN)
say = json.dumps(DLG['ow']['NBO']['D']['win_route_ow'], ensure_ascii=False).replace('*', '')
CW = {'アジア': 'アジア', '欧州・中東': 'ヨーロッパ', 'アフリカ': 'アフリカ', '北米': 'ハワイのある北アメリカ', '南西太平洋': 'オーストラリア', '南米': '南アメリカ|南米'}
ok({k for k, w in CW.items() if re.search(w, say)} == set(CONT.values()) and 'Five continents' in say and window_data.PRICE['ow5'][2] == 'Five', 'B2 窓口が数える大陸(5つ)は、道順の大陸と同じ・値段の区分も5大陸のまま', say)

# ---- C 次の町の案内 ----
NAME = {'HND': r'Tokyo|Haneda|Japan\b|羽田|東京|日本', 'NBO': 'Nairobi|Kenya|ナイロビ|ケニア', 'DOH': 'Doha|Qatar(?! Air)|ドーハ|カタール(?!航空)', 'RVN': 'Rovaniemi|Lapland|Finland|ロヴァニエミ|ラップランド|フィンランド', 'HEL': 'Helsinki|ヘルシンキ',
        'ATH': 'Athens|Greece|アテネ|ギリシャ', 'FCO': r'Rome\b|Italy|ローマ|イタリア', 'ZRH': 'Zurich|Switzerland|チューリッヒ|スイス', 'FRA': 'Frankfurt|Germany|フランクフルト|ドイツ', 'BRU': 'Brussels|Eurostar|ブリュッセル|ユーロスター', 'LON': 'London|England|Heathrow|ロンドン|イギリス|ヒースロー',
        'LIS': 'Lisbon|Portugal|リスボン|ポルトガル', 'JFK': 'New York|ニューヨーク', 'HNL': 'Honolulu|Hawaii|ホノルル|ハワイ', 'AKL': 'Auckland|New Zealand|オークランド|ニュージーランド', 'SYD': 'Sydney|Australia|シドニー|オーストラリア', 'SIN': 'Singapore|シンガポール',
        'KUL': 'Kuala Lumpur|Malaysia|クアラルンプール|マレーシア', 'BKK': 'Bangkok|Thailand|バンコク|タイへ|(?<!ネク)タイの', 'IST': 'Istanbul|イスタンブール', 'MAD': 'Madrid|Spain|マドリード|スペイン', 'LIM': r'Lima\b|Peru|Cusco|Machu|ペルー|クスコ|マチュピチュ', 'MIA': 'Miami|マイアミ', 'DFW': 'Dallas|ダラス'}
# 行かない町の名前が出てもよい台詞と、そのわけ(行き先の話ではない)
PASS = {('bkk_x_marble', 'FCO'): '大理石の産地', ('hnl_malasada', 'LIS'): '揚げパンの生まれた国', ('sin_x_mrt_ride', 'KUL'): 'となりの国の話', ('syd_dep_exit1', 'BKK'): '次の次の町(両方の券で同じ順番)',
        ('fr_lis_event', 'LIS'): 'リスボンで友達になった人だけ', ('fr_fra_event', 'FRA'): 'フランクフルトで友達になった人だけ',
        ('doh_dep_gate', 'HEL'): 'スターでも前から「ヘルシンキ行きのゲート」と言う(ドーハからロヴァニエミへは、ほんとうにヘルシンキで乗り継ぐ)', ('tip:dgate', 'HEL'): 'スターでも前から', ('doh_dep_plane', 'HEL'): 'スターでも前から「ヘルシンキ行きのゲート」と言う(ドーハからロヴァニエミへは、ほんとうにヘルシンキで乗り継ぐ)', ('head:dep', 'HEL'): 'スターでも前から「ヘルシンキ行きのゲート」と言う(ドーハからロヴァニエミへは、ほんとうにヘルシンキで乗り継ぐ)'}
OTHER = re.compile(r'^(win_|sage_|ticket_)|_sch_')    # 券を選ぶ前の場面・英会話教室の先生の出身地
def words(x):
    if isinstance(x, dict):
        for k, y in x.items():
            if not isinstance(y, str) or k in ('n', 'y', 'jp', 'intro', 'fin', 'fj', 'card', 'en'): yield from words(y)
    elif isinstance(x, list):
        for y in x: yield from words(y)
    elif isinstance(x, str): yield x.replace('*', '')
def around(tk, c):
    """(これまでに行った町, 乗り継ぎ, 次の町)"""
    L = ['HND'] + [l[1] for l in LEGS[tk]]; i = len(L) - 1 - L[::-1].index(c); past = {x for x in L[:i + 1] if x in IMPL}; j = i + 1; via = []
    while L[j] not in IMPL: via.append(L[j]); j += 1
    k = i - 1; frm = []
    while L[k] not in IMPL: frm.insert(0, L[k]); k -= 1
    return past, via, L[j], L[k], frm
table = []
for tk in ('star', 'ow'):
    for c in TOWN[tk][1:]:
        P = DLG[tk][c]; past, via, nx, frm, fvia = around(tk, c); can = past | {c, nx, 'HND'} | set(via) | ({'BRU'} if tk == 'star' and c in ('FRA', 'LON') else set())
        bad = []; hit = set(); lines = []
        src = [(v, t) for v, d in P['D'].items() if not OTHER.search(v) and not (c == 'NBO' and re.search(r'_(star|ow)$', v)) for t in words(d)]
        src += [('tip:' + i, t) for i, x in P['tip'].items() for t in x if i not in ('checkin', 'souvenir', 'lounge', 'immig0', 'bus', 'gate')] + [('head:' + m, t) for m, t in P['head'].items()]
        for v, t in src:
            for k, rx in NAME.items():
                if not re.search(rx, t): continue
                if k == nx and v != 'x' and t not in lines and re.search('[A-Za-z]{3}', t): lines.append(t)
                if k == nx: hit.add(v)
                if k not in can and (v, k) not in PASS: bad.append((v, k, t[:60]))
        ok(not bad, 'C1 %s %s: 行かない町・ちがう券だけの町の名前が出ない(台詞と札 %d)' % (tk, AIRP[c]['n'], len(src)), bad[:6])
        table.append((tk, c, frm, fvia, via, nx, lines))
        if c != 'RVN': ok(hit, 'C2 %s %s: 次の町(%s)の名前を言う' % (tk, AIRP[c]['n'], AIRP[nx]['n']))   # ロヴァニエミは、どちらの券でも「南へ・次の町へ」とだけ言う
ow = {c: x for c, x in DLG['ow'].items() if x['changed']}
ok({c: sorted(x['changed']) for c, x in ow.items()} == {'LON': sorted(ow1224_data.OWDLG['london']), 'JFK': sorted(ow1224_data.OWDLG['newyork']), 'HNL': sorted(ow1224_data.OWDLG['honolulu']), 'SIN': sorted(ow1224_data.OWDLG['singapore'])}, 'C3 言いかえは、書いた場面にぜんぶ効いている(効かずに残った言いかえが無い)', {c: x['changed'] for c, x in ow.items()})
L = json.dumps({v: DLG['ow']['LON']['D'][v] for v in ow1224_data.OWDLG['london']}, ensure_ascii=False).replace('*', '')
ok('Terminal Five' in L and 'British Airways' in L and 'Terminal Two' not in L and '第2ターミナル' not in L and 'TAP' not in L, 'C4 oneworld のロンドンは、第5ターミナルからブリティッシュ・エアウェイズ')
ok('ヒースロー第5ターミナルからニューヨークへ' in DLG['ow']['LON']['head']['dep'] and DLG['ow']['LON']['tip']['udboard'] == ['ヒースロー第5ターミナルの出発案内', 'ニューヨーク行きを案内板で確かめる'] and DLG['ow']['HNL']['tip']['hnboard'][1] == 'シドニー行きのゲートを探す' and DLG['ow']['SIN']['tip']['sgboard'][1] == 'クアラルンプール行きのゲートを探す', 'C5 地図の札と見出しも、oneworld の行き先')

PG = open(os.path.join(ROOT, 'tour', 'london', 'index.html'), encoding='utf-8').read(); FX = 'ART.londboard.dep.fx=[]'
ok(PG.count(FX) == 1 and re.search(r"if\(OW1224\.on\|\|TRIP\.state\(\)\.tk!=='ow'\)return false;[^\n]*" + re.escape(FX), PG) and 'london-departure-board-strip.png' in PG, 'C6 ロンドンの「LISBON」が光る案内板の札は、oneworld のときだけ重ねない(スターは今までどおり)')

# ---- D 場面・会話・単語カード ----
for c in TOWN['ow'][1:]:
    a, b = DLG['star'][c]['D'], DLG['ow'][c]['D']; shape = lambda d: [(sorted(l), [sorted(o) for o in l.get('opts') or []]) for l in d['lines']]
    ok(list(a) == list(b) and all(a[v].get('words') == b[v].get('words') and a[v]['bg'] == b[v]['bg'] and a[v].get('sp') == b[v].get('sp') and shape(a[v]) == shape(b[v]) for v in a), 'D1 %s: スターと同じ %d 場面・同じ単語カード・同じ絵と話し手・同じ往復の数' % (AIRP[c]['n'], len(a)))
en = [(v, i, k, x[k] if k in ('n', 'y') else x[k]['y']) for _, v, i, x in ow1224_data.rows() for k in x if k in ('n', 'y', 'o0', 'o1')]
ok(all(re.fullmatch(r"[A-Za-z .,!?'’*-]+", t) for *_, t in en) and all(len(t.split()) <= 18 for _, _, k, t in en if k != 'n') and all(('jp' in x) for _, _, _, x in ow1224_data.rows() if 'n' in x or 'y' in x), 'D2 言いかえた英文(%d)は英字だけ・キングの文は短い・日本語の訳がある' % len(en), [e for e in en if not re.fullmatch(r"[A-Za-z .,!?'’*-]+", e[3])])

# ---- E スター券 ----
sha = lambda x: hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]
got = (sha(LEGS['star']), sha(TR['ROWS']['star']))
STAR = ('0370aff36a380493', '13376ae143b4add1')   # つなぎ直す前の main dbbb0640 の値
ok(got == STAR, 'E1 スター券の区間(16)と表(31行)は、つなぎ直す前と同じ', got)
ok(all(x['changed'] == [] and x['on'] in (None, 0) for x in DLG['star'].values()), 'E2 スター券では、台詞が1つも言いかわらない(14都市)')

if os.environ.get('OWROUTE_TABLE'):
    J = lambda c: AIRP[c]['n']; out = ['| 町 | 券 | 前の町(乗り継ぎ) | 次の町(乗り継ぎ) | 次の町を言う台詞の例 |', '|---|---|---|---|---|']
    T = {(tk, c): x for tk, c, *x in table}
    for c in TOWN['ow'][1:]:
        for tk in ('star', 'ow'):
            frm, fvia, via, nx, lines = T[(tk, c)]; pick = [t for t in lines if len(t) < 95][:2]
            out.append('| %s | %s | %s | %s | %s |' % (J(c), {'star': 'スター', 'ow': 'ワンワールド'}[tk], J(frm) + ('(' + '・'.join(map(J, fvia)) + ')' if fvia else ''), J(nx) + ('(' + '・'.join(map(J, via)) + ')' if via else ''), ' / '.join(pick) or '行き先の名前は言わない(South, to our next city)'))
    open(os.environ['OWROUTE_TABLE'], 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('\n%d 項目 / NG %d' % (n[0], len(fails)))
if fails: print('NG: ' + ' | '.join(fails)); sys.exit(1)
print('ALL OK')
