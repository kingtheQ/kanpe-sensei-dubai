# -*- coding: utf-8 -*-
"""タスク231(恒常テスト・ブラウザ不要): マップの音楽は全都市同じメロディ。都市ごとに楽器だけ変える。
  キングの依頼 2026-12-14:
   「マップの音楽は全都市同じメロディで、都市ごとに楽器だけ変えてください。羽田とナイロビが同じに聞こえないようにしてください。
     恒常テストも足してください。」
  これまで: 都市ごとにメロディが別(8音のくり返し)で、楽器はどこも同じつま弾きの音(pluck)。羽田の地図はナイロビの音(K.nbo)をそのまま使っていた。
  いま: メロディ・低音・打楽器の位置・速さは mapmusic231_data.py に1つだけ。都市ごとに変えるのは楽器(メロディ・低音・打楽器の音色)だけ。
  D データ: 1つのメロディ(64歩)・15都市・メロディの楽器はみな違う・羽田とナイロビは3つとも違う
  S ページ: 全14ページに同じデータ(同じメロディ)が1回ずつ。地図のタブ(MODES の snd)はその都市の楽器。羽田は hnd、ナイロビは nbo
  R 鳴らしてみる(作り物の Web Audio・tests/mapmusic231_harness.js): 昼と夜で、
     どの都市もメロディの高さと長さの並び・低音・打楽器の位置・1歩の秒数が同じ / 音色(発振器の形と倍音)は15都市みな違う
  耳で聞いた感じ(その都市らしく聞こえるか・音量のつりあい)は実機で確認する(ここでは確かめられない)。
  タスク1218(2026-12-18): キングがチェックリストでOKした都市は、国ごとのオリジナル曲(mm1218K)に入れかえた。
   その都市は S で mm1218K を確かめ、R(鳴らしてみる)はまだ入れかえていない都市だけで見る(入れかえた都市は test_mapmusic1218_install.py)。
  実行: python3 -I -B tour-src/tests/test_task231.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import mapmusic231_data as MM
import mapmusic1218_data as MM18
INST = set(c for c in MM.CITY if MM18.track_of(c) in MM18.INSTALLED)   # タスク1218で曲を入れかえた都市
REST_ALL = [c for c in MM.CITY if c not in INST]
REST_KEYS = dict((pg, dict((k, c) for k, c in km.items() if c not in INST)) for pg, km in MM.PAGE_KEYS.items())
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()

# ---- D データ ----
ok(sum(n for _, n in MM.MEL) == 64 and sum(n for _, n in MM.BASS) == 64, 'D メロディと低音はどちらも 64歩(8小節)')
ok(all(m == -1 or 60 <= m <= 79 for m, _ in MM.MEL), 'D メロディの高さは中くらいの音域(地図で聞きやすい)')
ok(not any('mel' in c or 'bpm' in c or 'bass_notes' in c for c in MM.CITIES), 'D 都市の表にメロディ・速さを持たない(楽器だけ)')
keys = [c['key'] for c in MM.CITIES]
want = ['hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'hon', 'syd', 'sin', 'nyc', 'lis', 'lon', 'bkk']
ok(sorted(keys) == sorted(want), 'D 15都市(羽田・ナイロビ・ドーハ … バンコク)', keys)
ok(len(set(c['lead'] for c in MM.CITIES)) == 15, 'D メロディの楽器は15都市みな違う', [c['lead'] for c in MM.CITIES])
ok(len(set((c['lead'], c['bass'], c['perc']) for c in MM.CITIES)) == 15, 'D 楽器の組み合わせは15都市みな違う')
H, N = MM.CITY['hnd'], MM.CITY['nbo']
ok(H['lead'] != N['lead'] and H['bass'] != N['bass'] and H['perc'] != N['perc'], 'D 羽田とナイロビはメロディ・低音・打楽器の楽器が3つとも違う', (H, N))
ok(all(c['name'] and c['why'] for c in MM.CITIES), 'D 都市ごとに楽器の説明(報告書の一覧)がある')
JS = read('tour-src/mapmusic231.js')
for part, tbl in (('lead', 'MM231L'), ('bass', 'MM231B'), ('perc', 'MM231P')):
    names = set(re.findall(r'^ (\w+):function', JS.split('var %s={' % tbl)[1].split('\n};')[0], re.M))
    ok(set(c[part] for c in MM.CITIES) <= names, 'D %s の楽器はすべて mapmusic231.js に作ってある' % part, set(c[part] for c in MM.CITIES) - names)
ok(not re.search(r'\.(mp3|ogg|wav|m4a)\b|fetch\(|https?://', JS), 'D 音声ファイル・外部の音源を使わない(コードで鳴らす)')

# ---- S ページ ----
DATA = json.dumps(MM.data(), separators=(',', ':'), sort_keys=True)
TAB = re.compile(r"(\w+):\{p:PLACES_\w+,b:'[^']*',h:'[^']*',snd:'(\w+)'\}")
seen_city = set()
for page, km in MM.PAGE_KEYS.items():
    t = read(page)
    ok(t.count('mm231D.d=' + DATA + ')') == 1, 'S %s 同じメロディのデータが1回だけ入っている' % page, t.count('mm231D.d='))
    for snd, city in km.items():
        if city in INST: ok(("K.%s=mm1218K('%s'," % (snd, city)) in t and ("K.%s=mm231K(" % snd) not in t, 'S %s K.%s は %s のオリジナル曲(mm1218K、タスク1218)' % (page, snd, city))
        else: ok(("K.%s=mm231K('%s');" % (snd, city)) in t, 'S %s K.%s は %s の楽器(mm231K)' % (page, snd, city))
        ok(('K.%s={bpm' % snd) not in t, 'S %s K.%s に都市だけのメロディ(古い定義)が残っていない' % (page, snd))
        seen_city.add(city)
    mi = t.rfind('MODES={'); tabs = dict(TAB.findall(t[mi:t.find('};', mi) + 2]))
    for tab, snd in tabs.items():
        if tab in ('sage', 'camp'): continue   # 賢者の広間(都市ではない)と、出さない合宿のタブ
        ok(snd in km, 'S %s 地図のタブ %s の音(%s)はこの都市の楽器' % (page, tab, snd), km)
    if page == 'tour/index.html':
        ok(tabs.get('hdep') == 'hnd' and tabs.get('hret') == 'hnd', 'S 羽田の出発・帰りの地図は羽田の楽器(hnd)', tabs)
        ok(all(tabs.get(x) == 'nbo' for x in ('arr', 'stay', 'air', 'dep', 'eikai')), 'S ナイロビの地図(到着・滞在・空港・出発・英会話カフェ)はナイロビの楽器(nbo)', tabs)
        ok(tabs.get('sage') == 'sage', 'S 賢者の広間の音は今までどおり(都市ではない)', tabs.get('sage'))
    if page == 'tour/rovaniemi/index.html':
        ok('K.rvn={bpm' in t and "Snd.go('rvn')" in t, 'S オーロラの場面の静かな音(K.rvn)はそのまま残る')
        ok(set(tabs.values()) == {'rvnmap'}, 'S ロヴァニエミの地図は rvnmap(ロヴァニエミの楽器)', tabs)
ok(seen_city == set(want), 'S 15都市すべてがどこかのページの地図で鳴る', set(want) - seen_city)

# ---- R 鳴らしてみる ----
r = subprocess.run(['node', os.path.join(HERE, 'mapmusic231_harness.js'), ROOT, json.dumps(REST_KEYS)], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'R0 ページの音の部品を node で動かせた', r.stderr[-600:])
D = json.loads(r.stdout.strip().splitlines()[-1]) if r.returncode == 0 else {'pages': {}}
def seq(rec, part, cut=64):
    out, s0 = [], None
    for c, p, m, q, n, v in rec:
        if p != part: continue
        out.append((q, m, n))
    # 1回目の64歩だけ(始まりは q=0)
    i = next((k for k, x in enumerate(out) if x[0] == 0), 0); out = out[i:]
    j = next((k for k, x in enumerate(out) if k > 0 and x[0] == 0), len(out))
    return out[:j]
def want_seq(sq):
    out, s = [], 0
    for m, n in sq:
        if m >= 0: out.append((s, m, n))
        s += n
    return out
MEL_W, BASS_W = want_seq(MM.MEL), want_seq(MM.BASS)
PERC_W = [(b * 8 + s, w) for b in range(8) for s, w in MM.PERC]
sig = {}; step = {}
for page, km in REST_KEYS.items():
    P = D['pages'].get(page, {'errs': ['なし'], 'keys': {}})
    ok(not P['errs'], 'R %s 鳴らしてもエラーなし' % page, P['errs'])
    for snd, city in km.items():
        c = MM.CITY[city]
        for night in (False, True):
            K = P['keys'].get(snd + ('@night' if night else ''))
            tag = '%s %s(%s)%s' % (page.split('/')[-2] if page != 'tour/index.html' else 'tour', snd, c['name'], ' 夜' if night else '')
            if not K: ok(False, 'R %s 記録がとれた' % tag); continue
            rec = K['rec']
            ok(seq(rec, 'mel') == MEL_W, 'R %s メロディの高さと長さの並びが全都市共通のもの' % tag, seq(rec, 'mel')[:6])
            ok(seq(rec, 'bass') == BASS_W, 'R %s 低音が全都市共通のもの' % tag)
            pc = [(q, m) for (q, m, n) in seq(rec, 'perc')]
            ok(pc == (PERC_W if c['perc'] != 'none' else []), 'R %s 打楽器の位置が全都市共通(打楽器のない都市は鳴らさない)' % tag, pc[:4])
            ok({x[5] for x in rec if x[1] == 'mel'} == {c['lead']} and {x[5] for x in rec if x[1] == 'bass'} == {c['bass']}, 'R %s 鳴っている楽器は %s / %s' % (tag, c['lead'], c['bass']))
            step.setdefault(night, set()).add(K['stepSec'])
            if not night: sig[city] = tuple(K.get('sig') or [])
ok(not REST_ALL or (step.get(False) == {round(60 / MM.BPM_DAY / 2, 4)} and step.get(True) == {round(60 / MM.BPM_NIGHT / 2, 4)}), 'R 速さ(1歩の秒数)は全都市同じ(昼・夜)' + ('' if REST_ALL else '(全都市タスク1218の曲になったので対象なし)'), step)
NREST = 15 - len(INST)
ok(len(sig) == NREST and all(sig.values()), 'R まだ入れかえていない%d都市の音色' % NREST + '(メロディだけが鳴る歩の、発振器の形と倍音)をとれた', sorted(sig))
ok(len(set(sig.values())) == NREST, 'R 音色はみな違う', [k for k in sig if list(sig.values()).count(sig[k]) > 1])
ok('hnd' in INST or (sig.get('hnd') != sig.get('nbo') and sig.get('hnd') and sig.get('nbo')), 'R 羽田とナイロビの音色は違う(羽田はタスク1218の曲なら別物)', (sig.get('hnd'), sig.get('nbo')))

print(('OK %d' % count[0]) if not fails else ('NG %d / %d' % (len(fails), count[0])))
sys.exit(1 if fails else 0)
