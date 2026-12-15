# -*- coding: utf-8 -*-
"""未来の声の水晶(試作・キング 2026-12-15)の恒常テスト。ブラウザ不要。使い方: python3 tour-src/tests/test_crystal.py
確かめること:
  A. オープニング: 英語の宣言(win_decl)の前、同意の1枚のあとに、日本語の宣言5文を声に残す場面が出る。16さい以上か先に聞く。
  B. 16さい未満は声を残さない(マイクを開かない)。水晶の中身は賢者の声のお手本。
  C. 3日目の夢で賢者が水晶をくれる(2日目まではくれない。1回だけ)。夢のあいだに、スマホの中で声を作りはじめる。
  D. 夢のあと、ホテルの部屋でルルと聞く。ルル「声はこのスマホの中だけだよ。消したくなったら消せるよ。」・「この声はAIで作りました」・クレジット。
  E. 部屋の「声を けす」で日本語の声・水晶の声・声のしくみのファイルが消える(点検モードの欄からも)。せっていの消すボタンは 238 の文言どおりで変えない。
  F. 作れなかったとき・マイクが使えないとき・こえを ださない モードは、静かに進む(賢者の声で聞ける)。
  G. 声を外へ出さない: 水晶の部分に fetch / XMLHttpRequest / sendBeacon / WebSocket が無い。動かしても通信の呼び出しが0回。
     声を作る部品(ptts/)の通信は、声のしくみのファイルを読むところだけ。
  H. 水晶はナイロビ(tour/)だけ。点検モードに「3日目の夢へ」の欄がある。
声の出来・作る速さ・iPhone の Safari で動くか・実マイクは見ない(実機で確認)。"""
import os, re, sys, json, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
bad = []


def chk(c, m, v=''):
    print(('OK  ' if c else 'NG  ') + m + ((' ' + str(v)) if v != '' else ''))
    if not c: bad.append(m)


def rd(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


main = rd('tour/index.html')
a = main.find('var CRYS=(function(){'); b = main.find('try{window.CRYS=CRYS}catch(e){}')
chk(a > 0 and b > a, 'H ナイロビのページに水晶が入っている')
src = main[a:b]
for p in sorted(os.listdir(os.path.join(ROOT, 'tour'))):
    f = os.path.join(ROOT, 'tour', p, 'index.html')
    if os.path.isfile(f):
        chk('var CRYS=(function(){' not in open(f, encoding='utf-8').read(), 'H 水晶は ' + p + ' に入らない')
chk(not re.search(r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|EventSource', src), 'G 水晶の部分に通信の呼び出しが無い')
chk(src.count('import(') == 1 and "new URL('../ptts/index.js',location.href)" in src, 'G 読みこむのは同じサイトの ../ptts/index.js だけ')

# ---- 声を作る部品(pocket-tts-js 0.1.0, MIT) ----
pt = dict((n, rd('ptts/' + n)) for n in ('index.js', 'worker.js', 'tokenizer.js', 'binary.js', 'player.js'))
chk('MIT License' in rd('ptts/LICENSE'), 'G ptts/LICENSE は MIT')
calls = [(n, m.group(0)) for n, t in pt.items() for m in re.finditer(r'\bfetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|EventSource|import\s*\(', t)]
chk(sorted(calls) == [('worker.js', 'fetch('), ('worker.js', 'import(')], 'G ptts の通信は worker の fetch と ONNX Runtime の読みこみの2か所だけ', calls)
chk('return `${config.modelBaseUrl}/${language}/${file}`' in pt['worker.js'] or 'modelBaseUrl' in pt['worker.js'], 'G fetch はモデルの置き場所から読むだけ')
chk('onnxruntime-web@1.20.0' in pt['index.js'], 'G ONNX Runtime は版を固定(1.20.0)')
chk('postMessage' in pt['index.js'] and 'fetch(' not in pt['index.js'], 'G 声は Worker に渡すだけ(index.js から外へ送らない)')
for ext in ('*.wav', '*.m4a'):
    chk(ext in rd('.gitignore'), 'G 声のファイル ' + ext + ' はリポジトリに入れない(.gitignore)')

# ---- つなぎ目 ----
wi = main.find("if(k==='win_decl'&&voiceNeedConsent()){winConsent();return}"); wj = main.find("if(k==='win_decl'&&typeof CRYS!=='undefined'&&CRYS.jpDue()){CRYS.jpScene(winRun);return}")
chk(0 < wi < wj, 'A 同意の1枚のあと・英語の宣言の前に、日本語の宣言の場面')
chk("if(typeof DREC!=='undefined')DREC.clearAll()}" in main and 'CRYS.clearAll' not in main.replace(src, ''), 'E せっていの「こえの きろくを けす」は 238 の文言どおり(水晶はつながない)')
chk("if(typeof CRYS!=='undefined'&&CRYS.take(done,fromRoom)){if(fromRoom)DREAMED=1;return}" in main, 'C 夢のしくみから水晶の夢へ')
chk('CRYS.chkSec(el,sbtn,close,build)' in main, 'H 点検モードに水晶の欄')
chk("G.scene.id===pl.id||G.scene.id==='crys'" in main, 'D 部屋で聞いたあとはロビーへ(241 と同じ)')

# ---- 動かして確かめる ----
r = subprocess.run(['node', os.path.join(ROOT, 'tour-src', 'tests', 'crystal_harness.js'), ROOT], capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout.strip().splitlines()[-1])
except Exception:
    d = {'err': (r.stdout + r.stderr)[-800:]}
chk(not d.get('err'), 'harness が最後まで動く', d.get('err', ''))
chk(d.get('jpDue0') and d.get('ageAsk'), 'A はじめに 16さい以上か聞く')
chk(d.get('paperJP') and d.get('paperN') == 5, 'A 日本語の宣言5文(1・2・7・8・9文目)を紙に出す')
chk(d.get('noBadWords'), 'A 画面に「録音」「テスト」「測定」を出さない')
chk(d.get('recShows') and d.get('canListen'), 'A 押して話す → 止める → ▶ きく')
chk(d.get('jaSaved') and d.get('next1') == 1 and d.get('jd') == 1 and d.get('jpDueAfter') is False, 'A 日本語の声を端末に残して英語の宣言へ。2回目は出ない')
chk(d.get('micCalls') == 1, 'A マイクは押したときだけ開く', d.get('micCalls'))
u = d.get('u16') or {}
chk(u.get('next') == 1 and u.get('mic') == 0 and not u.get('ja') and u.get('age') == 'n', 'B 16さい未満は声を残さない(マイクを開かない)', u)
chk(d.get('u16dream') and d.get('u16import') == 0 and d.get('u16text') and not d.get('u16ai'), 'B 16さい未満の水晶は賢者の声(声を作らない・AIの表示なし)')
chk(len(d.get('u16said') or []) == 5 and d.get('u16noRecButton'), 'B 賢者の声で宣言5文を1文ずつ／声を残すボタンは出ない')
chk(d.get('due2') is False and d.get('due3night') and d.get('due3room'), 'C 水晶は3日目から(2日目まではくれない)')
chk(d.get('take') and d.get('dreamVid') == 'dream_c245' and d.get('dreamGift') and d.get('dreamOwn'), 'C 3日目の夢で賢者が水晶をくれる')
chk(d.get('makeStartedInDream') == 1 and str(d.get('importUrl', '')).endswith('/kanpe/ptts/index.js'), 'C 夢のあいだに、スマホの中で声を作りはじめる', d.get('importUrl'))
cl = (d.get('cloned') or [{}])[0]
chk(cl.get('isF32') and cl.get('len', 0) > 0, 'C 日本語の声を手本にする(声は部品に渡すだけ)', cl)
chk(d.get('genText', '').count('.') + d.get('genText', '').count('!') == 5 and len(d.get('genText', '').split()) == 36, 'C 作る英語は宣言A(5文・36語)', len(d.get('genText', '').split()))
chk(d.get('gotFlag') == 1 and d.get('takeAgain') is False, 'C 水晶の夢は1回だけ')
chk(d.get('roomBg') == 'hroom' and d.get('luluSays'), 'D 夢のあと、ホテルの部屋でルルと')
chk(d.get('luluDelete'), 'D ルル「声はこのスマホの中だけだよ。消したくなったら消せるよ。」')
chk(d.get('futSaved') and d.get('futGen') == 'pocket', 'D できた声を端末に残す')
chk(d.get('aiLabel') and d.get('credit'), 'D 「この声はAIで作りました」とクレジット(CC BY 4.0)')
chk(d.get('playedFuture') == ['blob:audio/wav'], 'D ▶ 未来の声 は端末の中の声を鳴らす')
chk(d.get('finished') == 1, 'D 「おわる」で先へ進む')
ad = d.get('afterDel') or {}
chk(d.get('confirm') and ad.get('ja') and ad.get('fut') and ad.get('cache') == ['pocket-tts-js-v1'], 'E 「声を けす」で日本語の声・水晶の声・声のしくみのファイルが消える', ad)
chk(d.get('relearn'), 'E 消したあと、日本語の声を残し直せる')
chk(d.get('net1') == [], 'G 動かしても通信の呼び出しが0回', d.get('net1'))
f = d.get('fail') or {}
chk(f.get('ph') == 'fail' and f.get('reason') and f.get('buttons') == ['もういちど 作る', 'おわる ▶'] and not f.get('fut') and d.get('failSage') == 0, 'F 作れなかったときは理由と「もういちど 作る」だけ(賢者の声は鳴らさない)', f)
chk(f.get('retried') == 2, 'F 「もういちど 作る」でまた作りはじめる', f.get('retried'))
l10 = d.get('load10') or {}
pc = [x for x in (l10.get('pcts') or []) if x is not None]
chk(len(pc) >= 20 and all(b >= a for a, b in zip(pc, pc[1:])) and pc[0] < 10 and pc[-1] >= 95, 'J ％は戻らない(1ファイルずつ読みこんでも)', pc)
chk(l10.get('btns') == ['▶ 未来の声|▶ 日本語の声|▶ はじめの英語|おわる ▶'], 'J 読みこみ中・作る途中はボタンの並びが変わらない', l10.get('btns'))
chk(l10.get('dis') and l10.get('sage') == 0, 'J 待つあいだ ▶ 未来の声 は押せない(賢者の声で終わらない)', l10.get('sage'))
chk(l10.get('loadText') and l10.get('makeText'), 'J 「声のしくみを読みこんでいます ◯%」「この画面のまま待ってね」→「きみの声を作っています」', l10)
chk(l10.get('ph') == 'done' and l10.get('fut') and '声を けす' in (l10.get('after') or []), 'J できたら いつもの並びに戻る', l10.get('after'))
nj = d.get('noja') or {}
chk(nj.get('line') and nj.get('text') and nj.get('buttons') == ['日本語の声を のこす', 'おわる ▶'] and nj.get('import') == 0, 'K 日本語の声がないときは理由と のこし方だけ(賢者の声にしない)', nj)
md = d.get('micDeny') or {}
chk(md.get('msg') and not md.get('ja') and md.get('next') == 1, 'F マイクが使えないときは英語の宣言へ進む')
chk(d.get('silentDue') is False, 'F こえを ださない モードでは日本語の宣言の場面を出さない')
chk('水晶の声を けす' in (d.get('chkButtons') or []) and '3日目の夢へ(水晶をもらう)' in (d.get('chkButtons') or []) and d.get('chkDream') == 'dream_c245', 'H 点検モードから3日目の夢へ直接', d.get('chkButtons'))

an = d.get('and') or {}
chk(an.get('recTy') == ['audio/webm;codecs=opus'] and d.get('iosRecTy') == ['audio/mp4'], 'I Android の Chrome は webm(opus)で録る／iPhone は mp4 のまま', [an.get('recTy'), d.get('iosRecTy')])
chk(an.get('ja') and an.get('persist', 0) >= 1, 'I 日本語の声を残すとき、ブラウザに消さないようたのむ', an.get('persist'))
chk(an.get('wakeAfter', [])[:1] == ['on:screen'] and an.get('wakeAfter', [])[-1:] == ['off'] and an.get('wakeAfter', []).count('on:screen') == 1, 'I 声を作るあいだだけ画面を消さない(できたら戻す)', an.get('wakeAfter'))
chk(an.get('fut') and an.get('ph') == 'done', 'I Android でも水晶の声ができて端末に残る', an)

print('\n' + ('全部OK' if not bad else 'NG %d件: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
