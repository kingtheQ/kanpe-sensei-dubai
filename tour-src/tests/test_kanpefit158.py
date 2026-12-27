# -*- coding: utf-8 -*-
"""タスク158: カンペのはみ出しを機械で数える(全ページ・全場面・全ての発話ターン)。ヘッドレス。画面 390×780(既定)。
使い方: python3 -I tour-src/tests/test_kanpefit158.py [--mode chips|mic|both] [--big] [--vp 390x780] [--pages tour/,tour/london/] [--only vid,vid] [--out FILE.json]
  --mode chips: 単語タップ(こえを ださない モード。既定)。mic: マイクで話す(音声認識は何も返さない偽物。カードの見た目だけを測る)。both=両方
    2026-12-26: 場面が増えて両方で約1,460〜1,484秒かかり、時間切れ(1,500秒)に当たった。mic は test_kanpefit158_mic.py に分けた(測る中身は同じ。CI では2本とも回る)
  --big: 設定の「大きい文字」。  --root DIR: 別の作業ツリーを配信して測る(着手前の main と比べる用)
数え方: チェックモード(?check=1)の場面一覧にある場面を1つずつ開き、場面の全ての発話ターンを1つずつカンペの画面(showCue)にして測る。
  ▶選択肢のある番は「選ぶ画面」と「選んだあと(全ての選択肢)」、券などで言い分けのある番(cueBy)はその全部も測る。
はみ出し(1件=1つの番の1つの見た目):
  上で切れる      … カンペの語がカードの上端より上にある(1行目が切れる)
  下へはみ出す    … カードがスクロールできないのに、語がカードの中身の枠(下の余白の上)より下にある
  文字が小さい    … カンペの語が 16px 未満(読みやすさの下限)
  カンペの字と重なる … 右上の「カンペ」の字と語が重なる
  マイクと重なる  … カードの右下の大きなマイク(#micFab)と語が重なる
  チップが画面外 / ヘルプが画面外 / ボタンが画面外 … 最初の時点で 390×780 の外にある
  ページが縦に伸びる … 画面全体がスクロールしないと見えない
スクロールできるカード(下限の大きさでも入らない文)は、最初に1行目がカードの上端にあり、カードの中だけを動かして全文を読めることを合格とする。
ゲーム本体のファイルは書き換えない(配信時に状態を読む窓を足すだけ)。"""
import os, sys, json, re, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import harness
from harness import serve, launch, INIT, Probe, sync_playwright
harness.EXPOSE = harness.EXPOSE[:-2] + (",showCue:function(){return showCue()},showMap:function(){try{return showMap()}catch(e){}},"
                                         "startAny:function(v){var P=PBY.ticket||PBY[Object.keys(PBY)[0]];return startVid(P,v,'ev')},get DLGK(){return Object.keys(DLG).filter(function(k){return JSON.stringify(DLG[k]).indexOf(String.fromCharCode(34)+'y'+String.fromCharCode(34)+':')>=0})},"
                                         "winRun:function(){try{voiceSetConsent(false)}catch(e){}try{return winRun()}catch(e){return 'E'+e}},"
                                         "gsAsk:function(it){return gsAsk(it)},gsStar:function(s){return gsStar(s)},get GSD(){try{return GSD}catch(e){return null}},"
                                         "stopAll:function(){try{clearTimers()}catch(e){}try{stopSay()}catch(e){}}};")
PAGES = ['tour/', 'tour/doha/', 'tour/rovaniemi/', 'tour/athens/', 'tour/rome/', 'tour/zurich/', 'tour/frankfurt/', 'tour/london/',
         'tour/lisbon/', 'tour/newyork/', 'tour/honolulu/', 'tour/sydney/', 'tour/singapore/', 'tour/bangkok/']
def arg(k, d=None): return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
if arg('--pages'): PAGES = arg('--pages').split(',')
ONLY = set(arg('--only').split(',')) if arg('--only') else None
MODES = {'chips': [1], 'mic': [0], 'both': [1, 0]}[arg('--mode', 'chips')]
BIG = 1 if '--big' in sys.argv else 0
VW, VH = [int(x) for x in arg('--vp', '390x780').split('x')]
ROOT = arg('--root', harness.ROOT)
FAKESR = "(function(){function FS(){}FS.prototype.start=function(){};FS.prototype.abort=FS.prototype.stop=function(){};window.SpeechRecognition=FS;window.webkitSpeechRecognition=FS})();"

MEASURE_JS = r"""async(a)=>{
 const FLOOR=16,raf=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,30))));
 const G=__T.G,S=G.scene,out=[];
 const R=e=>{const b=e.getBoundingClientRect();return {t:b.top,b:b.bottom,l:b.left,r:b.right}};
 const vis=e=>e&&e.offsetParent!==null&&getComputedStyle(e).visibility!=='hidden';
 const hit=(x,y)=>x.l<y.r&&x.r>y.l&&x.t<y.b&&x.b>y.t;
 function measure(ti,kind){
  const o={ti:ti,kind:kind,bad:[]},vh=innerHeight,se=document.scrollingElement;
  const card=document.querySelector('#panel .cue');
  if(card&&!card.classList.contains('blind')){
   const cr=R(card),cs=getComputedStyle(card),bt=parseFloat(cs.borderTopWidth),bb=parseFloat(cs.borderBottomWidth),pb=parseFloat(cs.paddingBottom);
   const ws=[].slice.call(card.querySelectorAll('.w')).filter(vis);
   const scr=/(auto|scroll)/.test(cs.overflowY)&&card.scrollHeight>card.clientHeight+1;
   o.scroll=scr;
   if(ws.length){
    let top=1e9,bot=-1e9,mf=1e9;ws.forEach(w=>{const r=R(w);top=Math.min(top,r.t);bot=Math.max(bot,r.b);mf=Math.min(mf,parseFloat(getComputedStyle(w).fontSize))});
    o.minFont=mf;o.text=ws.map(w=>w.textContent).join(' ');
    if(top<cr.t+bt-1)o.bad.push('上で切れる');
    if(!scr&&bot>cr.b-bb-pb+1)o.bad.push('下へはみ出す');
    if(mf<FLOOR-.05)o.bad.push('文字が小さい');
    const lab=card.querySelector('.lab');
    if(lab&&vis(lab)&&lab.textContent.trim()){const lr=R(lab);if(ws.some(w=>hit(R(w),lr)))o.bad.push('カンペの字と重なる')}
    const mic=document.getElementById('micFab');
    if(mic&&getComputedStyle(mic).display!=='none'&&mic.getBoundingClientRect().width>0){const mr=R(mic);const hw=ws.filter(w=>{const r=R(w);return hit({t:r.t+1,b:r.b-1,l:r.l+1,r:r.r-1},mr)&&r.b<=cr.b&&r.t>=cr.t});   /* 1px 未満の接触(行の箱の端)は数えない(ほかの項目と同じ ±1px) */if(hw.length){o.bad.push('マイクと重なる');o.mic=[mr,cr,hw.map(w=>[w.textContent,R(w)]),document.body.className]}}
    if(cr.b>vh+1||cr.t<-1)o.bad.push('カードが画面外');
   }
  }
  const chips=[].slice.call(document.querySelectorAll('#panel .wchip')).filter(vis);o.chips=chips.length;
  if(chips.some(c=>{const r=R(c);return r.b>vh+1||r.t<-1}))o.bad.push('チップが画面外');
  const help=[].filter.call(document.querySelectorAll('#panel button'),b=>b.textContent.indexOf('ヘルプ')>=0&&vis(b))[0];
  if(help&&R(help).b>vh+1)o.bad.push('ヘルプが画面外');
  const bt2=[].slice.call(document.querySelectorAll('#panel button')).filter(b=>vis(b)&&!b.classList.contains('wchip')&&b.textContent.indexOf('ヘルプ')<0&&R(b).b>vh+1);
  if(bt2.length)o.bad.push('ボタンが画面外');
  if(se.scrollHeight>se.clientHeight+1)o.bad.push('ページが縦に伸びる');
  return o}
 async function one(ti,kind){try{__T.showCue()}catch(e){out.push({ti:ti,kind:kind,bad:['エラー '+String(e).slice(0,80)]});return}
  await raf();await raf();out.push(measure(ti,kind));__T.stopAll()}
 if(a&&a.camp){   /* マッチョルルの合宿: カードの語・まとまり・全文を、合宿の画面(gsAsk)で1つずつ */
  const D=__T.GSD;let ti=0;
  for(const c of D.cards){for(const t of [].concat(c.words,c.chunks,[c.sentence])){__T.stopAll();
   try{__T.gsAsk({cue:__T.gsStar(t),i:-1,text:t,kind:'word'})}catch(e){out.push({ti:ti,kind:'camp',bad:['エラー '+String(e).slice(0,80)]});continue}
   await raf();await raf();const m=measure(ti++,'camp:'+c.id);out.push(m);__T.stopAll()}}
  return out}
 const T0=S.turns;
 for(let ti=0;ti<T0.length;ti++){
  const T=T0[ti];if(T.cue===undefined&&!T.opts)continue;
  const keep={cue:T.cue,cueJp:T.cueJp,pk:T.pk};const vars=[];
  if(T.opts&&!T.pk){vars.push(['opts',null]);T.opts.forEach((op,i)=>vars.push(['opt'+i,op]))}else vars.push(['cue',null]);
  if(T.cueBy)Object.keys(T.cueBy).forEach(k=>vars.push(['by:'+k,{y:T.cueBy[k].y,jp:T.cueBy[k].jp,by:1}]));
  for(const [kind,op] of vars){
   __T.stopAll();G.ti=ti;G.phase='npc';
   if(op&&!op.by){T.pk=op.k||kind;T.cue=op.y;T.cueJp=op.jp}else if(op&&op.by){T.pk=keep.pk;T.cue=op.y;T.cueJp=op.jp}else{T.pk=keep.pk;T.cue=keep.cue;T.cueJp=keep.cueJp}
   if(T.cue===undefined&&kind!=='opts')continue;
   await one(ti,kind)}
  T.cue=keep.cue;T.cueJp=keep.cueJp;T.pk=keep.pk}
 return out}"""

def run(br, base, silent):
    pref = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:%d,big:%d,pitch:1.6,mode:0}))}}catch(e){}" % (silent, BIG)
    res, seen, skipped = [], set(), []
    for pg in PAGES:
        ctx = br.new_context(viewport={'width': VW, 'height': VH}); ctx.add_init_script(INIT); ctx.add_init_script(pref)
        if not silent: ctx.add_init_script(FAKESR)
        cur = {'v': ''}; pr = Probe(base, lambda: cur['v']); pr.attach(ctx); q = ctx.new_page()
        q.goto(base + '/' + pg + '?check=1'); q.wait_for_selector('#chkBtn', state='attached', timeout=60000); q.wait_for_timeout(900)
        q.mouse.click(4, 450); q.wait_for_timeout(250)
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(250)
        lst = q.evaluate("()=>[].map.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()})")
        vids = []
        for t in lst:
            if re.match(r'^[a-z][a-z0-9_]*$', t) and t not in vids and t not in ('oneworld',): vids.append(t)
        q.evaluate("()=>{document.getElementById('chkPan').hidden=true}")
        for v in vids:
            if ONLY and v not in ONLY and not (v.startswith('win_') and any(o.startswith(v) for o in ONLY)): continue
            if v in seen: continue
            cur['v'] = v
            q.evaluate("()=>{__T.stopAll();__T.showMap();if(__T.G.scene)__T.G.scene.__old=1;document.getElementById('chkBtn').click()}"); q.wait_for_timeout(120)
            q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()===v})[0];if(b)b.click()}", v)
            st = None
            for i in range(50):
                q.wait_for_timeout(120)
                st = q.evaluate("()=>{var G=__T.G;return G.scene&&!G.scene.__old?[G.scene.vid,G.phase,(G.scene.turns||[]).length]:null}")
                if st and st[0] == 'win_consent' and i > 3:   # 窓口の同意カード: 声は送らない(false)を選んだことにして、その段の会話へ(チェックモードの専用の記録だけ)
                    q.evaluate("()=>{__T.G.scene.__old=1;__T.winRun()}"); continue
                if st and (st[2] > 0 or (st[0] == 'camp_demo1' and i > 4)): break
            if not st or (st[2] == 0 and st[0] != 'camp_demo1'):
                skipped.append((pg, v, st[0] if st else None, st[1] if st else None)); seen.add(v); continue
            vid = st[0]
            if vid in seen: continue
            seen.add(vid); seen.add(v); cur['v'] = vid
            if vid == 'camp_demo1':
                q.evaluate("()=>{var g=document.querySelector('#panel .btn.go');if(g)g.click()}"); q.wait_for_timeout(500)
                out = q.evaluate(MEASURE_JS, {'camp': 1})
            else:
                out = q.evaluate(MEASURE_JS, None)
            for o in out: o['page'] = pg; o['vid'] = vid
            res.extend(out)
            nb = [o for o in out if o['bad']]
            if nb: print('  %s %s: %d/%d %s' % (pg, vid, len(nb), len(out), [(o['ti'], o['kind'], o['bad']) for o in nb][:3]), flush=True)
        errs = [e[1] for e in pr.pageerr]
        if errs: res.append({'page': pg, 'vid': '(page)', 'ti': -1, 'kind': 'pageerror', 'bad': ['エラー ' + errs[0][:100]]})
        print('%-18s %s 場面 %d' % (pg, 'chips' if silent else 'mic', len([v for v in vids if v in seen])), flush=True)
        ctx.close()
    # 一覧にボタンの無い台詞(券 oneworld の窓口・2周目の窓口・機内放送の割りこみ など)も、ナイロビのページで直接開いて測る
    if 'tour/' in PAGES:
        ctx = br.new_context(viewport={'width': VW, 'height': VH}); ctx.add_init_script(INIT); ctx.add_init_script(pref)
        if not silent: ctx.add_init_script(FAKESR)
        cur = {'v': ''}; pr = Probe(base, lambda: cur['v']); pr.attach(ctx); q = ctx.new_page()
        q.goto(base + '/tour/?check=1'); q.wait_for_selector('#chkBtn', state='attached', timeout=60000); q.wait_for_timeout(900); q.mouse.click(4, 450); q.wait_for_timeout(250)
        rest = [k for k in q.evaluate("()=>__T.DLGK") if k not in seen and (not ONLY or k in ONLY)]
        for v in rest:
            cur['v'] = v
            q.evaluate("(v)=>{__T.stopAll();__T.showMap();if(__T.G.scene)__T.G.scene.__old=1;try{__T.startAny(v)}catch(e){}}", v)
            st = None
            for i in range(30):
                q.wait_for_timeout(120)
                st = q.evaluate("()=>{var G=__T.G;return G.scene&&!G.scene.__old?[G.scene.vid,G.phase,(G.scene.turns||[]).length]:null}")
                if st and st[2] > 0: break
            if not st or st[2] == 0 or st[0] != v: skipped.append(('tour/(直接)', v, st[0] if st else None, st[1] if st else None)); continue
            seen.add(v); out = q.evaluate(MEASURE_JS, None)
            for o in out: o['page'] = 'tour/(直接)'; o['vid'] = v
            res.extend(out); nb = [o for o in out if o['bad']]
            if nb: print('  tour/(直接) %s: %d/%d %s' % (v, len(nb), len(out), [(o['ti'], o['kind'], o['bad']) for o in nb][:3]), flush=True)
        print('%-18s %s 一覧に無い台詞 %d(開けた %d)' % ('tour/(直接)', 'chips' if silent else 'mic', len(rest), len([v for v in rest if v in seen])), flush=True)
        ctx.close()
    return res, skipped

all_bad = 0; OUT = {}
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = launch(pw)
    for sil in MODES:
        t0 = time.time(); res, skipped = run(br, base, sil)
        nm = 'chips' if sil else 'mic'
        nb = [o for o in res if o['bad']]; scenes = sorted(set(o['vid'] for o in res if o['ti'] >= 0))
        kinds = {}
        for o in nb:
            for b in o['bad']: kinds[b.split(' ')[0]] = kinds.get(b.split(' ')[0], 0) + 1
        print('[%s%s %dx%d] 場面 %d・測った見た目(番×選択肢) %d・はみ出し %d件(場面 %d) %s / 開けなかった %d %s / %.0f秒' % (
            nm, '+big' if BIG else '', VW, VH, len(scenes), len([o for o in res if o['ti'] >= 0]), len(nb), len(set(o['vid'] for o in nb)), kinds,
            len(skipped), [s[1] + '(' + str(s[2]) + ')' for s in skipped], time.time() - t0), flush=True)
        OUT[nm] = {'res': res, 'skipped': skipped}
        all_bad += len(nb)
    br.close()
if arg('--out'): json.dump(OUT, open(arg('--out'), 'w'), ensure_ascii=False, indent=0)
print('\n結果:', 'はみ出し 0件(合格)' if not all_bad else 'はみ出し %d件(不合格)' % all_bad)
sys.exit(1 if all_bad else 0)
