# -*- coding: utf-8 -*-
"""2026-12-23(恒常テスト・ブラウザ不要): 本番テスト直しパックの決めごと5つ(キング「おすすめどおりで進める」)。
  1 水晶の日本語の録音の文とルルの合いの手は推し案(window_data.CRYS_JP_TEXT・CRYS_LU)。生成ページに入り、CRYS.JP が4行になる。
    水晶の場面は日本語の録音だけ・作り直しは3こまで(NMAX=3)は変えない。作り直しの説明も「日本語の5文」と言わない。
  2 各国の豆知識14件(conv_data.DREAM_TIP1221)。1つの国で1回、賢者の夢の最初に(賢者の英語＋日本語の字幕)。
    最初の夢(229)の夜と、水晶の夢の夜には出さない(聞いた記録もつけない)。ナイロビ・ドーハ・シンガポールのページを node で動かして見る。
  3 羽田→ナイロビは同じ日でも DAY 1→2(旅の表どおり・機内泊の扱い)。test_day1221.py の A2 を回して確かめる。
  4 水晶の場面の文言3つ(ルル「水晶に、キングの声をあずけるんだって。日本語で1回読むよ。」・見出し「水晶にあずける声(日本語)」・ボタン「これで決まり ▶」)。
  5 鉄道の区間(ローマ→チューリッヒ→フランクフルト→ロンドン)は線路が伸びるだけで、飛行機の絵は使わない(絵は描かない)。
  画面に出す文に「復習」「テスト」「測定」を入れない。
  実行: python3 -I -B tour-src/tests/test_decide1223.py(先に python3 -B tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
fails = []; cnt = [0]
def ok(c, m, info=''):
    cnt[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]), flush=True)
    if not c: fails.append(m)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
import window_data as WD, conv_data as CD
NG = ('復習', 'テスト', '測定')
# ---- 1 水晶の日本語の文 ----
JPT = ["知ってますか。", "英語では、同じ言葉でも、強く読む場所で意味が変わります。",
       "前に力を入れると『記録』、後ろに力を入れると『記録する』。", "強さの場所を聞くと、意味が見えてきますね。"]
LU = "誰かに教えてあげるみたいに、ゆっくり読んでね。（声はこのスマホの中だけに記録されます）"
ok(WD.CRYS_JP_TEXT == JPT, '1 水晶の日本語の録音の文は推し案(4行)', WD.CRYS_JP_TEXT)
ok(WD.CRYS_LU == LU, '1 ルルの合いの手は推し案', WD.CRYS_LU)
C = rd('tour-src/crystal.js'); P = rd('tour/index.html')
ok('var JPT=' + json.dumps(JPT, ensure_ascii=False) + ',LUT=' + json.dumps(LU, ensure_ascii=False) + ';' in P, '1 ナイロビの生成ページに確定の文と合いの手が入っている')
ok('var NMAX=3;' in C, '1 水晶の作り直しは3こまで(変えていない)')
ok("if(JPT&&JPT.length){['voice','flat'].forEach(function(k){REMK[k].say=REMK[k].say.replace('日本語の5文','日本語の文')})" in C, '1 作り直しの説明は「日本語の文」と言う(4行なので5文と言わない)')
ok(not any(w in ''.join(JPT) + LU for w in NG), '1 水晶の文に「復習」「テスト」「測定」が無い')
# ---- 4 水晶の場面の文言3つ(現行のまま) ----
for t, m in (('水晶に、キングの声をあずけるんだって。日本語で1回読むよ。', 'ルルの一言'), ('水晶にあずける声(日本語)', '見出し'), ('これで決まり ▶', 'ボタン')):
    ok(t in C and t in P, '4 水晶の場面の%s「%s」(現行のまま)' % (m, t))
ok('つぎは英語' not in C, '4 水晶の場面に英語の宣言へ進むボタンは無い(日本語の録音だけ)')
# ---- 2 豆知識14件 ----
CODES = ['NBO', 'DOH', 'RVN', 'ATH', 'FCO', 'ZRH', 'FRA', 'LON', 'LIS', 'JFK', 'HNL', 'SYD', 'SIN', 'BKK']
T = CD.DREAM_TIP1221
ok(sorted(T) == sorted(CODES), '2 豆知識は14の国(ナイロビ〜バンコク)', sorted(T))
shape = all(isinstance(T[c], list) and len(T[c]) == 2 and set(T[c][0]) == {'n', 'jp'} and T[c][0]['n'] and T[c][0]['jp']
            and T[c][1] == {'y': '*I* *see*.', 'jp': 'なるほど。'} for c in T)
ok(shape, '2 1件 = 賢者の英語と日本語の字幕＋キングの「I see.」(最初の夢と同じ形)')
ok(not any(w in json.dumps(T, ensure_ascii=False) for w in NG), '2 豆知識に「復習」「テスト」「測定」が無い')
ok(len(set(T[c][0]['n'] for c in T)) == 14, '2 14件とも別の文')
ok('"Coffee" and "sugar" came into English through Arabic.' in T['DOH'][0]['n'] and 'first came from Arabic' not in json.dumps(T),
   '2 ドーハは出典どおり「アラビア語を通って」(sugar の大もとはサンスクリット語)')
ok("Thai has five tones" in T['BKK'][0]['n'] and 'thirteen letters' in T['HNL'][0]['n'] and 'pi-A-no' in T['FCO'][0]['n'], '2 数・強く読む場所(5つの音の高さ・13文字・pi-A-no)は確かめた文のまま')
for f in ('tour/index.html', 'tour/doha/index.html', 'tour/bangkok/index.html'):
    ok(T['SIN'][0]['n'].replace('"', '\\"') in rd(f), '2 生成ページ %s に豆知識の表が入っている' % f)
r = subprocess.run(['node', os.path.join(HERE, 'decide1223_harness.js'), ROOT], capture_output=True, text=True, timeout=600)
try: O = json.loads(r.stdout.strip().splitlines()[-1])
except Exception as e: O = {'fatal': str(e) + r.stdout[-300:] + r.stderr[-300:]}
ok('fatal' not in O, '2 ページを node で動かせた', O.get('fatal'))
if 'fatal' not in O:
    for code, o in O['pages'].items():
        ok(not o['errs'] and o['here'] == code, '2 %s: ページのエラーなし・いる都市は %s' % (code, code), o.get('errs'))
        ok(o['tip']['l0'] == T[code][0] and o['tip']['l1'] == T[code][1] and o['tip']['vid'] == 'dream_1', '2 %s: ふつうの夢の最初に、その国の豆知識(賢者の英語・日本語の字幕)' % code, o['tip'])
        ok(o['tip']['mark'] == 1 and not o['again']['dlg'], '2 %s: 同じ国では1回だけ' % code, o['again'])
        ok(o['first']['has229'] and o['first']['first229'] == 1 and not o['first']['tipIn'] and not o['first']['mark'], '2 %s: 最初の夢(229)の夜は出さない・記録もつけない' % code, o['first'])
        ok(o['crys']['took'] == 1 and not o['crys']['dlg'] and not o['crys']['mark'], '2 %s: 水晶の夢の夜は出さない・記録もつけない(次の夢へ残る)' % code, o['crys'])
    ok(O.get('crysJP') == JPT, '1 ナイロビのページを動かすと、水晶の日本語の文(CRYS.JP)が確定の4行', O.get('crysJP'))
# ---- 3 羽田→ナイロビ DAY 1→2 ----
r = subprocess.run([sys.executable, '-I', '-B', os.path.join(HERE, 'test_day1221.py')], capture_output=True, text=True, timeout=600)
lines = r.stdout.splitlines()
a2 = [l for l in lines if 'A2' in l]
ok(r.returncode == 0 and a2 and all(l.startswith('OK') for l in a2), '3 羽田→ナイロビは同じ日でも DAY 1→2(test_day1221 の A2 が通る)', (a2 or lines[-3:]))
TR = rd('tour-src/trip.js')
ok('羽田→ナイロビ' in TR or 'HND' in TR, '3 trip.js に羽田→ナイロビの例外の印がある')
# ---- 5 鉄道の区間 ----
PK = rd('tour-src/pocketmap.js'); W = rd('world/index.html')
ok("var RAIL={FCO_ZRH:1,ZRH_FRA:1,FRA_LON:1};" in PK and "var RAIL={FCO_ZRH:1,ZRH_FRA:1,FRA_LON:1};" in W, '5 鉄道はローマ→チューリッヒ→フランクフルト→ロンドンの3区間')
ok("if(how==='plane'&&opt.icon)" in PK and "if(how==='train'){" in PK, '5 飛行機の絵は飛行機の区間だけ・鉄道は線路が伸びる(現行のまま)')
print('\n%d 項目中 %d 失敗' % (cnt[0], len(fails)))
sys.exit(1 if fails else 0)
