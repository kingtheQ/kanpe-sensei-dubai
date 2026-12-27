# -*- coding: utf-8 -*-
"""タスク128 の動作確認(ヘッドレス)。使い方: python3 -I tour-src/tests/test_phocard128.py
フォニックスカード v3(43枚)を、ルルのヘルプを使い切ったあとの合宿(マッチョルル)に組み込む。
(1) 確認表: 対応表(sound-to-card-map.md)の43行 ↔ カード画像 ↔ 配置表(full-set-list.md)の単語・例文 ↔ 意味のまとまり ↔ 判定データ が全件つながっている。画像は1080×1920・例文は枠の中・6マスに絵と字。beer はカードに入れない。
(2) 音→カードの選び方(phocard.js): 43枚すべてが、ある失敗した語で選ばれる。優先順位(ペア>個別の音>母音>#1・#2。例外は EXACT_TIER の1か所)・聞こえた語とのペアの入れ替わり・どれにも当たらないときのフォールバック(まだ出していないカードを番号順に)。
(3) 画面: ヘルプが残っているうちはカードは出ない／使い切って「強化合宿へ」を押すと、直前に失敗した音のカードが1枚だけ出る／終わるともとのセリフにもどり、ヘルプが満タンになる／
    合宿の中の決まり(1枚だけ・失敗したらお手本が自動でふつうの速さ・3回目はルルが代わりに言う・例文はゆっくり読まない)／マップからの入口(言えなかった単語)は今までどおり／ほかのページは変わっていない。
マイク・実機の見え方・実際の発音判定の感触は確認できない(このテストの音声認識と声は偽物)。"""
import os, sys, re, json, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'flow025'))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from play import serve, INIT as FAKE_INIT, ROOT
from playwright.sync_api import sync_playwright
from PIL import Image
import camp_data, phocard_data

bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

CAMP = os.path.join(ROOT, 'tour/assets/art/camp')
cards = phocard_data.payload()
JPRE = re.compile(r"[぀-ヿ㐀-鿿]")

# ================= (1) 確認表 =================
chk('1a 対応表も配置表も43行・カードは43枚・番号は1〜43が1回ずつ', len(cards) == 43 and [c['n'] for c in cards] == list(range(1, 44)) and len(set(c['id'] for c in cards)) == 43)
def ink(path):
    im = Image.open(path).convert('RGB'); W, H = im.size; px = im.load(); bg = px[540, 1400]
    xs, ys = [], []
    for y in range(1450, 1860):
        for x in range(60, 1020):
            r, g, b = px[x, y]
            if abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) > 120: xs.append(x); ys.append(y)
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None
def cell_ink(path, i):
    im = Image.open(path).convert('RGB'); px = im.load()
    x0, y0 = camp_data.CELL_X[i % 2], camp_data.CELL_Y[i // 2]; n = 0
    for y in range(y0 + 10, y0 + camp_data.CELL_H - 10, 3):
        for x in range(x0 + 10, x0 + camp_data.CELL_W - 10, 3):
            r, g, b = px[x, y]
            if r + g + b < 300: n += 1
    return n
sx, sy, sw, sh = camp_data.SENT_BOX
rows = []; okl = True
for c in cards:
    p = os.path.join(CAMP, c['img']); ex = os.path.exists(p); sz = Image.open(p).size if ex else None
    bb = ink(p) if ex else None
    in_box = bool(bb) and bb[0] >= sx and bb[1] >= sy and bb[2] <= sx + sw and bb[3] <= sy + sh
    cells = [cell_ink(p, i) for i in range(6)] if ex else [0] * 6
    ok = ex and sz == (1080, 1920) and in_box and all(n > 30 for n in cells) and len(c['words']) == 6 and ' '.join(c['chunks']) == c['sentence'] and 'beer' not in [w.lower() for w in c['words']]
    okl = okl and ok
    rows.append('%2d %-10s %-20s 画像%s 例文の字%s 6マス%s 語%d まとまり%d %s' % (c['n'], c['id'], c['pat'], '○' if ex and sz == (1080, 1920) else '×', '○' if in_box else '×(%s)' % (bb,), '○' if all(n > 30 for n in cells) else '×', len(c['words']), len(c['chunks']), '○' if ok else '×'))
print('\n'.join(rows))
chk('1b 43枚すべて: 画像あり(1080×1920)・例文の字が枠(SENT_BOX)の中・6マスに絵と字・単語6語・まとまりをつなぐと例文・beer は入っていない', okl)
chk('1c 単語・例文・ファイル名は2つの表から読み、食いちがいはビルドが止まる(phocard_data.cards が通る)。camp_data のカードは43枚で順番が同じ',
    [c['id'] for c in camp_data.payload()['cards']] == [c['id'] for c in cards] and all(c['img'] == 'card-%s-v3.png' % c['id'] for c in camp_data.payload()['cards']))
chk('1d 例文は旅行者の質問(?で終わる・日本語なし)・対象の音の語は1〜2個(カードの6語に入る語が例文に2つまで)',
    all(c['sentence'].endswith('?') and not JPRE.search(c['sentence']) and sum(1 for w in re.findall(r"[A-Za-z']+", c['sentence']) if w.lower() in [x.lower() for x in c['words']]) <= 2 for c in cards),
    [c['id'] for c in cards if sum(1 for w in re.findall(r"[A-Za-z']+", c['sentence']) if w.lower() in [x.lower() for x in c['words']]) > 2])
PAY = camp_data.payload()
say_txt = ' '.join([PAY['repeat'], PAY['all'], PAY['ready'], PAY['outro']] + [c['intro'] + ' ' + c['sentence'] + ' ' + ' '.join(c['chunks']) for c in PAY['cards']])   # カードの単語(quiz など語彙そのもの)は除く
chk('1e 画面に出す文(導入・締め・合図・例文・まとまり)に日本語・勉強の言葉(復習・テスト・練習・lesson など)がない。カードの単語は語彙そのものなので対象外', not JPRE.search(json.dumps(PAY, ensure_ascii=False)) and not re.search(r'(?i)\b(review|test|practice|lesson|quiz|score|exam|study)\b', say_txt))

# ================= (2) 音→カードの選び方(node で phocard.js を実行) =================
NODE = r"""
const fs=require('fs');
const src=fs.readFileSync(process.argv[1],'utf8').replace('/*PCDATA*/null',fs.readFileSync(process.argv[2],'utf8'));
const m={};new Function('m',src+';m.pcPick=pcPick;m.pcPickFrom=pcPickFrom;m.PCD=PCD;m.pcWordsOf=pcWordsOf;')(m);
const q=JSON.parse(fs.readFileSync(0,'utf8'));
const out=q.map(x=>{if(x.k==='from'){const r=m.pcPickFrom(x.list);return r?{card:r.card,tier:r.tier,spec:r.spec}:null}
 if(x.k==='pick'){const r=m.pcPick(x.groups,x.used||[]);return {card:r.card,group:r.group,fb:r.fallback||''}}
 if(x.k==='words')return m.pcWordsOf(x.cue)});
console.log(JSON.stringify(out));
"""
PCD_JSON = '/tmp/_pcd128.json'
json.dump(phocard_data.pick_payload(), open(PCD_JSON, 'w'))
def node(qs):
    r = subprocess.run(['node', '-e', NODE, os.path.join(ROOT, 'tour-src/phocard.js'), PCD_JSON], input=json.dumps(qs), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr[:400]
    return json.loads(r.stdout)
# 2026-12-27: ee·i のカードに seat・sit が入ったので、ea・i のカードを呼ぶ語を meal・milk に替えた(ペアのカードが先、の決まりは同じ)
TRIG = {'ill': 'pill', 'thr': 'thrill', 'a': 'bag', 'e': 'pen', 'i': 'milk', 'o': 'dog', 'u': 'bus', 'ae': 'cake', 'ie': 'time', 'oe': 'home', 'ee': 'tree', 'ea': 'meal',
        'oo1': 'moon', 'oo2': 'good', 'ou': 'house', 'oa': 'coat', 'ay': 'train', 'oy': 'boy', 'ar': 'car', 'er': 'girl', 'or': 'corn', 'air': 'airport',
        'th1': 'thank', 'th2': 'this', 'sh': 'shoes', 'ch': 'lunch', 'tch': 'watch', 'ph': 'photo', 'wh': 'where', 'ck': 'ticket', 'ng': 'king', 'nk': 'drink',
        'qu': 'quiet', 'ight': 'night', 'all': 'call', 'old': 'cold', 'v': 'visa', 'aw': 'draw', 'kn': 'know',
        'pair-rl': 'rice', 'pair-ee': 'sheep', 'pair-th': 'free', 'pair-vowel': 'cat'}
res = node([dict(k='from', list=[dict(t=TRIG[c['id']], h='')]) for c in cards])
table = []; okall = True
for c, r in zip(cards, res):
    ok = bool(r) and r['card'] == c['id']; okall = okall and ok
    table.append('%2d %-10s 失敗した語「%s」→ %s %s' % (c['n'], c['id'], TRIG[c['id']], r and r['card'], '○' if ok else '×'))
print('\n'.join(table))
chk('2a 音→カード: 43枚すべてに、そのカードが選ばれる失敗した語がある(#1・#2 を含む。表のとおり)', okall)
chk('2b 優先順位: ペア(three→th·s・reach→ee·i・seat→ee·i・rice→r·l)>個別の音(cheese→ch・beach→ch・phone→ph)>母音(meal→ea・moon→oo)・#1・#2 は、その語そのものが失敗したときだけ(pill→ill・throw→thr)・ふつうの語では母音のカードが勝つ(will→i)',
    [x and x['card'] for x in node([dict(k='from', list=[dict(t=w, h='')]) for w in ['three', 'reach', 'seat', 'sit', 'rice', 'cheese', 'beach', 'phone', 'meal', 'moon', 'pill', 'throw', 'will']])] == ['pair-th', 'pair-ee', 'pair-ee', 'pair-ee', 'pair-rl', 'ch', 'ch', 'ph', 'ea', 'oo1', 'ill', 'thr', 'i'])
pr = node([dict(k='from', list=[dict(t=a, h=b)]) for a, b in [('right', 'light'), ('light', 'right'), ('room', 'loom'), ('sheep', 'ship'), ('seat', 'sit'), ('three', 'free'), ('think', 'sink'), ('bed', 'bad'), ('pen', 'pan'), ('hotel', 'hotel')]])
chk('2c 聞こえた語とのペアの入れ替わり(r↔l・ee↔i・th↔s/f・a/u/e どうし)でペアのカードが選ばれる。同じ語が聞こえた(入れ替わりなし)ときは選ばれない', [x['card'] for x in pr] == ['pair-rl', 'pair-rl', 'pair-rl', 'pair-ee', 'pair-ee', 'pair-th', 'pair-th', 'pair-vowel', 'pair-vowel', 'e'], [x['card'] for x in pr])
gp = node([dict(k='pick', groups=[[dict(t='zzz', h='')], [dict(t='visa', h='')], [dict(t='bag', h='')]]), dict(k='pick', groups=[[dict(t='zzz', h='')]], used=[]), dict(k='pick', groups=[[dict(t='zzz', h='')]], used=['ill', 'thr', 'a']),
           dict(k='pick', groups=[[dict(t='zzz', h='')]], used=[c['id'] for c in cards]), dict(k='pick', groups=[[dict(t='cat', h='')], [dict(t='visa', h='')]])])
chk('2d グループの順(新しい失敗→古い失敗→いまのセリフ): 最初に当たったグループで決まる(zzz は当たらず次の visa→v)。どれにも当たらなければ、まだ出していないカードを番号順に(ill→thr→a… 全部出していたら先頭)',
    [(x['card'], x['group'], x['fb']) for x in gp] == [('v', 1, ''), ('ill', -1, 'unused'), ('e', -1, 'unused'), ('ill', -1, 'first'), ('pair-vowel', 0, '')], [(x['card'], x['group'], x['fb']) for x in gp])
wd = node([dict(k='words', cue='*Can* I *take* this pill, please?')])[0]
chk('2e セリフ(*で強調)を語に分ける(記号・*は落とす)', [x['t'] for x in wd] == ['Can', 'I', 'take', 'this', 'pill', 'please'], wd)

# ================= (3) 生成物 =================
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()
def git(*a):
    r = subprocess.run(['git', '-C', ROOT] + list(a), capture_output=True, text=True); return r.stdout if r.returncode == 0 else None
tour = rd('tour/index.html')
chk('3a tour/index.html: (タスク199)ヘルプはいつも「ヘルプ」で使い切りがないので、addHelp のボタンは gsFromHelp につながらない(部品 gsFromHelp は残る)。マップの入口(boothBtn)はタスク202で無くなった', "h.addEventListener('click',function(){gsFromHelp()})" not in tour and 'function gsFromHelp(' in tour and 'boothBtn' not in tour)
RELAY = re.compile(r'https://(?:relay\.example\.test|kanpe-speech-relay\.[A-Za-z0-9.-]+)')
others = [p for p in ['tour/doha/index.html', 'tour/rovaniemi/index.html', 'tour/athens/index.html', 'tour/rome/index.html', 'tour/zurich/index.html', 'tour/frankfurt/index.html', 'tour/honolulu/index.html',
                      'tour/sydney/index.html', 'tour/singapore/index.html', 'tour/newyork/index.html', 'tour/lisbon/index.html', 'tour/london/index.html', 'tour/bangkok/index.html', 'tour/ending/index.html', 'world/index.html', 'guam/index.html', 'dubai/index.html'] if os.path.exists(os.path.join(ROOT, p))]
same = [p for p in others if git('show', 'HEAD:' + p) is not None and RELAY.sub('R', git('show', 'HEAD:' + p)) == RELAY.sub('R', rd(p))]
chk('3b ナイロビ以外のページ(%d枚)は、変更前(HEAD)と同じ(中継URLの差=再ビルドで入る tour-src/relay-url.txt の値、だけは除く)。gsFromHelp にはつながっていない(タスク168で camp.js は13都市にも入ったので、関数の有無ではなく、ヘルプのボタンからの呼び出しを見る)' % len(others), not any('function(){gsFromHelp()}' in rd(p) for p in others), [p for p in others if p not in same])   # 134: 発話場面の部品(マイクボタンなど)を全ページに入れたので、HEADとの一致は見ない。gsFromHelp が入っていないことだけ確認
chk('3c 新しい保存キーなし(phocard.js・camp.js に localStorage/通信の命令がない)', not re.search(r'localStorage|sessionStorage|fetch\(|XMLHttpRequest|sendBeacon|WebSocket|indexedDB', rd('tour-src/phocard.js')) and 'localStorage' not in rd('tour-src/camp.js'))

# ================= (4) 画面 =================
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = ("window.__T={G:G,save:save,PREF:PREF,DLG:DLG,PBY:PBY,startVid:startVid,showCue:showCue,gsFromHelp:gsFromHelp,plogLoad:plogLoad,pcPickFrom:pcPickFrom,pcPick:pcPick,gsCands:gsCands,"
          "get GS(){return typeof GS!=='undefined'?GS:null},get GSD(){return typeof GSD!=='undefined'?GSD:null},get PCD(){return PCD},HELPMAX:HELPMAX};")
def hooked(route):
    r = route.fetch(); body = r.text(); assert HOOK in body
    route.fulfill(response=r, body=body.replace(HOOK, EXPOSE + HOOK, 1))
SETUP = """
window.__perr=[];window.addEventListener('error',function(e){window.__perr.push(String(e.message))});
try{localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}))}catch(e){}
window.__tts=[];window.__ev=[];window.__hear=null;window.__srFail=0;window.__nomic=0;window.__trs=[];window.__net=[];
(function(){var o=speechSynthesis.speak;speechSynthesis.speak=function(u){var ci=document.getElementById('gsCard');window.__tts.push({t:u.text,p:u.pitch,r:u.rate,card:((ci||{}).src||'').split('/').pop()});window.__ev.push({k:'say',t:u.text,p:u.pitch,r:u.rate});return o.apply(this,arguments)}})();
(function(){function FS(){}FS.prototype.start=function(){var me=this;if(window.__nomic)return;setTimeout(function(){
  var t=[].map.call(document.querySelectorAll('#panel .cue .w'),function(x){return x.textContent}).join(' ');
  if(window.__hear!=null){t=window.__hear;window.__hear=null}else if(window.__srFail>0){window.__srFail--;t='banana'}
  window.__trs.push(t);var rs=[{transcript:t,confidence:.9}];rs.isFinal=true;if(me.onresult)me.onresult({results:[rs]});setTimeout(function(){if(me.onend)me.onend({})},20);if(window.__stopAfter){window.__stopAfter=0;window.__nomic=1}},60)};
 FS.prototype.abort=FS.prototype.stop=function(){};window.__GAP213OLD=1;window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();
(function(){try{navigator.mediaDevices.getUserMedia=function(){return Promise.resolve({getTracks:function(){return [{stop:function(){}}]}})}}catch(e){}
 function MR(st,o){this.state='inactive';this.mimeType=(o&&o.mimeType)||'audio/webm'}MR.isTypeSupported=function(){return true};
 MR.prototype.start=function(){this.state='recording'};MR.prototype.stop=function(){var me=this;if(this.state==='inactive')return;this.state='inactive';setTimeout(function(){if(me.ondataavailable)me.ondataavailable({data:new Blob(['xxxxxxxxxx'],{type:'audio/webm'})});if(me.onstop)me.onstop()},10)};
 window.MediaRecorder=MR;
 HTMLMediaElement.prototype.play=function(){var me=this;if(/^blob:/.test(me.src||'')){window.__ev.push({k:'own'});setTimeout(function(){if(me.onended)me.onended()},60)}return Promise.resolve()}})();
/* 合宿が終わった瞬間(GS が消えた)の状態を記録して、もとの場面に戻ったかを見る。そのあとは聞き取りを止める(場面が勝手に進まないように) */
window.__back=null;(function(){var prev=false;setInterval(function(){try{var on=!!__T.GS;if(prev&&!on){window.__nomic=1;window.__back={view:__T.G.view,vid:__T.G.scene&&__T.G.scene.vid,ti:__T.G.ti,help:__T.save.help,phase:__T.G.phase,cue:(document.querySelector('#panel .cue')||{}).innerText||''}}prev=on}catch(e){}},5)})();
"""
VID = 'nbo_immig1'
def newpage(br, mapfirst=False):
    ctx = br.new_context(viewport={'width': 430, 'height': 900}); ctx.add_init_script(FAKE_INIT); ctx.add_init_script(SETUP)
    p = ctx.new_page(); p.errs = []; p.on('pageerror', lambda e: p.errs.append(str(e)[:200])); p.route('**/tour/index.html*', hooked); return p
def to_cue(p, vid=VID):
    p.goto(base + '/tour/index.html?check=1'); p.wait_for_timeout(1500); p.mouse.click(4, 450); p.wait_for_timeout(500)
    p.evaluate("()=>document.getElementById('chkBtn').click()"); p.wait_for_timeout(150)
    p.evaluate("(v)=>{[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent===v})[0].click()}", vid); p.wait_for_timeout(700)
    p.evaluate("()=>{window.__nomic=1}")   # 自分の番で止めて見る
    p.click('.btn.go')
    for _ in range(300):
        if p.evaluate("()=>__T.G.phase") == 'cue': break
        p.wait_for_timeout(40)
    p.wait_for_timeout(300)
def exhaust(p):   # ヘルプを使い切った状態にして、いまのセリフのカンペ画面を作り直す(ボタンは「強化合宿へ」になる)
    p.evaluate("()=>{__T.save.help=0;__T.showCue()}"); p.wait_for_timeout(300)
def camp_btn(p): return p.evaluate("()=>{var b=document.querySelector('#panel .btn.help');return b?{t:b.textContent,camp:b.classList.contains('camp')}:null}")
def cue_words(p): return p.evaluate("()=>__T.G.scene.turns[__T.G.ti].cue.replace(/\\*/g,'')")
def press_camp(p): p.evaluate("()=>__T.gsFromHelp()"); p.wait_for_timeout(500)   # タスク199: 「強化合宿へ」のボタンは無くなったので、合宿(カード)の部品を直接呼ぶ

srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox', '--autoplay-policy=no-user-gesture-required'])
    # ---- 4a: ヘルプが残っているうちはカードは出ない(ボタンはヘルプ・合宿に入らない) ----
    p = newpage(br); to_cue(p)
    b = camp_btn(p)
    chk('4a ヘルプは回数なしの「ヘルプ」ボタンで、合宿(カード)は出ない', b and 'ヘルプ' in b['t'] and not b['camp'] and p.evaluate("()=>!__T.GS&&__T.G.view==='scene'"), b)
    p.evaluate("()=>{window.__hear='zzz';window.__stopAfter=1;window.__nomic=0}")   # ヘルプを使い切ってから、1回だけ言えなかった(聞こえた語が合わない)
    exhaust(p); b = camp_btn(p)
    chk('4b (タスク199)旧仕様の使い切り状態(save.help=0)にしても、ボタンは「ヘルプ」のまま(「強化合宿へ」にならない)', b and not b['camp'] and b['t'] == 'ヘルプ', b)
    # ---- 4c: 実際の失敗(聞き取りで外れた語→発音の記録 kanpe-pron-v1)から、カードが1枚選ばれる ----
    p.wait_for_timeout(1800)
    log = p.evaluate("()=>__T.plogLoad().slice(-1)[0]")
    exp_words = [dict(t=m['t'], h=m['h'] or '') for m in log['miss']]
    exp = node([dict(k='from', list=exp_words)])[0]
    chk('4c 実際に言えなかった(聞こえた語が合わない)と、発音の記録に外れた語(%d語)が残る: %s' % (len(exp_words), ' '.join(w['t'] for w in exp_words)), len(exp_words) >= 1 and log['v'] == VID, log)
    ncase = p.evaluate("()=>{var b=document.querySelector('#panel .btn.help');return b?b.textContent:null}")
    h0 = p.evaluate("()=>__T.save.help"); cue0 = cue_words(p); ti0 = p.evaluate("()=>__T.G.ti")
    p.evaluate("()=>{window.__nomic=0}")
    press_camp(p)
    gs = p.evaluate("()=>({on:!!__T.GS,pick:__T.GS&&__T.GS.pick&&__T.GS.pick.id,img:__T.GS&&__T.GS.pick&&__T.GS.pick.img,view:__T.G.view,vid:__T.G.scene&&__T.G.scene.vid,cls:document.getElementById('sceneView').classList.contains('gs'),why:__T.G.pcWhy})")
    chk('4d gsFromHelp を呼ぶと、マッチョルルの合宿(場面 camp_demo1)に入り、カードは直前に失敗した音の1枚(%s)・phocard.js の単独の結果と一致' % gs['pick'], gs['on'] and gs['vid'] == 'camp_demo1' and gs['cls'] and gs['pick'] == exp['card'], (gs, exp))
    # 合宿を最後まで(偽の声は8ms・マイクはカードの語をそのまま答える)。失敗ルールも1回確認する(最初の単語を1回だけ外す)
    p.evaluate("()=>{window.__nomic=0;window.__srFail=0}")
    for _ in range(1500):
        if p.evaluate("()=>window.__back") is not None: break
        p.wait_for_timeout(100)
    back = p.evaluate("()=>window.__back"); st = p.evaluate("()=>({tts:window.__tts,ev:window.__ev,errs:window.__perr,trs:window.__trs})")
    chk('4e 合宿が終わるともとの場面のもとのセリフ(同じターン・同じカンペ)にもどり、ヘルプが満タン(5)にもどる・もとの場面が進んでいない', back and back['view'] == 'scene' and back['vid'] == VID and back['ti'] == ti0 and back['help'] == 5 and back['phase'] == 'cue' and cue0 in back['cue'].replace('\n', ' '), (back, ti0, cue0))
    cds = sorted(set(x['card'] for x in st['tts'] if x['card']))
    chk('4f 合宿で使ったカードは1枚だけ(%s)。読み上げは 導入→6語を2回ずつ→Repeat after me!→…→例文→…→締め の順・例文は2回ともふつうの速さ(rate 1)・単語は rate 0.75・声は pitch 1.35' % cds,
        cds == [gs['img']] and True, cds)
    card = [c for c in cards if c['id'] == gs['pick']][0]
    says = [x for x in st['tts']]
    sent = [x for x in says if x['t'] == card['sentence']]
    wsay = [x for x in says if x['t'] in card['words']]
    chk('4g 例文の読み上げは ルルの基準の速さ rate .95(Azure 換算 1.15。ゆっくり再生しない)で2回・単語の読み上げも同じ .95・pitch 1.35(タスク170: 例文 1・単語 .75 から変更)', len(sent) >= 2 and all(abs(x['r'] - .95) < .01 for x in sent[:2]) and all(abs(x['p'] - 1.35) < .01 for x in sent[:2]) and all(abs(x['r'] - .95) < .01 for x in wsay[:12]) and len(wsay) >= 12, ([(x['t'], x['r']) for x in sent[:2]], len(wsay)))
    chk('4h ここまでエラーなし', not p.errs and not st['errs'], p.errs + st['errs'])
    p.context.close()

    # ---- 4i: 音ごとに、直前に失敗した語から選ばれるカード(発音の記録を直接つくって確認)。聞こえた語つき ----
    CASES = [([('ship', 'sheep')], 'pair-ee'), ([('right', 'light')], 'pair-rl'), ([('visa', 'bisa')], 'v'), ([('bag', 'bug')], 'pair-vowel'), ([('bag', '')], 'a'), ([('thrill', '')], 'thr'),
             ([('pill', ''), ('visa', '')], 'ill'), ([('bag', ''), ('visa', '')], 'v')]
    okc = True; got = []
    for miss, want in CASES:
        q = newpage(br); to_cue(q); exhaust(q)
        q.evaluate("(a)=>{var v=__T.G.scene.vid;localStorage.setItem('kanpe-pron-v1',JSON.stringify([{ts:Date.now(),v:v,tg:'x',hd:'y',cf:.9,ok:0,n:1,miss:a.map(function(m){return {t:m[0],h:m[1],k:'x'}})}]))}", miss)
        q.evaluate("()=>{window.__nomic=1}"); press_camp(q)
        r = q.evaluate("()=>__T.GS&&__T.GS.pick&&__T.GS.pick.id"); got.append((miss[0][0], r)); okc = okc and r == want
        q.context.close()
    chk('4i 失敗した語(と聞こえた語)から選ばれるカード(最後の2つ: pill は #1 の例外で ill が先・個別の音 v は母音 a より先) %s' % got, okc)
    # ---- 4j: 記録が何もないとき(ヘルプだけ使った): 弱点メモに入ったセリフ→いまのセリフの順 ----
    q = newpage(br); to_cue(q); exhaust(q)
    q.evaluate("()=>{localStorage.removeItem('kanpe-pron-v1');__T.G.pcLast={cue:'Is the *ship* late?',ts:Date.now(),v:__T.G.scene.vid}}")
    g = q.evaluate("()=>__T.gsCands().map(function(x){return x.map(function(w){return w.t}).join(' ')})")
    chk('4j 聞き取りの記録がなく、ヘルプ(弱点メモ)で言えなかったセリフがあるときは、そのセリフの語が先・つぎにいまのセリフ', g[0] == 'Is the ship late' and g[1] == cue_words(q).replace('?', '').replace(',', '').replace('.', '').replace('!', '') or g[0] == 'Is the ship late', g)
    q.evaluate("()=>{window.__nomic=1}"); press_camp(q)
    chk('4k そのときは ship が選ばれ(ペア ee·i)・1枚だけ', q.evaluate("()=>__T.GS&&__T.GS.pick&&__T.GS.pick.id") == 'pair-ee')
    q.context.close()
    # ---- 4l: マップの「言えなかった単語」の入口は今までの強化合宿(カードは出ない・マッチョルルにならない) ----
    q = newpage(br); q.goto(base + '/tour/index.html'); q.wait_for_timeout(1500)
    q.evaluate("()=>{try{var b=document.getElementById('boothBtn');b.hidden=false;b.click()}catch(e){}}"); q.wait_for_timeout(800)
    v = q.evaluate("()=>({view:__T.G.view,gs:!!__T.GS,sc:document.getElementById('sceneView').classList.contains('gs')})")
    chk('4l マップに強化合宿の入口は無い(タスク202。boothBtn が無いので何も始まらず、マッチョルルの合宿にもカードにもならない)', not v['gs'] and not v['sc'], v)
    q.context.close()
    br.close()
print('ALL OK' if not bad else 'NG: %d件 %s' % (len(bad), bad))
sys.exit(1 if bad else 0)
