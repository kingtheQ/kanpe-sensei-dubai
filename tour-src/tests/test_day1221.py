# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・ブラウザ不要): 本番モードの DAY は、現実の日付が変わったときだけ進む。
  キング実機 2026-12-21 20:41〜20:52「本番モードで同じ日に遊んでいるのに DAY 4→5→6 と進む」。
  決まり: 現実の1日＝ゲームの1日。いる都市の時計で区切る。1都市は最低24時間・最大2日。開かなかった日は数えない。羽田→ナイロビは同じ日の例外。
  原因: 夜の1枚を閉じたあと、朝の1枚の前(夢・手紙の途中など)でアプリを閉じ、次の日付で開くと、朝の1枚で DAY が1つ進むのに、
        日の区切りの起点(c.ld)が前の日付のままだった。次の場面のあとすぐ「The day is over」が出て、同じ日に DAY がもう1つ進んだ。
  直し: 朝の1枚を開いた日を日の区切りの起点にする。DAY を始めた日付(dd)を持ち、同じ日付なら DAY を足さない(朝の1枚・着いた時)。
  A 新しく始めて羽田→ナイロビ(同じ日)→次の日→出発の日→ドーハ(同じ日): 同じ日の場面・開き直しでは DAY は変わらない
  B 開かなかった日は数えない(4日あけて開いても1つだけ)
  C 原因の再現: 夜のあと朝の前に閉じ、次の日付で開く → DAY は1つだけ進み、同じ日に The day is over は出ない
  D dd の無い古い記録(本番セーブ)も壊れない
  実行: python3 -I -B tour-src/tests/test_day1221.py(先に python3 -B tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f: return f.read()

# ---- S 作りの約束 ----
T = read('tour-src/trip.js')
ok('dayUp1221' in T and 'function dd1221' in T, 'S1 DAY を進める道具(dayUp1221・dd1221)がある')
sm = re.search(r'function stayMorning\(cb\)\{[\s\S]*?\n function stayNext', T).group(0)
ok('dayUp1221(c.code)' in sm and 'c.ld=cityYmd(c.code,now210())' in sm and 's.day++' not in sm, 'S2 滞在の朝の1枚は、同じ日付なら DAY を足さず、日の区切りの起点を朝を開いた日にする')
sl = re.search(r'function stayLand\(code\)\{[\s\S]*?\n function reqList', T).group(0)
ok('s.day++' not in sl and sl.count('dayUp1221(code)') == 2, 'S3 着いた時の DAY の足し算も、同じ日付なら足さない(羽田に帰り着いた時も)')
ok("if(/^\\d{4}-\\d\\d-\\d\\d$/.test(r.dd||''))s.dd=r.dd" in T, 'S4 保存を読み直しても dd が残る(clean)')

# ---- 生成ページを node で動かす ----
r = subprocess.run(['node', os.path.join(HERE, 'day1221_harness.js'), ROOT], capture_output=True, text=True, timeout=900)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
try: O = json.loads(r.stdout.strip().splitlines()[-1])
except Exception as e: O = {'fatal': 'JSON: ' + str(e) + r.stdout[-400:]}
ok('fatal' not in O, 'H1 途中で止まらない', O.get('fatal', ''))
if 'fatal' not in O:
    def S(k): return {s['tag']: s for s in O[k]['snaps']}
    a = S('A')
    ok(a['ticket']['day'] == 1 and a['hnd_done']['day'] == 1, 'A1 羽田: 券を買ってから機内まで DAY 1', [a['ticket']['day'], a['hnd_done']['day']])
    ok(a['nbo_open']['day'] == 2, 'A2 羽田→ナイロビは同じ日の例外: ナイロビの朝の1枚は旅の表どおり DAY 2', a['nbo_open']['day'])
    ok(a['nbo_sameday_scenes']['day'] == 2 and a['nbo_reopen_x2']['day'] == 2, 'A3 同じ日にナイロビの場面を8つ進め、2回開き直しても DAY 2 のまま',
       [a['nbo_sameday_scenes']['day'], a['nbo_reopen_x2']['day']])
    ok(a['nbo_next_day_open']['day'] == 3 and a['nbo_next_day_more']['day'] == 3, 'A4 次の日付で開くと DAY 3(+1)。その日に場面を進め開き直しても DAY 3',
       [a['nbo_next_day_open']['day'], a['nbo_next_day_more']['day']])
    ok(a['nbo_dep_day_open']['day'] == 4 and a['nbo_dep_day_open']['c']['f'] == 1 and a['nbo_dep_scenes']['day'] == 4, 'A5 その次の日付は出発の日(最大2日)で DAY 4。出発の場面を進めても DAY 4',
       [a['nbo_dep_day_open'], a['nbo_dep_scenes']['day']])
    ok(O['A']['fly'] and a['doh_land_sameday']['here'] == 'DOH' and a['doh_land_sameday']['day'] == 4, 'A6 同じ日にドーハへ着いても DAY 4 のまま', a['doh_land_sameday'])
    ok(a['doh_sameday_scenes']['day'] == 4, 'A7 同じ日にドーハの到着と街の場面を9つ進めても DAY 4 のまま', a['doh_sameday_scenes']['day'])
    ok(all(s['overs'] == 0 and not s['errs'] for s in O['A']['snaps']), 'A8 場面のあとに The day is over が出ない・エラーなし', [(s['tag'], s['overs'], s['errs']) for s in O['A']['snaps'] if s['overs'] or s['errs']])
    b = S('B')
    ok(b['start']['day'] == 3 and b['after_4_days']['day'] == 4 and b['after_4_days_scenes']['day'] == 4, 'B1 4日あけて開いても DAY は1つだけ(3→4)。そのあと場面を進めても 4',
       [b['start']['day'], b['after_4_days']['day'], b['after_4_days_scenes']['day']])
    c = S('C')
    ok(c['open_next_date']['day'] == 5, 'C1 夜のあと朝の前に閉じ、次の日付で開く: DAY 4→5(1つだけ)', c['open_next_date']['day'])
    ok(c['scenes_same_date']['day'] == 5 and c['scenes_same_date']['overs'] == 0, 'C2 その日に場面を5つ進めても The day is over は出ず DAY 5 のまま(直す前は 5→6)', c['scenes_same_date'])
    ok(c['reopen_same_date']['day'] == 5, 'C3 同じ日に開き直しても DAY 5', c['reopen_same_date']['day'])
    d = S('D')
    ok(d['old_save_open']['day'] == 5 and d['old_save_scenes']['day'] == 5 and not d['old_save_open']['errs'], 'D1 dd の無い古い本番セーブ: 開いて場面を進めても同じ日は DAY 5 のまま・エラーなし',
       [d['old_save_open']['day'], d['old_save_scenes']['day']])
    ok(d['old_save_next_date']['day'] == 6 and d['old_save_next_date']['dd'] and d['old_save_next_date_scenes']['day'] == 6, 'D2 古い本番セーブも次の日付で DAY 6(+1)・そこから dd を持つ',
       [d['old_save_next_date'], d['old_save_next_date_scenes']['day']])
print('\n%d 項目中 %d 失敗' % (count[0], len(fails)))
sys.exit(1 if fails else 0)
