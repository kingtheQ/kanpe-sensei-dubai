# -*- coding: utf-8 -*-
"""タスク222(恒常テスト・ブラウザ不要): 賢者の声は最初から最後まで1つの声(en-GB-AlfieNeural)。ほかの声と重ねない。
  キングの依頼 2026-12-14:「賢者の声が途中で別の声に混ざります。最初から最後まで同じ1つの声で統一してください。
  音声ファイルの混在か、再生が重なっているかを確認して直し、恒常テストも足してください。」
  原因(調べた結果): 音声ファイルは使っていない(tour/assets/voice/manifest.json は空)。混ざっていたのは
    (1) Azure の声が 4.5 秒で始まらない・失敗した行が、端末の読み上げ(別の機械の声)に切り替わっていた
    (2) 夢の賢者(dream_1。話者ID dream)は声の対応表になく、いつも端末の読み上げだった
    (3) Azure の音と端末の読み上げが、たがいを止めずに重なることがあった
  直し方: 賢者の行は端末の読み上げに切り替えない(Azure が使えない行は字幕だけで進む)・待つ時間を 10 秒に・
    夢の賢者も賢者の声に寄せる・賢者が話しはじめるときに鳴っている声を止める・賢者の声のあいだに別の行が始まれば賢者を止める。
  生成ページを node で動かして確かめる(tests/sage222_harness.js。Azure と端末の読み上げを作り物にし、どちらで鳴ったかを記録):
    R  啓示の5行(ふつう / 1行目だけ7秒 / 3行目が失敗 / 2回続けて失敗 / 25秒遅れ / Azure なし): 賢者の行はすべて Alfie か字幕だけ・重なりなし・最後まで進む
    O  重なり: お手本の読み上げ中に賢者 → 読み上げを止めてから賢者 / 賢者の声の最中にルルの行 → 賢者を止めてから
    D  夢の賢者・水晶の一言・賢者の3つの会話の最初の行・広間の呼びかけ: すべて Alfie
    N  範囲外: 賢者以外(ルル)は今までどおり、Azure が失敗したら端末の読み上げ
    P  全15ページ: 賢者の声の対応表が Alfie・夢の賢者が賢者に寄る
    S  ソース(声の表・水晶の一言の話者・端末の読み上げに切り替えない分かれ道)
  実機(スマホの音)は確認できない(未確認)。
  実行: python3 -I -B tour-src/tests/test_task222.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SRC = os.path.join(ROOT, 'tour-src')
VOICE = 'en-GB-AlfieNeural'
fails = []
count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
def read(p):
    with open(os.path.join(ROOT, p), encoding='utf-8') as f:
        return f.read()

root = sys.argv[1] if len(sys.argv) > 1 else ROOT
r = subprocess.run(['node', os.path.join(HERE, 'sage222_harness.js'), root], capture_output=True, text=True, timeout=600)
ok(r.returncode == 0, 'H0 ページを node で動かせた', r.stderr[-600:])
if r.returncode:
    print('NG %d' % len(fails)); sys.exit(1)
D = json.loads(r.stdout.strip().splitlines()[-1])

REV = [x['en'] for x in D['normal']['lines']]
ok(len(REV) == 5, 'R0 啓示の台詞は5行', REV)

def sage_said(said, texts):
    return [x for x in said if x['text'] in texts or x.get('who') == 'sage']

for name, label, need_all in [('normal', 'ふつう', True), ('slowFirst', '1行目だけ7秒かかる', True),
                              ('failThird', '3行目が作れない', False), ('failTwice', '2行続けて作れない', False),
                              ('verySlow', '2行目が25秒遅れる', False)]:
    S = D[name]
    ss = sage_said(S['said'], set(REV))
    ok(not S['errs'] and not S['err'], 'R %s: エラーなし' % label, S['errs'] or S['err'])
    ok(all(x['how'] == 'azure' and x.get('v') == VOICE for x in ss), 'R %s: 賢者の行はすべて %s(端末の声なし)' % (label, VOICE),
       [(x['how'], x.get('v'), x['text']) for x in ss])
    ok(not S['over'], 'R %s: 2つの声が重ならない' % label, S['over'])
    ok(S['phase'] in ('pick', 'oath1221', 'oathfeel'), 'R %s: 5行のあと先へ進む(2026-12-21 からは賢者の一言→ルル→旅立ちの誓い)' % label, S['phase'])
    if need_all:
        ok([x['text'] for x in ss][:5] == REV, 'R %s: 5行とも賢者の声で鳴る' % label, [x['text'] for x in ss])
    tx = [x['text'] for x in ss]
    ok(len(tx) == len(set(tx)), 'R %s: 同じ行が2回鳴らない(遅れて届いた声も鳴らさない)' % label, tx)

O = D['offline']
ok(not O['errs'], 'R Azure なし: エラーなし', O['errs'])
ok(not [x for x in O['said'] if x['text'] in REV], 'R Azure なし: 賢者の行は端末の声にしない(字幕だけ)', O['said'])
ok(O['phase'] in ('pick', 'oath1221', 'oathfeel'), 'R Azure なし: 字幕だけで先へ進む', O['phase'])

V = D['overlap']
ok(not V['errs'], 'O エラーなし', V['errs'])
ok(V['sageWasPlaying'], 'O 賢者の声が鳴っている最中を作れた')
ok(not V['over'], 'O 読み上げ中に賢者が話しても・賢者の最中にルルが話しても、2つの声は重ならない', V['over'])
ok([x['how'] + ':' + x.get('v', '') for x in V['said'] if 'ticket can take you' in x['text']] == ['azure:' + VOICE],
   'O 賢者の行は %s' % VOICE, V['said'])

W = D['who']
ok(not W['errs'] and not W['over'], 'D エラー・重なりなし', (W['errs'], W['over']))
ok(W.get('dreamWho') == 'sage' and W.get('dreamVoice') == VOICE, 'D 夢の賢者(話者ID dream)は賢者の声 %s' % VOICE, (W.get('dreamWho'), W.get('dreamVoice')))
for t in ['Never mind. It is only a dream.', 'This hall remembers voices.']:
    got = [(x['how'], x.get('v')) for x in W['said'] if x['text'] == t]
    ok(got == [('azure', VOICE)], 'D 「%s」は %s' % (t, VOICE), got)
for v in ['sage_1', 'sage_2', 'sage_3']:
    sc = W['scenes'][v]
    got = [(x['how'], x.get('v'), x['text']) for x in sc['said']]
    ok(sc['err'] is None and got and got[0] == ('azure', VOICE, sc['first']), 'D %s の賢者の最初の行は %s' % (v, VOICE), (sc['err'], got, sc['first']))
ok(W['hub'] and all(x['how'] == 'azure' and x.get('v') == VOICE for x in W['hub']), 'D 広間の呼びかけは %s' % VOICE, W['hub'])

L = D['lulu']
ok([x['how'] for x in L['said']] == ['native'], 'N 範囲外: ルルの行は Azure が失敗したら今までどおり端末の読み上げ', L['said'])

P = D['pages']
ok(len(P) == 15, 'P ページは15枚(ナイロビ・13都市・エンディング)', sorted(P))
for k, p in sorted(P.items()):
    ok(not p['errs'] and p.get('sage') == VOICE and p.get('dream') == VOICE and p.get('dreamWho') == 'sage',
       'P %s: 賢者 %s・夢の賢者も同じ声' % (k, VOICE), p)

# S ソース
vd = read('tour-src/voice_data.py')
m = re.search(r"^SAGE = \{'voice': '([^']+)'", vd, re.M)
ok(m and m.group(1) == VOICE, 'S 声の表の賢者は %s' % VOICE, m and m.group(1))
az = read('tour-src/azvoice.js')
ok("A.ALIAS={dream:'sage'}" in az, 'S 夢の賢者(dream)は賢者に寄せる')
# タスク223で羽田の日本語の行(jq)も同じ扱いに足したので、if(sg||jq) も可
ok(re.search(r"if\(sg(\|\|jq)?(\|\|pf)?\)\{AZV\.note\(sp,vo,text,'quiet'\);return sayQuiet\(", az) and re.search(r"if\(sg(\|\|jq)?(\|\|pf)?\)\{AZV\.note\(sp,vo,text,'quiet:'\+why\);sayQuiet\(", az),
   'S 賢者の行は Azure が使えないとき端末の声にせず字幕だけ(2か所)')
ok('AZV.hush(sg);' in az, 'S 話しはじめに、賢者と別の声を止める')
dv = read('tour-src/dvoice.js')
ok(re.search(r"say\(e\.line,\.9,S\.pitch,function\(\)\{.*?\},'sage'\)", dv) is not None, 'S 水晶の一言は賢者として話す')
man = json.loads(read('tour/assets/voice/manifest.json') or '{}')
names = set()
def walk(o):
    if isinstance(o, dict):
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
    elif isinstance(o, str) and re.search(r'Neural', o): names.add(o)
walk(man)
ok(not [n for n in names if 'Alfie' not in n and 'sage' in n.lower()], 'S 作り置きの音声に賢者の別の声がない', sorted(names))

print('\n%d 項目' % count[0])
print('NG %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
