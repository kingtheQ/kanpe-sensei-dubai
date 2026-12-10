# -*- coding: utf-8 -*-
"""タスク158: 合宿のカードを全部描いて、空のカードが無いことを数える(ヘッドレス)。使い方: python3 -I tour-src/tests/test_camp158.py [--pages tour/,tour/london/]
(1) 強化合宿(phoView): 3つの段階のカードを、出しうる語・文ごとに実際に描く(phoRender)。
    段階1 フォニックス: 13の音 × その音の既定の語。 段階2 たんご: そのページの台詞に出る語すべて(＋既定の語・"the" など短い語)。 段階3 ぶん: そのページのカンペの文すべて。
    合格の条件: カードの本文に、その語(段階3は文の全部の語)が、読める大きさ(16px以上)で、カードの見える範囲に描かれている。
    キングの実地テスト(2026-12-07)の症状「たんごカード(例 the)は本文が空で、カウンタとフッタだけ」= 段階2の本文に語が無い、をここで数える。
(2) マッチョルルの合宿(tour/ の camp_demo1・ヘルプを使い切ったあと): カード画像43枚を実際に読み込み、
    大きさ(1080×1920)・6つの単語のマスと例文の枠に絵(白でない点)があること、合宿の画面でカードの箱に表示されること(幅と高さが0でない)。
ゲーム本体のファイルは書き換えない(配信時に状態を読む窓を足すだけ)。"""
import os, sys, json, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import harness
from harness import serve, launch, INIT, Probe, sync_playwright
harness.EXPOSE = harness.EXPOSE[:-2] + (",showPho:function(p,s){return showPho(p,s)},get PHO(){return PHO},phoRender:function(){return phoRender()},"
                                         "get SND(){return SND},get SNDORDER(){return SNDORDER},ipaOf:function(w){return ipaOf(w)},parseCue:function(c){return parseCue(c)},"
                                         "get GSD(){try{return GSD}catch(e){return null}},get GS(){try{return GS}catch(e){return null}},gsSetCard:function(c){return gsSetCard(c)},"
                                         "stopAll:function(){try{clearTimers()}catch(e){}try{stopSay()}catch(e){}}};")
PAGES = ['tour/', 'tour/doha/', 'tour/rovaniemi/', 'tour/athens/', 'tour/rome/', 'tour/zurich/', 'tour/frankfurt/', 'tour/london/',
         'tour/lisbon/', 'tour/newyork/', 'tour/honolulu/', 'tour/sydney/', 'tour/singapore/', 'tour/bangkok/']
if '--pages' in sys.argv: PAGES = sys.argv[sys.argv.index('--pages') + 1].split(',')
CHKPREF = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)

# 1枚のカードを描いて調べる(ページの中で動かす)。stage: 1/2/3、item: 語 or 文
PHO_JS = r"""async(a)=>{
 const raf=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
 const out={n:0,bad:[]},P=__T.PHO,card=document.getElementById('phoCard');
 const vis=(e,cr)=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.top>=cr.top-1&&r.bottom<=cr.bottom+1&&r.left>=cr.left-1&&r.right<=cr.right+1&&getComputedStyle(e).visibility!=='hidden'};
 const norm=s=>String(s).replace(/\s+/g,'').toLowerCase();
 for(const it of a.items){
  __T.stopAll();
  P.stage=a.stage;P.idx=0;P.rep=0;P.atts=[];P.res=null;P.fails=0;P.okOffer=null;P.listening=false;
  if(a.stage===1){P.words=[it.w];P.snd=it.snd}else if(a.stage===2){P.mw=[{w:it.w,h:it.h||''}];P.atts=it.atts||[]}else P.sents=[it.w];
  __T.phoRender();card.scrollTop=0;await raf();
  out.n++;
  const cr=card.getBoundingClientRect();let ok=false,why='';
  if(a.stage===3){
   const toks=[].slice.call(card.querySelectorAll('.tkw .tk b'));const want=__T.parseCue(it.w).map(k=>norm(k.txt));
   const got=toks.map(b=>norm(b.textContent));
   ok=toks.length===want.length&&want.every((w,i)=>got[i]===w)&&toks.every(b=>parseFloat(getComputedStyle(b).fontSize)>=16-.05);
   if(!ok)why='文の語: '+got.join(' ')+' / '+want.join(' ');
  }else{
   const big=card.querySelector('.big b');
   if(!big)why='本文の語が無い';
   else{const t=norm(big.textContent),fs=parseFloat(getComputedStyle(big).fontSize);
    ok=t===norm(it.w)&&vis(big,cr)&&fs>=16-.05;if(!ok)why='語='+t+' 大きさ='+fs+' 見える='+vis(big,cr)}}
  if(!ok&&out.bad.length<12)out.bad.push(it.w+': '+why);
  if(!ok)out.nbad=(out.nbad||0)+1}
 return out}"""

with sync_playwright() as pw:
    srv = serve(); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = launch(pw)
    tot = {1: 0, 2: 0, 3: 0}; badn = {1: 0, 2: 0, 3: 0}
    for pg in PAGES:
        ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(CHKPREF)
        pr = Probe(base, lambda: pg); pr.attach(ctx); q = ctx.new_page()
        q.goto(base + '/' + pg + '?check=1'); q.wait_for_timeout(1500); q.mouse.click(4, 450); q.wait_for_timeout(200)
        # 台詞(カンペ)の語と文を、そのページの全場面から集める
        sents = q.evaluate("""()=>{var a={};Object.keys(__T.DLG).forEach(function(k){JSON.stringify(__T.DLG[k]).replace(/"y":"((?:[^"\\\\]|\\\\.)*)"/g,function(m,y){if(y)a[JSON.parse('"'+y+'"')]=1;return m})});return Object.keys(a)}""")
        ws = {}
        for c in sents:
            for t in re.findall(r"[A-Za-z']+", c.replace('*', '')): ws[t.lower()] = 1
        snd = q.evaluate("()=>{var a=[];__T.SNDORDER.forEach(function(k){__T.SND[k].def.forEach(function(w){a.push({w:w,snd:k})})});return a}")
        data = {'sents': sents, 'words': list(ws), 'snd': snd}
        extra = ['the', 'a', 'to', 'of', 'and', 'i', 'is', 'it']
        words2 = sorted(set(data['words']) | set(d['w'] for d in data['snd']) | set(extra))
        q.evaluate("()=>__T.showPho({fw:['fine'],snd:'f',mw:[{w:'the',h:''}],ss:['Thank you.'],stages:[1,2,3],fromMap:true},false)")
        q.wait_for_timeout(300)
        r1 = q.evaluate(PHO_JS, {'stage': 1, 'items': data['snd']})
        items2 = [{'w': w} for w in words2] + [{'w': 'the', 'h': 'a'}, {'w': 'passports', 'h': 'passport'},
                  {'w': 'the', 'atts': [{'w': 'the', 'n': 1, 'h': 'a', 'ok': False, 'p': 40}, {'w': 'the', 'n': 2, 'h': 'de', 'ok': False, 'p': 60}, {'w': 'the', 'n': 3, 'h': 'the', 'ok': True, 'p': 100}]}]
        r2 = q.evaluate(PHO_JS, {'stage': 2, 'items': items2})
        r3 = q.evaluate(PHO_JS, {'stage': 3, 'items': [{'w': s} for s in data['sents']]})
        for st, r in ((1, r1), (2, r2), (3, r3)):
            tot[st] += r['n']; badn[st] += r.get('nbad', 0)
            if r.get('nbad'): print('   ', pg, '段階%d' % st, r['bad'][:6])
        print('%-18s 段階1 %d枚・段階2 %d枚・段階3 %d枚 / 空・読めない %d・%d・%d' % (pg, r1['n'], r2['n'], r3['n'], r1.get('nbad', 0), r2.get('nbad', 0), r3.get('nbad', 0)))
        if pg == 'tour/' or pg == PAGES[0]:
            q.screenshot(path='/tmp/t158_camp_stage3_%s.png' % pg.strip('/').replace('/', '_'))
        chk('%s: 合宿の画面でエラーなし' % pg, not pr.pageerr, [e[1] for e in pr.pageerr][:2])
        # (2) マッチョルルの合宿(合宿のタブ＝点検パネルの camp_demo1 があるのは tour/ だけ)。
        #     タスク168で合宿の部品(GSD)は13都市にも入ったが、都市に合宿のタブは無い。カードは全ページ同じデータ(camp_data.payload)なので tour/ で確かめる
        q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(200)
        has_tab = q.evaluate("()=>[].some.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()==='camp_demo1'})")
        q.evaluate("()=>{document.getElementById('chkPan').hidden=true}")
        if q.evaluate("()=>!!__T.GSD") and has_tab:
            q.evaluate("()=>{__T.stopAll();document.getElementById('phoView').hidden=true;__T.G.view='map'}")
            q.evaluate("()=>document.getElementById('chkBtn').click()"); q.wait_for_timeout(200)
            q.evaluate("()=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()==='camp_demo1'})[0];b.click()}")
            q.wait_for_timeout(1200)
            q.evaluate("()=>{var g=document.querySelector('#panel .btn.go');if(g)g.click()}"); q.wait_for_timeout(600)
            rc = q.evaluate(r"""async()=>{
              const D=__T.GSD,out={n:0,bad:[]};const cv=document.createElement('canvas');cv.width=1080;cv.height=1920;const g=cv.getContext('2d',{willReadFrequently:true});
              const ink=(x,y,w,h)=>{const d=g.getImageData(x,y,w,h).data;let n=0;for(let i=0;i<d.length;i+=16){const a=d[i+3],l=(d[i]+d[i+1]+d[i+2])/3;if(a>128&&l<200)n++}return n};
              for(const c of D.cards){
               out.n++;__T.stopAll();__T.gsSetCard(c);const im=__T.GS.cardImg;
               await new Promise(r=>{if(im.complete&&im.naturalWidth)r();else{im.onload=r;im.onerror=r;setTimeout(r,4000)}});
               const why=[];
               if(!(im.naturalWidth===1080&&im.naturalHeight===1920))why.push('大きさ '+im.naturalWidth+'x'+im.naturalHeight);
               else{g.clearRect(0,0,1080,1920);g.drawImage(im,0,0);
                for(let i=0;i<6;i++){const x=D.cell.x[i%2],y=D.cell.y[Math.floor(i/2)];if(ink(x,y,D.cell.w,D.cell.h)<30)why.push('単語のマス'+(i+1)+'が白')}
                if(ink(D.sent[0],D.sent[1],D.sent[2],D.sent[3])<30)why.push('例文の枠が白')}
               const r=im.getBoundingClientRect();if(!(r.width>40&&r.height>40&&getComputedStyle(im).visibility!=='hidden'&&getComputedStyle(im).display!=='none'))why.push('画面に出ていない '+Math.round(r.width)+'x'+Math.round(r.height));
               if(why.length)out.bad.push(c.id+': '+why.join('・'))}
              return out}""")
            q.screenshot(path='/tmp/t158_camp_macho.png')
            chk('マッチョルルの合宿: カード画像%d枚が全部読めて、単語のマス6つと例文に絵があり、画面に出る' % rc['n'], rc['n'] >= 43 and not rc['bad'], rc['bad'][:5])
        ctx.close()
    br.close()
    for st, nm in ((1, 'フォニックス'), (2, 'たんご'), (3, 'ぶん')):
        chk('強化合宿 段階%d(%s): 全%d枚が空でなく、語が読める大きさでカードの中に描かれる' % (st, nm, tot[st]), tot[st] > 0 and badn[st] == 0, '空・読めない %d枚' % badn[st])
print('\n結果:', 'すべて合格' if not bad else '不合格 %d' % len(bad))
sys.exit(1 if bad else 0)
