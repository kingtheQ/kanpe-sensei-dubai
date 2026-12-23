# -*- coding: utf-8 -*-
"""2026-12-21夜(恒常テスト・ブラウザ不要): 水晶の重複をなくす＋豆知識の口。
  キング「最初の旅立ちの誓いと同じ英文を、水晶の場面でもう一度宣言させるのはくどい」:
   A 水晶の場面は日本語の録音だけ。日本語のあとの英語の宣言の写し(win_decl_crys・declEn)は無い。英語のビフォーは誓い(sage_decl)の声(DREC)
   B 日本語の録音の文は、差しかえ口 window_data.CRYS_JP_TEXT・CRYS_LU の文(2026-12-23 キング「おすすめどおり」で確定)
  キング決定「豆知識は1つの国で1回、賢者の夢で聞ける(賢者は英語・日本語は字幕)」:
   C 表(conv_data.DREAM_TIP1221)は14の国(2026-12-23 確定)。表に入れた国だけ、夢の最初に豆知識が出る。同じ国では1回だけ(save.tip1221)
   D 最初の夢(229)はそのまま(豆知識を足さない)
  実行: python3 -I -B tour-src/tests/test_crystal1221.py(先に python3 -B tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
fails = []; cnt = [0]
def ok(c, m, info=''):
    cnt[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:400]))
    if not c: fails.append(m)
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
C = rd('tour-src/crystal.js'); P = rd('tour/index.html')
js = re.search(r'function jpScene\(next,opt\)\{[\s\S]*?\n \}', C)
ok('declEn(' not in C and 'win_decl_crys' not in re.sub(r'/\*[\s\S]*?\*/', '', C), 'A 水晶の場面から英語の宣言の写し(declEn・win_decl_crys)を外した')
ok('function fin(){drop();stopPlay();s.jd=1;keep();next()}' in C, 'A 日本語のあとは、そのまま次へ(夢なら賢者が水晶を渡す)')
ok('つぎは英語' not in C and 'これで決まり ▶' in C and '水晶にあずける声(日本語)' in C, 'A 画面のボタンと見出しから「英語」を外した')
Pc = re.sub(r'/\*[\s\S]*?\*/', '', P)
ok('win_decl_crys' not in Pc and 'つぎは英語' not in Pc, 'A 生成ページにも残っていない')
import window_data as WD, conv_data as CD
# 2026-12-23 キング「おすすめどおり」: 差しかえ口と豆知識の表に確定の文が入った(中身の恒常テストは test_decide1223.py)
ok(isinstance(WD.CRYS_JP_TEXT, list) and WD.CRYS_JP_TEXT and isinstance(WD.CRYS_LU, str) and WD.CRYS_LU, 'B 差しかえ口に確定の文(2026-12-23 キング「おすすめどおり」)')
ok('var JPT=' + json.dumps(WD.CRYS_JP_TEXT, ensure_ascii=False) + ',LUT=' + json.dumps(WD.CRYS_LU, ensure_ascii=False) + ';if(JPT&&JPT.length)JP=JPT;if(LUT)LU_PAPER=LUT;' in P, 'B 生成ページの差しかえ口に確定の文')
ok(len(CD.DREAM_TIP1221) == 14, 'C 豆知識の表は14の国(2026-12-23 キング「おすすめどおり」)')
r = subprocess.run(['node', os.path.join(HERE, 'crystal1221_harness.js'), ROOT], capture_output=True, text=True, timeout=600)
try: O = json.loads(r.stdout.strip().splitlines()[-1])
except Exception as e: O = {'fatal': str(e) + r.stdout[-300:] + r.stderr[-300:]}
ok('fatal' not in O and not O.get('errs'), 'H ページを node で動かせた', O.get('fatal') or O.get('errs'))
if 'fatal' not in O:
    ok(json.loads(O['tipEmpty']) == CD.DREAM_TIP1221 and O['here'] == 'DOH', 'C 生成ページの表は conv_data と同じ(ドーハにいる記録で動かす)', O)
    e = O['empty']; ok(e['lines'] and 'three thousand' in e['lines'] and 'TIP' not in e['lines'], 'D 最初の夢(229)は今までどおり・豆知識は足さない', e)
    t = O['tip']; ok(t['first'] == {'n': 'TIP-EN', 'jp': 'TIP-JA'} and t['second']['y'] == '*I* *see*.' and t['n'] == 2 and t['vid'] == 'dream_1', 'C 表に入れた国では、次の夢の最初に豆知識(賢者の英語・日本語の字幕)', t)
    ok(t['mark'] == 1, 'C 聞いた国を覚える(save.tip1221)', t)
    a = O['again']; ok(a['done'] == 1 and not a['dlg'], 'C 同じ国ではもう出ない(1つの国で1回)', a)
print('\n%d 項目中 %d 失敗' % (cnt[0], len(fails)))
sys.exit(1 if fails else 0)
