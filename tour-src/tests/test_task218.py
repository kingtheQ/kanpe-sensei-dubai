# -*- coding: utf-8 -*-
"""タスク218(恒常テスト・ブラウザ不要): ナイロビのホテルまわりの聞くだけの5場面は、全員の台詞が文字だけ(音なし)。
  キング決定 2026-12-14(範囲の訂正):「キングの台詞が文字だけなのはナイロビのホテルまわり5場面＋エンディングだけ。
  部屋、プール、閉まってるバー、バー、歌のあと。部屋以外も『キングだけ黙って、相手だけ声が出る』形は同じ。5場面揃えて文字だけにして」
  5場面(song.js の QUIET218): nbo_room(部屋) / nbo_pool1(静かなプール) / nbo_bar_q(閉まっているバー) / nbo_bar1(Balcony Bar) / nbo_song(歌のあと)
  時間帯にかかわらず、ルル・キング・歌手・バーテンダーのだれの台詞も声にしない。待ち時間はキングと同じ(タスク140の kingQuiet)。
  範囲外で変えないもの: 歌の前のルルの一言・歌手の呼びかけ・曲そのもの / エンディング / ほかの都市(ロヴァニエミの「Look.」など)。
  生成ページを node で動かして確かめる(tests/quiet218_harness.js。声の出口 sayVoiced / sayNative を記録係にする):
    Q1 5場面 × 朝・昼・夕・夜: 場面の台詞が1つも声にならない・全部が文字で順に出る・最後の台詞まで進む
    Q2 歌の前のルルの一言と歌手の呼びかけは今までどおり声になる(範囲外)
    Q3 song_data.py の聞くだけの場面は全部 QUIET218 に入っている(新しい場面を足したら決めなおしが要る)
    S  ソースと生成ページ(3つの台詞の流れが同じ判定を通る・ロヴァニエミとエンディングは変えていない)
  実機(スマホの音)は確認できない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task218.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

r = subprocess.run(['node', os.path.join(HERE, 'quiet218_harness.js'), ROOT], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'Q0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])
NB, DATA = D['nbo'], D['data']

def lines_of(sc, slot):
    """場面の台詞(時間帯の言い替えを当てたもの): [(w, en)]"""
    out = []
    for x in (sc.get('lines') or sc.get('after') or []):
        t = (x.get('tod') or {}).get(slot) or {}
        out.append((x['w'], t.get('en', x['en'])))
    return out
def all_en(sc):
    s = set()
    for x in (sc.get('lines') or sc.get('after') or []):
        s.add(x['en'])
        for t in (x.get('tod') or {}).values():
            if 'en' in t: s.add(t['en'])
    return s

SC = {'nbo_room': DATA['room'], 'nbo_song': DATA['song'], 'nbo_bar1': DATA['bar'], 'nbo_pool1': DATA['pool'], 'nbo_bar_q': DATA['barq']}
NAME = {'nbo_room': '部屋', 'nbo_song': '歌のあと', 'nbo_bar1': 'バー', 'nbo_pool1': 'プール', 'nbo_bar_q': '閉まっているバー'}
whos = set()
for sid in SC:
    for slot in 'mden':
        k = '%s@%s' % (sid, slot); R = NB[k]; sc = SC[sid]
        ok(not R['err'] and not R['errs'], 'Q0 %s(%s): 場面がエラーなしで動く' % (k, NAME[sid]), (R['err'], R['errs']))
        ok(R['isQuiet'] is True, 'Q1 %s: 文字だけの5場面と判定される' % k, R['isQuiet'])
        said = [x['text'] for x in R['spoken']]
        bad = [t for t in said if t in all_en(sc)]
        ok(not bad, 'Q1 %s: 場面の台詞が1つも声にならない(だれの台詞も)' % k, bad)
        L = lines_of(sc, slot); whos |= {w for w, _ in L}
        want = [en for _, en in L]; i = 0
        for t in R['shown']:
            if i < len(want) and t == want[i]: i += 1
        ok(i == len(want) and len(want) > 0, 'Q1 %s: 台詞が全部(%d行)文字で順に出て、最後まで進む' % (k, len(want)), (i, want, R['shown']))
        if sid == 'nbo_song':
            pre = [sc['notice']['en'], sc['call']['en']]
            ok(all(t in said for t in pre), 'Q2 %s: 歌の前のルルの一言と歌手の呼びかけは今までどおり声になる(範囲外)' % k, (pre, said))
ok({'lulu', 'king', 'singer', 'bartender'} <= whos, 'Q1 確かめた話し手にルル・キング・歌手・バーテンダーがそろっている', whos)

SONG = open(os.path.join(ROOT, 'tour-src', 'song.js'), encoding='utf-8').read()
m = re.search(r"var QUIET218=\{([^}]*)\};", SONG)
ok(m is not None, 'Q3 song.js に QUIET218(文字だけの5場面の一覧)がある')
if m:
    ids5 = set(re.findall(r'(\w+):1', m.group(1)))
    ok(ids5 == set(SC), 'Q3 QUIET218 はキングの挙げた5場面ちょうど', ids5)
    sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
    import song_data
    ids = {getattr(song_data, n)['id'] for n in dir(song_data) if n.endswith('_SCENE') and isinstance(getattr(song_data, n), dict)}
    ok(ids and ids <= ids5, 'Q3 song_data.py の聞くだけの場面(%d)は全部 QUIET218 に入っている' % len(ids), ids - ids5)

ok(SONG.count('if(quiet218(L.w,d.id)){spSay=false;kingQuiet(') == 3, 'S song.js: 3つの台詞の流れ(歌のあと・部屋・プール/バー)が同じ判定 quiet218 を通る')
ok('function quiet218(w,id){return w===\'king\'||scene218(id)}' in SONG, 'S song.js: キングはどこでも文字だけ(タスク140)・5場面は全員文字だけ')
T0 = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
ok('var QUIET218=' in T0 and T0.count('if(quiet218(L.w,d.id))') == 3, 'S 生成ページ tour/index.html に 218 が入っている')
AUR = open(os.path.join(ROOT, 'tour-src', 'aurora.js'), encoding='utf-8').read()
ok("say(LINE,.95,1.35,go,'lulu')" in AUR and '218' not in AUR, 'S ロヴァニエミの「Look.」は変えていない(範囲外)')
ok(not re.search(r'復習|測定', SONG[SONG.find('タスク218'):SONG.find('window.__quiet218')]), 'S 218 で画面に出る文字は足していない')

print('\nNG %d' % len(fails) if fails else '\nALL OK')
sys.exit(1 if fails else 0)
