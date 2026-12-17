# -*- coding: utf-8 -*-
"""一時的な調べ(test_kanpefit158 が通ったり落ちたりする原因を探す)。本番のテストではない。"""
import os, sys, json, re, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'e2e156'))
import harness
from harness import serve, launch, INIT, Probe, sync_playwright
harness.EXPOSE = harness.EXPOSE[:-2] + (",showCue:function(){return showCue()},showMap:function(){try{return showMap()}catch(e){}},"
    "stopAll:function(){try{clearTimers()}catch(e){}try{stopSay()}catch(e){}},"
    "wrapFit:function(){if(window.__fcw)return typeof fitCue;window.__fcw=1;window.__fc=[];var o=fitCue;fitCue=function(c){var r=o.apply(this,arguments);try{var cs=getComputedStyle(c);var ws=[].slice.call(c.querySelectorAll('.w'));var top=1e9,bot=-1e9;ws.forEach(function(w){var q=w.getBoundingClientRect();if(q.height){top=Math.min(top,q.top);bot=Math.max(bot,q.bottom)}});var tr=c.parentNode&&c.parentNode.querySelector('.wchips');window.__fc.push({t:performance.now(),ch:c.clientHeight,av:c.clientHeight-parseFloat(cs.paddingTop)-parseFloat(cs.paddingBottom),need:bot-top,ovf:c.classList.contains('ovf'),chipm:c.classList.contains('chipm'),tray:tr?tr.offsetHeight+':'+tr.className:'',fs:ws.map(function(w){return w.style.fontSize}).join(',')})}catch(e){window.__fc.push({err:String(e)})}return r};return typeof fitCue}};")
VID = sys.argv[1] if len(sys.argv) > 1 else 'hnl_dep_gate1'
PG = sys.argv[2] if len(sys.argv) > 2 else 'tour/honolulu/'
N = int(sys.argv[3]) if len(sys.argv) > 3 else 20
MJS = r"""async(ti)=>{
 const raf=()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,30))));
 const G=__T.G,S=G.scene,log=[];
 function snap(tag){const card=document.querySelector('#panel .cue');if(!card)return {tag:tag,none:1};
  const cr=card.getBoundingClientRect(),cs=getComputedStyle(card),pb=parseFloat(cs.paddingBottom),pt=parseFloat(cs.paddingTop),bb=parseFloat(cs.borderBottomWidth);
  const ws=[].slice.call(card.querySelectorAll('.w'));let top=1e9,bot=-1e9;ws.forEach(w=>{const r=w.getBoundingClientRect();top=Math.min(top,r.top);bot=Math.max(bot,r.bottom)});
  const scr=/(auto|scroll)/.test(cs.overflowY)&&card.scrollHeight>card.clientHeight+1;
  const tr=document.querySelector('#panel .wchips');const pn=document.getElementById('panel');
  const kids=[].slice.call(document.getElementById('app')?document.getElementById('app').children:[]).map(e=>(e.id||e.className||e.tagName).toString().slice(0,20)+':'+Math.round(e.getBoundingClientRect().height));
  return {tag:tag,t:performance.now(),ch:card.clientHeight,ctop:Math.round(cr.top*10)/10,cbot:Math.round(cr.bottom*10)/10,pt:pt,pb:pb,wtop:Math.round(top*10)/10,wbot:Math.round(bot*10)/10,over:!scr&&bot>cr.bottom-bb-pb+1,scr:scr,cls:card.className,
   tray:tr?Math.round(tr.getBoundingClientRect().height)+':'+tr.className+':'+tr.children.length:'',panel:pn?Math.round(pn.getBoundingClientRect().top)+'/'+pn.clientHeight+'/'+pn.style.paddingBottom:'',kids:kids.join(' '),
   fs:ws.map(w=>w.style.fontSize).join(','),body:document.body.className}}
 const T=S.turns[ti];__T.stopAll();G.ti=ti;G.phase='npc';window.__fc=[];
 const t0=performance.now();__T.showCue();log.push(snap('sync'));
 await raf();log.push(snap('raf1'));await raf();log.push(snap('raf2(測る)'));
 await new Promise(r=>setTimeout(r,700));log.push(snap('+700ms'));
 const fc=window.__fc.map(x=>Object.assign({},x,{t:x.t-t0}));log.forEach(x=>{if(x.t)x.t=Math.round(x.t-t0)});
 __T.stopAll();return {log:log,fc:fc,text:T.cue}}"""
def main():
    with sync_playwright() as pw:
        srv = serve(harness.ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = launch(pw)
        pref = "try{if(!sessionStorage.getItem('__pf')){sessionStorage.setItem('__pf','1');localStorage.setItem('chk1:kd_prefs_v1',JSON.stringify({bgm:70,beat:80,voice:100,rate:1,silent:1,big:0,pitch:1.6,mode:0}))}}catch(e){}"
        nover = 0; total = 0
        for rep in range(N):
            ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); ctx.add_init_script(pref)
            pr = Probe(base, lambda: VID); pr.attach(ctx); q = ctx.new_page()
            q.goto(base + '/' + PG + '?check=1'); q.wait_for_selector('#chkBtn', state='attached', timeout=60000); q.wait_for_timeout(900)
            q.mouse.click(4, 450); q.wait_for_timeout(250)
            print('wrap', q.evaluate("()=>__T.wrapFit()"))
            q.evaluate("()=>{__T.stopAll();__T.showMap();if(__T.G.scene)__T.G.scene.__old=1;document.getElementById('chkBtn').click()}"); q.wait_for_timeout(120)
            q.evaluate("(v)=>{var b=[].filter.call(document.querySelectorAll('#chkPan button'),function(b){return b.textContent.trim()===v})[0];if(b)b.click()}", VID)
            for i in range(50):
                q.wait_for_timeout(120)
                st = q.evaluate("()=>{var G=__T.G;return G.scene&&!G.scene.__old?[G.scene.vid,G.phase,(G.scene.turns||[]).length]:null}")
                if st and st[2] > 0: break
            turns = q.evaluate("()=>__T.G.scene.turns.map(function(T,i){return T.cue!==undefined&&!T.opts?i:-1}).filter(function(i){return i>=0})")
            for ti in turns:
                r = q.evaluate(MJS, ti); total += 1
                bad = [x for x in r['log'] if x.get('over')]
                if bad or ti == 1:
                    print('rep %d ti %d %s %s' % (rep, ti, 'OVER' if bad else 'ok', r['text'][:60]))
                    if bad or rep < 2:
                        for x in r['log']: print('   ', json.dumps(x, ensure_ascii=False))
                        for x in r['fc']: print('    fitCue', json.dumps(x, ensure_ascii=False))
                if bad: nover += 1
            ctx.close()
        print('合計 %d 回の測定で はみ出し %d' % (total, nover))
main()
