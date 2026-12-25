# -*- coding: utf-8 -*-
"""タスク238(恒常テスト・ブラウザ不要): 🌏(世界マップへ)・「マップに戻る」・設定の声の説明。
  キングの指示 2026-12-14:「ホテルのロビーの地球アイコンは消してください。世界地図は出発準備のときだけ出してください。
  「マップに戻る」は国の地図に戻る意味で統一してください。設定の声の説明を分かりやすく書き直してください。
  「声をMicrosoftに送る」「旅のはじめと終わりの宣言だけ、発音を調べるために送ります。オフのときと、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります」(2026-12-25 に置きかえ)
  「声の記録を消す」「はじめと終わりを比べる記録だけ消します。ほかの発音の記録はそのままです」
  下の長い説明も、同じ内容を繰り返さず短くしてください。恒常テストも足してください。」
    W 🌏: 全14ページ+終わりの場面で、🌏 を出すのは出発の手続きのモード(dep・hdep・air)のときだけ。
      ホテルのロビー(滞在 stay)・到着・街・英語スクール・28日目の羽田・賢者の広間(sage)では出さない。会話の途中・合宿でも出さない。
      地図の上・発音教室・場面・フォニックスの 🌏 が同じ決まりで消える(wbSync の置きかえ)。終わりの場面のページは出さない
    M マップに戻る: 「マップに もどる」(ハブのメニュー)・✕(exitBtn・boothBack)は、どのページでも showMap()=その国の地図へ戻る。
      showMap は世界マップ(world/)へ移らない
    V 声の送り先: マイクの声を Microsoft(Azure)の発音判定へ送るのは、旅のはじめの宣言(decl)と終わりの宣言(decl_end)だけ。
      窓口の読み上げ(readback)は送らない。Azure の音声認識(SpeechRecognizer)を使うのは setupDiagAz の1か所だけ
    S 設定の文: キングの文そのまま。消すボタンが消すのは、はじめと終わりを比べる記録(trips・次の旅のメモ・端末に置いた宣言の声)だけ。
      発音の記録(kanpe-pron-v1)・送るかどうかの選び(consent)は消さない
    N 下の説明: Microsoft の話を繰り返さない・前より短い・「保存しません」と書かない(宣言の声は端末に置くため)
    C 同意の1枚: 送るのは宣言の2回だけと書く(窓口・3回 の言葉が無い)
    F 新しく出る文字に「復習」「テスト」「測定」が無い
  画面の見え方(ブラウザ・実機)は確かめていない(未確認)。実行: python3 -I -B tour-src/tests/test_task238.py(先に python3 tour-src/build.py)"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
fails = []; count = [0]
def ok(c, m, info=''):
    count[0] += 1
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

CITIES = ['doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'honolulu', 'sydney', 'singapore', 'newyork', 'lisbon', 'london', 'bangkok']
def page(p): return os.path.join(ROOT, 'tour', p, 'index.html') if p else os.path.join(ROOT, 'tour', 'index.html')
def rd(path): return open(path, encoding='utf-8').read()
DEP = {'dep', 'hdep', 'air'}

# ---- W: 🌏 ----
def harness(p, kind):
    r = subprocess.run(['node', os.path.join(HERE, 'wb238_harness.js'), p, kind], capture_output=True, text=True, timeout=300)
    try: return json.loads(r.stdout.strip().splitlines()[-1])
    except Exception: return {'fatal': r.stdout[-300:] + r.stderr[-300:]}
runs = [('nairobi+haneda(羽田の日)', page(''), 'hnd'), ('nairobi(券なし)', page(''), 'none')] + [(c, page(c), 'trip') for c in CITIES]
for name, p, kind in runs:
    o = harness(p, kind)
    ok('fatal' not in o and not o.get('errs') and o.get('hasWB') and o.get('hasOM'), 'W %s: ページが動き、🌏 の決まり(WB238)と地図がある' % name, o.get('fatal') or o.get('errs'))
    if 'modes' not in o: continue
    ms = o['modes']
    ok(len(ms) >= 4, 'W %s: 地図のモードを %d 個読んだ' % (name, len(ms)), ms)
    exp = {m: (m in DEP and not (m == 'hdep' and kind == 'none')) for m in ms}
    ok(ms == exp, 'W %s: 地図の 🌏 は出発の手続き(dep・hdep・air)のときだけ' % name, ms)
    ok(all(o['scene'][m]['hub'] == exp[m] for m in ms), 'W %s: ハブの場面の 🌏 も出発の手続きのときだけ(ロビー=滞在・到着・街では出ない)' % name, {m: o['scene'][m]['hub'] for m in ms})
    ok(not any(o['scene'][m]['talk'] or o['scene'][m]['camp'] for m in ms), 'W %s: 会話の途中・合宿では出さない' % name)
    ok(all(o['btn'][m] == (['' ] * 4 if exp[m] else ['none'] * 4) for m in ms), 'W %s: 地図の上・発音教室・場面・フォニックスの 🌏 ボタンが、同じ決まりで出る/消える' % name, o['btn'])
    ok(all(o['scene'][m]['btn'] == ([''] * 4 if exp[m] else ['none'] * 4) for m in ms), 'W %s: 場面のときのボタンも同じ' % name)
    if name.startswith('nairobi+'):
        ok(ms.get('stay') is False and o['scene']['stay']['hub'] is False, 'W ナイロビ: ホテルのロビー(滞在)に 🌏 が出ない')
        ok(ms.get('hdep') is True, 'W 羽田: 券を買って羽田にいる日(出発の手続き)は 🌏 が出る')
        ok(ms.get('hret') is False and ms.get('sch') is False and ms.get('eikai') is False, 'W 28日目の羽田・英語スクール・英会話カフェでは出ない')
o = harness(os.path.join(ROOT, 'tour', 'ending', 'index.html'), 'none')
ok(o.get('hasWB') and not o.get('hasOM') and o.get('noMode') is False, 'W 終わりの場面のページ(都市の地図なし)は 🌏 を出さない', o)
# 賢者の広間(sage)は地図の設定に無いモード → 出さない
src = rd(os.path.join(ROOT, 'tour-src', 'ui238.js'))
ok("DEP238={dep:1,hdep:1,air:1}" in src and 'wbSync=function' in src, 'W ui238.js: 出発の手続きのモードは dep・hdep・air の3つ・wbSync を置きかえる')
bsrc = rd(os.path.join(ROOT, 'tour-src', 'build.py'))
ok(bsrc.count("EVJS += _rd('ui238.js')") == 1, 'W build.py: ui238.js を全ページ共通の場面の JS(EVJS)に1回入れる')
for p in [''] + CITIES + ['ending']:
    s = rd(page(p))
    ok(s.count('window.WB238=') == 1, 'W tour/%s: ui238 が1回入っている' % (p or ''))

# ---- M: マップに戻る ----
for p in [''] + CITIES + ['ending']:
    s = rd(page(p)); nm = 'tour/%s' % (p or '')
    items = re.findall(r"item\('マップに もどる',0,function\(\)\{([^}]*)\}\)", s)
    ok(len(items) >= 1 and all(x == 'showMap()' for x in items), 'M %s: メニューの「マップに もどる」は showMap()(国の地図)' % nm, items)
    ex = re.findall(r"exitBtn'\)\.addEventListener\('click',function\(\)\{([^\n]*?)\}\);", s)
    ok(len(ex) == 1 and ex[0].endswith('showMap()') and 'location' not in ex[0], 'M %s: ✕(場面)は showMap()' % nm, ex)
    ok("boothBack').addEventListener('click',function(){showMap()})" in s, 'M %s: ✕(発音教室)は showMap()' % nm)
    ok(s.count('aria-label="マップにもどる"') == 2, 'M %s: 「マップにもどる」の ✕ は場面と発音教室の2つ' % nm)
    i = s.index('function showMap(){'); d = 0; j = i + len('function showMap()')
    while True:
        c = s[j]; d += (c == '{') - (c == '}'); j += 1
        if d == 0: break
    body = s[i:j]
    ok('location' not in body and 'world' not in body, 'M %s: showMap は世界マップへ移らない' % nm)

# ---- V: 声の送り先 ----
for p in [''] + CITIES + ['ending']:
    s = rd(page(p)); nm = 'tour/%s' % (p or '')
    ok(s.count('new SDK.SpeechRecognizer(') + s.count('SpeechRecognizer(') <= 2 and s.count('PronunciationAssessmentConfig') <= 1, 'V %s: Azure の音声認識は1か所だけ' % nm)
    azs = re.findall(r'var AZ=\(([^)]*)\)&&voiceAzureOn\(\);', s)
    ok(all(a == "T.diag==='decl'||T.diag==='decl_end'" for a in azs), 'V %s: Azure へ送るのは宣言(はじめ・終わり)だけ' % nm, azs)
    ok("'readback')&&voiceAzureOn" not in s, 'V %s: 窓口の読み上げ(readback)は送らない' % nm)
    ok(s.count('setupDiagAz:setupDiag') == len(azs) and s.count('setupDiagAz(') == 1, 'V %s: setupDiagAz を呼ぶのは AZ の分かれ道だけ' % nm)
ok(len(re.findall(r'var AZ=', rd(page('')))) == 1 and len(re.findall(r'var AZ=', rd(page('ending')))) == 1, 'V 宣言のあるページ(羽田・ナイロビ／終わりの場面)に AZ が1つずつ')

# ---- S: 設定の文 ----
vs = rd(os.path.join(ROOT, 'tour-src', 'voice.js'))
for t in ["'tt','声をMicrosoftに送る'", "'dd','旅のはじめと終わりの宣言だけ、発音を調べるために送ります。オフのときと、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります'",
          "'btn sub','声の記録を消す'", "'dd2','はじめと終わりを比べる記録だけ消します。ほかの発音の記録はそのままです'", "'aria-label','声をMicrosoftに送る'"]:
    ok(vs.count(t) == 1, 'S voice.js: キングの文そのまま %s' % t)
for t in ['まどぐちの よみあげ', 'こえを Microsoft に おくる', 'こえの きろくを けす']:
    ok(t not in vs, 'S 古い文「%s」は残っていない' % t)
m = re.search(r'function voiceClear\(\)\{([^}]*)\}', vs)
body = m.group(1) if m else ''
ok(body == "var v=vLoad();v.trips=[];v.next=null;vSave(v);if(typeof DREC!=='undefined')DREC.clearAll()",
   'S 消すボタン: 比べる記録(trips)・次の旅のメモ(next)・端末に置いた宣言の声(DREC)だけを消す', body)
ok('kanpe-pron-v1' not in body and 'consent' not in body, 'S 消すボタン: 発音の記録(kanpe-pron-v1)と送るかどうかの選びは消さない')
for p in [''] + CITIES:
    s = rd(page(p))
    if 'function voiceSetSection' in s:
        ok('旅のはじめと終わりの宣言だけ、発音を調べるために送ります。オフのときと、Microsoftにつながらないときは、ふだんの発音と同じやり方で' in s and 'ほかの場面の声は送りません' not in s, 'S tour/%s: 設定に新しい文が出る' % (p or ''))

# ---- N: 下の説明 ----
olds = 'マイクの声は ブラウザの音声認識が 文字にします(Chrome は Google、Safari は Apple の サーバーに 声が おくられます)。「こえを おくる」を ONに した ときだけ、旅の はじめと おわりの 宣言の 声が、発音を しらべる ために Microsoft Azure に おくられます。'
for p in [''] + CITIES:
    s = rd(page(p)); nm = 'tour/%s' % (p or '')
    ns = re.findall(r'<p class="snote">(.*?)</p>', s)
    ok(len(ns) == 1, 'N %s: 下の説明は1つ' % nm, len(ns))
    if not ns: continue
    n = ns[0]
    ok('声を作るためにMicrosoftへ送ります' in n and 'Cloudflare' in n and 'Groq' not in n and 'Azure' not in n, 'N %s: 台詞の文字の行き先と、AIの行き先を書く(2026-12-25 キング)' % nm, n)
    ok('保存しません' not in n, 'N %s: 「保存しません」と書かない(宣言の声は端末に置く)' % nm)
    ok('Google' in n and 'ほかのブラウザは、その会社へ送られることがあります' in n and 'Apple' not in n and 'この端末の中だけに置きます' in n, 'N %s: ブラウザの音声認識の送り先と、端末に置くことは書く' % nm)
    ok(n.count('宣言') == 1 and '宣言の声も、Microsoftにつながらないときは同じです。' in n, 'N %s: 宣言は、つながらないときの1文だけ(2026-12-25 キング「この文で決まり」)' % nm, n)
    ok(olds not in s, 'N %s: 前の長い説明は残っていない' % nm)

# ---- C: 同意の1枚 ----
i = vs.index('var CONSENT1224='); cc = vs[i:vs.index('/* ---- せってい', i)]
ok('旅のはじめと終わりの宣言：発音を調べるために、Microsoftへ送ります' in cc and '窓口' not in cc and '3回' not in cc, 'C 同意の1枚: Microsoft へ声を送るのは宣言だけと書く')
ok('2回だけ' not in cc and 'ふだんの発音：文字にするために、Googleへ送ります' in cc, 'C 同意の1枚: ふだんの発音が Google へ行くと書く')
ok('声は保存されません' not in cc and 'このスマホの中だけに置きます' in cc, 'C 同意の1枚: 端末に置くことを書く(「保存されません」は実際と食い違うので消した)')

# ---- F: 禁止の言葉 ----
NEW = ['声をMicrosoftに送る', '旅のはじめと終わりの宣言だけ、発音を調べるために送ります。オフのときと、Microsoftにつながらないときは、ふだんの発音と同じやり方で聞き取ります', '声の記録を消す',
       'はじめと終わりを比べる記録だけ消します。ほかの発音の記録はそのままです', 'ほんとうに消す？ もういちど押す', '消しました']
ns0 = re.findall(r'<p class="snote">(.*?)</p>', rd(page('')))
for t in NEW + ns0 + [cc]:
    ok(not any(w in t for w in ('復習', 'テスト', '測定')), 'F 画面の文字に「復習」「テスト」「測定」が無い: %s' % t[:30].replace('\n', ' '))

print('\n%d 件中 %d 件 OK' % (count[0], count[0] - len(fails)))
if fails:
    print('FAIL %d 件' % len(fails)); sys.exit(1)
