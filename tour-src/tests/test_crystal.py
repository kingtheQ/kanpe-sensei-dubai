# -*- coding: utf-8 -*-
"""未来の声の水晶(試作・キング 2026-12-15 裏で作る形に書き直し)の恒常テスト。ブラウザ不要。使い方: python3 tour-src/tests/test_crystal.py
確かめること:
  A. オープニングでは録音しない。3日目の夢で「ほしい」を選んだら、その夢の中で日本語の宣言5文を残す(前の録音があれば使う)。16さい以上か先に聞く。
  B. 16さい未満は声を残さない(マイクを開かない)。水晶の中身は賢者の声のお手本。
  C. 3日目からの夢で賢者が「未来の声の水晶が、ほしいかい？」。答えるまで何も読みこまない。「ほしい」で裏で作りはじめる(ダウンロードの問い・％・待ての文は出さない)。
  D. もらって約3分たち、できあがっていたら、地図でルル「キング、ポケットが光ってる！」→ とり出す → ▶ 水晶をなでる / 水晶をしまう。できていなければ、できてから。
  E. ルルのポケット(🎒)の「水晶を消す」は「録音した声と、未来の声と、手紙の声のデータが削除されます。削除しますか？」の確認のあと、録音・水晶の声・声のしくみのファイルを消す。
     せっていの消すボタンは 238 の文言どおりで変えない。作っている途中で消したら、あとから届いた声も残さない。
  F. 作れなかったら ルル「あれ？ 水晶、何も言わないね。」(賢者の声で代わりに聞かせない)。次に眠った夢で「もういちど チャレンジしてみますか？」
     → その場で「1〜2分お待ちください」と％(戻らない・ボタン固定)→ できたら その場で聞ける。だめなら「水晶は 復活しなかった」。
  L. アプリを閉じて止まった分は、次に開いたときに続きから作る(3回続けて止まったら「作れなかった」)。
  G. 声を外へ出さない: 水晶の部分に fetch / XMLHttpRequest / sendBeacon / WebSocket が無い。動かしても通信の呼び出しが0回。
  H. 水晶はナイロビ(tour/)だけ。点検モードの欄から、夢・カバン・作れなかった夢・ポケットへ直接。
  I. Android の Chrome: webm で録る・作るあいだ画面を消さない・録音を消さないようたのむ。
声の出来・作る速さ・実機で動くか・実マイクは見ない(実機で確認)。"""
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
chk("CRYS.jpDue" not in main and "CRYS.jpScene(winRun)" not in main, 'A オープニングでは日本語の宣言を録音しない(夢の中で録る)')
chk("if(typeof DREC!=='undefined')DREC.clearAll()}" in main and 'CRYS.clearAll' not in main.replace(src, ''), 'E せっていの「こえの きろくを けす」は 238 の文言どおり(水晶はつながない)')
chk("if(typeof CRYS!=='undefined'&&CRYS.take(done,fromRoom)){if(fromRoom)DREAMED=1;return}" in main, 'C 夢のしくみから水晶の夢へ')
chk("window.__dreamRoom=function(done){dreamStart(done,1)}" in main and 'CRYS.room' not in main, 'C 部屋で待たせる流れは無い(裏で作る)')
chk('CRYS.chkSec(el,sbtn,close,build)' in main, 'H 点検モードに水晶の欄')

# ---- 動かして確かめる ----
r = subprocess.run(['node', os.path.join(ROOT, 'tour-src', 'tests', 'crystal_harness.js'), ROOT], capture_output=True, text=True, timeout=180)
try:
    d = json.loads(r.stdout.strip().splitlines()[-1])
except Exception:
    d = {'err': (r.stdout + r.stderr)[-800:]}
chk(not d.get('err'), 'harness が最後まで動く', d.get('err', ''))
# A: 宣言を残す場面(点検モード・夢の中で使う)
chk(d.get('ageAsk'), 'A はじめに 16さい以上か聞く')
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
import window_data as _WD   # 2026-12-23 キング「おすすめどおり」: 紙に出すのは差しかえ口(CRYS_JP_TEXT)の文。null なら宣言Aの5文
_NJP = len(_WD.CRYS_JP_TEXT) if _WD.CRYS_JP_TEXT else 5
chk(d.get('paperJP') and d.get('paperN') == _NJP, 'A 水晶の日本語の文(確定の%d行・差しかえ口が null なら宣言Aの5文)を紙に出す' % _NJP)
chk(d.get('noBadWords'), 'A 画面に「録音」「テスト」「測定」を出さない')
chk(d.get('recShows') and d.get('canListen'), 'A 押して話す → 止める → ▶ きく')
chk(d.get('jaSaved') and d.get('next1') == 1 and d.get('jd') == 1, 'A 日本語の声を端末に残す')
chk(d.get('micCalls') == 1, 'A マイクは押したときだけ開く', d.get('micCalls'))
# C: 夢で聞く
chk(d.get('due2') is False and d.get('due3night') and d.get('due3room'), 'C 水晶の夢は3日目から(2日目までは出ない)')
chk(d.get('take') and d.get('dreamVid') == 'dream_c245' and d.get('dreamGift') and d.get('dreamOwn'), 'C 3日目の夢で賢者が水晶の話をする')
chk((d.get('dreamAsk') or {}).get('jp') == '未来の声の水晶が、ほしいかい？' and d.get('askText') and d.get('askButtons') == ['ほしい', 'いらない'], 'C 賢者「未来の声の水晶が、ほしいかい？」→ ほしい / いらない', d.get('askButtons'))
chk(d.get('importBeforeAnswer') == 0, 'C 答えるまで何も読みこまない')
chk(d.get('noDownloadWord'), 'C 「ダウンロード」「MB」「読みこみ」を聞かない')
chk(d.get('gotAtYes') == 1 and d.get('byeText') and d.get('waitText'), 'C 「ほしい」でその場で水晶をもらい、待たせずに夢が終わる')
chk(d.get('finished') == 1, 'C 夢のあと、そのまま旅を続けられる')
chk(d.get('futSaved') and d.get('futGen') == 'pocket' and d.get('ph') == 'done' and d.get('mkCleared'), 'C 声は裏で作って端末に残す')
cl = (d.get('cloned') or [{}])[0]
chk(cl.get('isF32') and cl.get('len', 0) > 0, 'C 日本語の声を手本にする(声は部品に渡すだけ)', cl)
chk(d.get('genText', '').count('.') + d.get('genText', '').count('!') == 5 and len(d.get('genText', '').split()) == 36, 'C 作る英語は宣言A(5文・36語)', len(d.get('genText', '').split()))
chk(d.get('takeAgain') is False, 'C 水晶をもらったら、同じ夢はもう出ない')
nj = d.get('noja') or {}
chk(nj.get('paper') and nj.get('bg') == 'dream' and nj.get('btn') and nj.get('got') == 1 and nj.get('import') == 1 and nj.get('fut'), 'A 録音がなければ、「ほしい」のあと夢の中で日本語を残し、それから裏で作る', nj)
chk(not nj.get('enCrys') and 'win_decl_crys' not in (nj.get('en') or []), 'A 夢の中は日本語の録音だけ(2026-12-21夜: 誓いと同じ英文をもう一度宣言しない)', nj)
chk((nj.get('noMic') or {}).get('text') and (nj.get('noMic') or {}).get('import') == 0, 'A マイクが使えないときは「声を あずけられる夜に、また会おう」(水晶はまだ渡さない)', nj.get('noMic'))
no = d.get('no') or {}
chk(no.get('import') == 0 and no.get('no') == '-' and no.get('dueAgain') is False and not no.get('pocket') and no.get('text'), 'C 「いらない」なら何も読みこまず、同じ都市ではもう聞かない', no)
# D: ポケットが光る
chk(d.get('pocketShown') and d.get('pocketAria') == 'ルルのポケット' and d.get('pocketOrder') == ['crysPocket', 'sndBtn'], 'E 水晶をもらったら、地図の 🔊 の隣に ルルのポケット 🎒', d.get('pocketOrder'))
chk(d.get('before3min') is False and d.get('notInScene') is False and d.get('firstTick') is False, 'D 3分たつまで・場面の途中・地図に戻った直後は光らない')
chk(d.get('bag') and d.get('bagButtons') == ['とり出す'], 'D 約3分後、地図でルル「キング、ポケットが光ってる！」→ とり出す')
chk(d.get('shine') and d.get('openButtons') == ['▶ 水晶をなでる', '水晶をしまう'], 'D 水晶が光っている → ▶ 水晶をなでる / 水晶をしまう', d.get('openButtons'))
chk(d.get('luluDelete'), 'D ルル「声はこのスマホの中だけだよ。消したくなったら、ポケットから消せるよ。」')
chk(d.get('aiLabel') and d.get('credit'), 'D 「この声はAIで作りました」とクレジット(CC BY 4.0)')
chk(d.get('playedFuture') == ['blob:audio/wav'] and d.get('afterPat'), 'D なでると端末の中の未来の声が出る')
chk(d.get('closed') and d.get('bagFlag') == 1 and d.get('bagOnce'), 'D しまうと閉じる。ポケットが光るのは1回だけ')
lt = d.get('late') or {}
chk(lt.get('before') is False and lt.get('ph') == 'load' and lt.get('after') and lt.get('ph2') == 'done', 'D 3分たってもできていなければ光らせず、できてから光る', lt)
# E: ポケットで消す
pk = d.get('pocket') or {}
chk(pk.get('text') and pk.get('buttons') == ['▶ 水晶をきく', '水晶をしまう', '水晶を消す'], 'E ポケットから ▶ 水晶をきく・水晶を消す', pk.get('buttons'))
chk(pk.get('confirm') == '録音した声と、未来の声と、手紙の声のデータが削除されます。削除しますか？' and pk.get('confirmButtons') == ['削除する', 'やめる'], 'E 確認「録音した声と、未来の声と、手紙の声のデータが削除されます。削除しますか？」', pk.get('confirm'))
chk(pk.get('cancelKeeps'), 'E 「やめる」なら何も消さない')
ad = d.get('afterDel') or {}
chk(ad.get('ja') and ad.get('fut') and ad.get('cache') == ['pocket-tts-js-v1'] and 'got' not in ad and ad.get('text') and ad.get('pocketGone'), 'E 消すと録音・水晶の声・声のしくみのファイル・水晶の印が消え、ポケットのボタンも消える', ad)
ca = d.get('cancel') or {}
chk(not ca.get('fut') and not ca.get('ja') and ca.get('ph') == 'idle' and not ca.get('pocket'), 'E 作っている途中で消したら、あとから届いた声も残さない', ca)
chk(d.get('u16confirm'), 'E 16さい未満は「未来の声の水晶は削除されます。削除しますか？」(録音がないため)')
chk(d.get('net1') == [] and d.get('netAll') == [], 'G 動かしても通信の呼び出しが0回', d.get('netAll'))
# B: 16さい未満
u = d.get('u16') or {}
chk(u.get('next') == 1 and u.get('mic') == 0 and not u.get('ja') and u.get('age') == 'n', 'B 16さい未満は声を残さない(マイクを開かない)', u)
chk(d.get('u16dream') and d.get('u16import') == 0 and d.get('u16bag') and d.get('u16text') and not d.get('u16ai'), 'B 16さい未満の水晶は賢者の声(声を作らない・AIの表示なし)')
chk(len(d.get('u16said') or []) == 5, 'B なでると賢者の声で宣言5文')
# F: 作れなかった
f = d.get('fail') or {}
chk(f.get('ph') == 'fail' and not f.get('fut') and f.get('dueBeforeLulu') is False, 'F 作れなかった(通信)。ルルが気づくまでは夢を出さない', f)
chk(f.get('silent') and f.get('silentButtons') == ['水晶をしまう'] and f.get('sageVoice') == 0, 'F ルル「あれ？ 水晶、何も言わないね。」(賢者の声で代わりに聞かせない)', f)
chk(f.get('quiet') == 1 and f.get('dueRoom'), 'F 次にホテルで眠ると、夢に賢者が出る')
_as = d.get('askSaid') or []
chk(any('Crystal of Your Future Voice' in t for t in _as) and any('sleep inside' in t for t in _as) and _as and _as[-1] == 'Do you want it?',
    'C 「贈りもの？」のあとの賢者の水晶の説明(2文)も、夢の中で声に出してから「ほしいかい？」(2026-12-22 前は飛ばされていた)', _as[-4:])
chk(d.get('retryVid') == 'dream_c245r' and d.get('retryLines') == ['キング、きみの水晶が だまっているね。', 'Wi-Fiのあるところで、スマホの空きを つくれたら、水晶は また目をさます。', 'もういちど チャレンジしてみますか？'], 'F 賢者「Wi-Fiのあるところで…」「もういちど チャレンジしてみますか？」', d.get('retryLines'))
chk(d.get('retryButtons') == ['チャレンジする', 'いまは しない'] and d.get('retryWait'), 'F チャレンジ → その場で「1〜2分お待ちください」')
rf = d.get('retryFail') or {}
chk(rf.get('text') and rf.get('done') == 1 and rf.get('dueAgain'), 'F だめなら賢者「水晶は 復活しなかった」で目がさめる(次の夜もまた聞ける)', rf)
ro = d.get('retryOk') or {}
pc = [x for x in (ro.get('pcts') or []) if x is not None]
chk(len(pc) >= 20 and ro.get('mono') and pc[0] < 10 and pc[-1] >= 95 and ro.get('wait'), 'F 再チャレンジの％は戻らない(1ファイルずつ読みこんでも)', pc)
chk(ro.get('btns') == [''], 'F 待つあいだボタンの並びは変わらない(押すものを出さない)', ro.get('btns'))
chk(ro.get('text') and ro.get('buttons') == ['▶ 水晶をなでる', '目をさます ▶'] and ro.get('fut') and ro.get('played') == ['blob:audio/wav'] and not ro.get('quiet') and ro.get('bag') == 1, 'F できたら その場で聞ける', ro)
chk(ro.get('done') == 1 and ro.get('dueAfter') is False, 'F 目をさますと旅に戻る。夢はもう出ない')
# L: 続きから
rs = d.get('resume') or {}
chk(rs.get('import') == 1 and rs.get('fut') and rs.get('ph') == 'done' and 'mk' not in rs and rs.get('pocket'), 'L アプリを閉じて止まった分は、次に開いたときに続きから作る', rs)
r3 = d.get('resume3') or {}
chk(r3.get('ph') == 'fail' and r3.get('import') == 0 and r3.get('silent'), 'L 3回続けて止まったら作れなかったことにする(「何も言わないね」)', r3)
# M: 2026-12-21夜(キング「誓いと同じ英文を水晶でもう一度宣言させるのはくどい」): 日本語のあと「これで決まり ▶」で終わる。英語の宣言の写し(win_decl_crys)は始まらない
e1 = d.get('e1') or {}
chk(not e1.get('crysScene') and 'win_decl_crys' not in (e1.get('started') or []), 'M 点検モード: 日本語のあと英語の宣言は始まらない', e1)
chk(e1.get('ja') and e1.get('jd') == 1, 'M 日本語の声は残る')
ea = e1.get('after') or {}
chk(ea.get('view') == 'map' and ea.get('winRun') == 0 and ea.get('winSame') and ea.get('ja'), 'M 日本語のあと地図へ。窓口の段は進めない・日本語の声はそのまま', ea)
e2 = d.get('e2') or {}
chk(e2.get('age') and e2.get('paper') and not e2.get('crysScene') and 'win_decl_crys' not in (e2.get('started') or []), 'M 本編: 夢で「ほしい」→ 16さい以上 → 日本語 →「これで決まり ▶」(英語の宣言はしない)', e2)
chk(e2.get('bye') and e2.get('got') == 1 and e2.get('import') == 1 and e2.get('fut') and e2.get('ja') and e2.get('winRun') == 0, 'M 本編: 日本語のあと賢者が水晶を渡し、裏で作って目がさめる', e2)
chk(e2.get('bag') and e2.get('played') == ['blob:audio/wav'], 'M 本編: 約3分後にポケットが光り、なでると未来の声', e2)
chk("if(S&&S.d&&S.d.crys){var cc=G.evCont;G.evCont=null;if(cc)cc();else showMap();return}" in main and "if(S.d&&S.d.win){save.seen[S.vid]=(save.seen[S.vid]||0)+1;storeSave();winAfter(S);return}" in main, 'M 場面の終わり(finishScene → winAfter)が水晶の写しを戻す')
md = d.get('micDeny') or {}
chk(md.get('msg') and not md.get('ja') and md.get('next') == 1, 'F マイクが使えないときは先へ進む')
cb = d.get('chkButtons') or []
chk(cb == ['日本語の宣言を のこす', '3日目の夢へ(ほしいか聞かれる)', 'ポケットが光るまで待たない', '作れなかったあとの夢へ', 'ルルのポケットを開く', '水晶の声を けす', '16さいの答えを消す'], 'H 点検モードの欄のボタン', cb)
cd = d.get('chkDream') or {}
chk(cd.get('vid') == 'dream_c245' and d.get('chkBag') and d.get('chkRetry') == 'dream_c245r', 'H 点検モードから夢・カバン・作れなかった夢へ直接', [cd, d.get('chkBag'), d.get('chkRetry')])

an = d.get('and') or {}
chk(an.get('recTy') == ['audio/webm;codecs=opus'] and d.get('iosRecTy') == ['audio/mp4'], 'I Android の Chrome は webm(opus)で録る／iPhone は mp4 のまま', [an.get('recTy'), d.get('iosRecTy')])
chk(an.get('ja') and an.get('persist', 0) >= 1, 'I 日本語の声を残すとき、ブラウザに消さないようたのむ', an.get('persist'))
chk(an.get('wakeAfter', [])[:1] == ['on:screen'] and an.get('wakeAfter', [])[-1:] == ['off'] and an.get('wakeAfter', []).count('on:screen') == 1, 'I 裏で作るあいだだけ画面を消さない(できたら戻す)', an.get('wakeAfter'))
chk(an.get('fut') and an.get('ph') == 'done', 'I Android でも水晶の声ができて端末に残る', an)

# P: 作り方の改善(①手本をゆっくり ②間と伸ばしで毎分150語)
def chkP(m, c, v=''):
    chk(c, m, v)


chkP('P ①②の数字: 手本は1.3倍・目標は毎分150語', 'var STRETCH_T=1.3,PACE_T=150;' in src)
chkP('P ①②は実験室の計算だけの部品(prepRef・paceOut)を使う', 'MV.prepRef(pcm,sr,TU.st)' in src and 'MV.paceOut(MV.concat(ch),sr2,wordsN(),TU.pace)' in src and 'return {st:u.st||STRETCH_T,pace:u.pace||PACE_T}' in src)   # 2026-12-22: 作り直しで変えられるよう tune()(初期値は同じ 1.3倍・毎分150語)を通す
chkP('P 手本を ①に通した声で作る(cloneVoice に渡すのは ref)', 'tts.cloneVoice(ref,{inputSampleRate:rr})' in src and 'tts.cloneVoice(pcm,' not in src)
chkP('P core.js は同じサイトの ../lab/myvoice-en/core.js だけ(script 読みこみ。通信の呼び出しではない)', src.count("new URL('../lab/myvoice-en/core.js',location.href)") == 1 and "document.createElement('script')" in src)
chkP('P 水晶の部分に import( は1つだけ(声を作る部品)', src.count('import(') == 1)
pz = d.get('pz') or {}
cl2 = pz.get('clone') or {}
chk(pz.get('fut') and pz.get('ph') == 'done' and pz.get('pace') == 1 and pz.get('pre') == 1 and pz.get('gen') == 'pocket', 'P 声ができ、①②の両方を通した印がつく', pz)
chk(cl2.get('sr') == 24000 and abs(cl2.get('len', 0) - 124800) <= 1500 and cl2.get('isF32'), 'P ①: 手本は24kHz・元(4秒)の約1.3倍の長さ(約124800サンプル)になって声の部品に渡る', cl2)
chk(pz.get('chunks') == 1 and pz.get('words') == 36, 'P ②: 声は間を足した1本にして残す(36語)', [pz.get('chunks'), pz.get('words')])
chk(148 <= (pz.get('wpm') or 0) <= 152, 'P ②: 話している部分が毎分150語に寄る(速い声は毎分約193語)', pz.get('wpm'))
chk(14000 <= (pz.get('ms') or 0) <= 15000 and abs((pz.get('sec') or 0) * 1000 - (pz.get('ms') or 0)) < 20, 'P ②: 長さ(ms)は実際に残す声の長さ(約14.6秒)', [pz.get('ms'), pz.get('sec')])
chk(pz.get('rates') == [] and pz.get('played') == ['blob:audio/wav'], 'P 鳴らすとき再生は遅くしない(1倍)', pz.get('rates'))
ft = pz.get('fit') or {}
chk(ft.get('newClip') == 1 and ft.get('oldClip') == 0.6 and ft.get('slow') == 1, 'P 以前に作った声(印なし)は、これまでどおり毎分165語をこえたら遅くして鳴らす', ft)
ncd = d.get('nc') or {}
chk(ncd.get('fut') and ncd.get('ph') == 'done' and ncd.get('pace') == 0 and ncd.get('pre') == 0 and ncd.get('cloneSr') == 48000 and ncd.get('cloneLen') == 192000, 'P core.js が読みこめないときだけ、これまでどおり(①②なし)で作れる', ncd)

# ---- Q. 「いらない」でも、あとの国の夢でもう一度聞く(2026-12-16 KING) ----
ro = d.get('reoffer') or {}
chk(ro.get('first') and ro.get('sameCity') is False, 'Q 「いらない」と断った同じ都市では、もう聞かない(同じ都市の2日目に何度も聞かれない)', ro)
chk(ro.get('laterCity') and ro.get('asked') and ro.get('vid') == 'dream_c245', 'Q 次の都市(あとの国)の夢で、賢者がもう一度「ほしいかい？」と聞く(チャンスは1回で終わらない)', ro)
chk(ro.get('noKey') == 'DOH' and ro.get('sameAgain') is False and ro.get('third'), 'Q もう一度断ると、その都市では聞かず、さらに次の都市でまた聞く(何度でも)', ro)

# ---- W. 手紙の声の水晶玉(カールの重ね聞きの代わり。2026-12-16 KING) ----
W = d.get('L') or {}
chk(W.get('ok') and W.get('begin') and W.get('beginAgain') is False and W.get('makingPh') == 'make' and W.get('litWhileMaking') is False, 'W 水晶をもらって水晶の声もある人だけ、手紙の声を裏で作りはじめる(作っている最中の2回目は始めない・できるまで光らない)', W)
cv = W.get('cv') or {}; cvb = W.get('cvb') or {}
chk(W.get('ph') == 'ready' and cv.get('type') == 'audio/wav' and cv.get('text') == W.get('gen', [''])[0] and cvb.get('type') == 'audio/webm' and cvb.get('ms') == 2400, 'W できあがり: アフター(自分の声の英語)と ビフォー(自分の発音)が端末に残り、作った文は読んだ手紙の文そのもの', W)
chk(cv.get('pace') == 1 and cv.get('pre') == 1 and W.get('refSec', 0) >= 4 * 1.3 - 0.4, 'W 今日の水晶の技術で作る: 手本を約1.3倍ゆっくり(手本4秒→約5.2秒)＋間と伸ばし(毎分150語)', [cv, W.get('refSec')])
chk(W.get('futKept'), 'W 最初の水晶の声(宣言)は手紙の声で上書きされない')
chk(W.get('lit') and W.get('litKarl') is False and W.get('litRun') is False, 'W できたらルルが光る(喋っていなくても)。カールの画面・練習の画面では光らない', [W.get('lit'), W.get('litKarl'), W.get('litRun')])
chk(W.get('noEarly') and W.get('noInScene') and W.get('oneTick'), 'W 光りはじめた場面のままでは言わない。場面が切りかわって地図に落ち着くまで、ルルは言わない', [W.get('noEarly'), W.get('noInScene'), W.get('oneTick')])
chk('水晶玉、光ってる！' in W.get('ev', '') and 'この声はAIで作りました' in W.get('ev', ''), 'W 場面が切りかわったあと、ルル「水晶玉、光ってる！」(AIで作った声と表示)', W.get('ev'))
chk(W.get('evBtns') == ['▶声の水晶玉をきく', '▶水晶玉をしまう'] and W.get('evSel') == ['copts', 'copt sel', 'copt'] and W.get('litInOv') is False, 'W 選択肢は ▶声の水晶玉をきく／▶水晶玉をしまう(▶ は選んでいる行だけ・最初は先頭)。出ているあいだ光は消える', W.get('evBtns'))
chk(W.get('played') == ['blob:audio/webm', 'blob:audio/wav'] and W.get('menuAgain') == W.get('evBtns'), 'W 「きく」: ビフォー(自分の発音)→アフター(自分の声のネイティブ発音)を続けて鳴らし、終わったらまた2択', W.get('played'))
af = W.get('after') or {}
chk(af.get('ov') is False and af.get('cv') and af.get('cvb') and af.get('cl') and af.get('lit') is False and af.get('futKept') and af.get('jaKept') and W.get('afterNoEvent'), 'W 「しまう」: 手紙の声(ビフォー・アフター)をその場で消す。水晶本体(日本語の声・宣言の声)は残る・もう光らない', af)
chk(W.get('net') == [] and W.get('netCalls') == 0, 'W 声を外へ出さない: 手紙の声の作る・聞く・消すで通信の呼び出しが0回', [W.get('net'), W.get('netCalls')])
fl = W.get('fail') or {}
chk(W.get('fBegin') and fl.get('cl') and fl.get('cv') and fl.get('cvb') and fl.get('lit') is False and fl.get('ov') is False and fl.get('fut') and fl.get('again'), 'W 作れなかったら何も言わず捨てる(光らない・ルルも言わない・聞かせない)。水晶の声は残り、次の機会にまた作れる', fl)
nn = W.get('none') or {}
chk(nn.get('noGot') is False and nn.get('kid') is False and nn.get('noFut') is False and nn.get('emptyRec') is False and nn.get('noText') is False and nn.get('gen') == 0, 'W 水晶をもらっていない・16さい未満・水晶の声がまだない・録音が空・文が空なら、何も作らない(声のしくみも読みこまない)', nn)
cr = W.get('clear') or {}; cr2 = W.get('clear2') or {}
chk(cr.get('cv') and cr.get('cvb') and cr.get('cl') and cr.get('ja') and cr.get('lit') is False, 'W 作っている途中に「水晶を消す」: あとから届いた声も残さない', cr)
chk(cr2.get('had') and cr2.get('cv') and cr2.get('cvb') and cr2.get('cl'), 'W できたあとにポケットの「水晶を消す」: 手紙の声も消える', cr2)
rs = W.get('resume') or {}
chk(rs.get('cl') and rs.get('cvb'), 'W 作っている途中でアプリを閉じたら、次に開いたとき続けず捨てる(次の機会に回す)', rs)
src = rd('tour-src/crystal.js'); a6 = src.index('(6) 手紙の声の水晶玉'); b6 = src.index('(5) ルルのポケット', a6)
chk(not re.search(r'fetch\(|XMLHttpRequest|sendBeacon|WebSocket', src[a6:b6]), 'W 手紙の声の部分に通信の呼び出しが無い')
chk(not re.search(r'録音|テスト|測定', W.get('ev', '') + ''.join(W.get('evBtns', []))), 'W 画面に「録音」「テスト」「測定」が出ない')

# N: 水晶がなかなか聞けない(2026-12-16 KING 実機「カバンの中で光をためている」のまま、ポケットに聞くボタンがない)
N = d.get('pocket1216') or {}
nr = N.get('ready') or {}
chk('いま: 光っている(できあがり)' in nr.get('text', '') and nr.get('buttons') == ['▶ 水晶をきく', '水晶をしまう', '水晶を消す'], 'N できあがっていれば、地図の知らせの前でも ポケットに「▶ 水晶をきく」', nr.get('buttons'))
chk(nr.get('played') == ['blob:audio/wav'] and nr.get('bag') == 1 and nr.get('noBagAfter'), 'N ポケットで聞くと自分の声の英語が流れ、あとで地図の「ポケットが光ってる」は重ねて出さない', nr)
nw = N.get('work') or {}
chk(re.search(r'声のしくみを読みこんでいます\s*\d+%', nw.get('text', '')) and 'できあがると、ここに「▶ 水晶をきく」が出ます' in nw.get('text', '') and nw.get('buttons') == ['とじる', '水晶を消す'], 'N 作っている途中は ％ と「できあがるとここで聞ける・裏で作りつづける」を出す', nw.get('text'))
chk(N.get('hiddenPh') == 'load', 'N 画面が消えている・裏にいる時間は「止まった」と数えない')
ns = N.get('stall') or {}
chk(ns.get('ph') == 'fail' and ns.get('why') == 'stall' and 17 <= (ns.get('ticks') or 0) <= 19 and ns.get('destroyed') == 1 and ns.get('mk') is None, 'N 見えているあいだ約3分なにも進まなければ、止まった部品を閉じて「作れなかった」にする(待ちつづけない)', ns)
chk('止まったまま' in ns.get('text', '') and '夢で賢者が もういちど' in ns.get('text', '') and ns.get('quiet') == 1 and ns.get('bag') == 1, 'N 作れなかったら ポケットに理由と「次にホテルで眠ると夢で賢者がもういちど」(賢者の声での代用はしない)', ns.get('text'))
chk(ns.get('due') and ns.get('dream') == 'dream_c245r', 'N 作れなかったあと、次の夢は賢者の「もういちどチャレンジ」', [ns.get('due'), ns.get('dream')])
nst = N.get('start') or {}
chk(nst.get('imported') == 1 and nst.get('ph') == 'done' and nst.get('buttons') == ['▶ 水晶をきく', '水晶をしまう', '水晶を消す'] and nst.get('seen', 0) >= 5 and nst.get('mono'), 'N 声はあるのに作っていなかったら、ポケットで作りはじめ、％は戻らず、できたらその場で「水晶をきく」に変わる', nst)
src = rd('tour-src/crystal.js')
chk('setInterval(tick,700)' in src and 'setInterval(letterTick,700)' in src, 'N 地図に約1.4秒いれば知らせる(前は約4秒・すぐ次を押すと来なかった)。カールの水晶玉の知らせも同じ')
chk("STORE!==true&&n++<75" in src and "STORE===null&&!ready()&&!working()" in src, 'N 開いた直後に端末の中を読みおえる前に「作れなかった」と決めない(続きから作る・ポケットも待つ)')
chk('if(LTTS)LTTS.destroy()' in src, 'N 手紙の声(カール)を5分であきらめたら、止まった部品を閉じる(メモリに残さない)')
chk('playSage' not in src[src.index('function make('):src.index('function why2jp')], 'N 作れなかったときに賢者の声で代用しない')

print('\n' + ('全部OK' if not bad else 'NG %d件: %s' % (len(bad), bad)))
sys.exit(1 if bad else 0)
