# -*- coding: utf-8 -*-
"""タスク156: 1手ずつ進める「運転手」。ページの中で1回 STEP を呼ぶと、いまの画面に応じた操作を1つして、何をしたかを返す。
優先順: 旅の1枚(朝・夜・ちぎる) → 場面の中(単語タップ・単語バトル・▶選択肢・ボタン) → 地図(まだの場所へ) → 世界マップ(搭乗ゲート)。"""
import json

PREF_BTN = ['GO！', 'GO!', '送ってOK', '声を使って遊ぶ', 'これでOK', 'This is OK', 'すすむ', 'つぎへ', 'OK']
AVOID = ['✕', '🌏', 'もういちど', 'おてほん', 'ヘルプ', '設定', '⚙', 'タイトル', 'はじめから', '記録を消す', 'けす', '消す', 'CHECK',
         '送らない', 'やめる', 'もどる']

STATE = r"""()=>{var T=window.__T,o={url:location.pathname+location.search};
 var ov=document.querySelector('.trip-ov');o.ov=ov?ov.innerText.replace(/\s+/g,' ').slice(0,80):null;
 if(T){try{var G=T.G;o.view=G.view;o.phase=G.phase;o.vid=G.scene?G.scene.vid:null;o.hub=!!(G.scene&&G.scene.hub);o.pl=G.scene&&G.scene.pl?G.scene.pl.id:null;o.ti=G.ti;o.tries=G.tries;o.mode=T.MODE;o.at=G.at;o.nturns=G.scene&&G.scene.turns?G.scene.turns.length:0}catch(e){o.terr=String(e)}}
 var p=document.getElementById('panel');o.panel=p&&p.offsetParent?p.innerText.replace(/\s+/g,' ').slice(0,120):'';
 var m=document.getElementById('msgText');o.msg=m&&m.offsetParent?m.textContent.slice(0,100):'';
 o.btns=[].slice.call(document.querySelectorAll('button,.opt')).filter(function(x){return !x.disabled&&x.offsetParent}).map(function(x){return x.textContent.trim().slice(0,24)}).slice(0,12);
 return o}"""

STEP = r"""(cfg)=>{var T=window.__T;var vis=function(x){return x&&!x.disabled&&x.offsetParent!==null};var tx=function(x){return x.textContent.trim()};
 function clickEl(b,tag){b.click();return tag+':'+tx(b).slice(0,30)}
 // 1. 旅の1枚
 var ov=document.querySelector('.trip-ov');
 if(ov){if(ov.busy||ov.querySelector('.trip-torn'))return 'ov-wait';var ob=[].slice.call(ov.querySelectorAll('button')).filter(vis);if(ob.length){return clickEl(ob[0],'ovbtn')}ov.click();return 'ov'}
 // 2. 単語タップ(無声): カンペの語順どおりに押す(使い終わったチップは数から外す)
 var allc=[].slice.call(document.querySelectorAll('.wchips .wchip')).filter(function(x){return x.offsetParent!==null});
 var ch=allc.filter(function(x){return !x.classList.contains('used')});
 if(ch.length&&T&&T.G.scene&&(T.G.phase==='cue'||T.G.phase==='retry'||T.G.phase==='npc')){var Tn=T.G.scene.turns[T.G.ti];var cue=(Tn&&Tn.cue||'').replace(/\*/g,'').split(/\s+/).filter(Boolean);
   var usedT=allc.filter(function(x){return x.classList.contains('used')}).map(tx);var want=null;
   for(var q=0;q<cue.length;q++){var ui=usedT.indexOf(cue[q]);if(ui>=0){usedT.splice(ui,1);continue}if(ch.some(function(x){return tx(x)===cue[q]})){want=cue[q];break}}
   if(cfg.wrong){var w=ch.filter(function(x){return tx(x)!==want})[0];if(w){w.click();return 'chip-wrong:'+tx(w)}}
   var b=want!==null?ch.filter(function(x){return tx(x)===want})[0]:null;
   if(b){b.click();return 'chip:'+tx(b)}return 'chip-nomatch:'+want+'|'+ch.map(tx).join(',')}
 if(ch.length)return 'chip-idle';
 // 3. 単語バトル
 var bc=[].slice.call(document.querySelectorAll('.choices .ch'));
 if(bc.length&&bc.some(vis)){window.__MAP=window.__MAP||{};var en=(document.querySelector('.prompt .en')||{}).textContent;var good=bc.filter(function(x){return x.classList.contains('good')})[0];
   if(good){window.__MAP[en]=good.textContent;return 'battle-learn'}if(bc.every(function(x){return x.disabled}))return 'battle-wait';
   var k=window.__MAP[en];var pick=bc.filter(function(x){return x.textContent===k})[0]||bc.filter(vis)[0];pick.click();return 'battle:'+en}
 // 4. ハブのメニュー(▶): まだ✓のない項目から。全部済みなら「マップに もどる」
 var dq=[].slice.call(document.querySelectorAll('.dqbox .dq')).filter(vis);
 if(dq.length){var dd=cfg.dqDone||[];var nx=dq.filter(function(x){return dd.indexOf(tx(x).slice(0,30))<0&&!x.querySelector('.ok')&&!x.classList.contains('map244')&&tx(x).indexOf('マップ')<0&&tx(x).indexOf('もどる')<0})[0];if(nx)return clickEl(nx,'dq');var bk=dq.filter(function(x){return x.classList.contains('map244')||tx(x).indexOf('マップ')>=0||tx(x).indexOf('もどる')>=0})[0];if(bk)return clickEl(bk,'dq-back');return clickEl(dq[0],'dq0')}
 // 5. ▶選択肢(.opt)
 var op=[].slice.call(document.querySelectorAll('#panel .opt, #opts .opt, .opts .opt')).filter(vis);
 if(op.length&&!(T&&T.G.view==='map')){var oi=cfg.optPick?op.filter(function(x){return tx(x).indexOf(cfg.optPick)>=0})[0]:null;return clickEl(oi||op[0],'opt')}
 // 6. 場面の中のボタン
 if(!T||T.G.view!=='map'){var bs=[].slice.call(document.querySelectorAll('#panel button, .wmodal button, #sceneView button, .ovl button, dialog button')).filter(vis);
   for(var k=0;k<cfg.pref.length;k++)for(var i=0;i<bs.length;i++)if(tx(bs[i]).indexOf(cfg.pref[k])===0)return clickEl(bs[i],'pref');
   var c=bs.filter(function(x){var s=tx(x);return s&&!x.classList.contains('wchip')&&cfg.avoid.every(function(a){return s.indexOf(a)<0})});if(c.length)return clickEl(c[0],'btn')}
 // 7. 地図: 鍵のない・済んでいない場所へ。触れた場所の別の版を先に、まだの場所はあとに
 if(T&&T.G.view==='map'){var P=T.PLACES,best=null,bs2=1e9;
   P.forEach(function(p,ix){var n=document.querySelector('.node[data-id="'+p.id+'"]');if(!n||n.classList.contains('lock'))return;var vs=T.vv(p);if(!vs.length&&!p.hub&&!p.win&&!p.listen&&!p.rest)return;
     var seen=vs.filter(function(v){return (T.save.seen[v]||0)>0}).length;if(vs.length&&seen===vs.length)return;if(cfg.skip&&cfg.skip.indexOf(p.id)>=0)return;
     var sc=(seen>0?0:1000)+ix;if(sc<bs2){bs2=sc;best=p}});
   if(best){var n2=document.querySelector('.node[data-id="'+best.id+'"]');n2.click();return 'node:'+best.id}
   var mb=[].slice.call(document.querySelectorAll('#modeBar .mbtn')).filter(function(x){return vis(x)&&!x.classList.contains('on')&&(cfg.triedModes||[]).indexOf(x.dataset.m)<0});
   if(mb.length){mb[0].click();return 'mode:'+mb[0].dataset.m}
   return 'map-stuck'}
 return null}"""


def state(p):
    return p.evaluate(STATE)


def step(p, **cfg):
    c = {'pref': PREF_BTN, 'avoid': AVOID}
    c.update(cfg)
    return p.evaluate(STEP, c)
