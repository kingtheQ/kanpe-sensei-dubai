/* ===== 試作2のページだけの入口(本編には入れない) ===== 本編のページそのものを使う。中継・Azure・天気へは何も送らない。自由に話す所の返事だけ、このページの中のAIが作る */
Object.assign(DLG,/*SCENES*/{});
/*MEET3*/
/*NYC4*/
ART.s4ny=/*NY*/{};Object.assign(ART.s4ny.dep.king,{x:1240});Object.assign(ART.s4ny.dep.lulu,{x:1130});ART.s4ny.dep.clerk={idle:'n_bagel',x:1428,top:290,clip:606,zs:{n_bagel:1.3}};ART.s4ny.dep.bubble={x:1428,y:250};ART.s4ny.dep.fore='ny-fore.png';
SP.n_bagel=SP.n_bagel||{pitch:1.14,m:SP.lulu?SP.lulu.m:null};
SP.l_bag=SP.l_bag||{pitch:.86,m:SP.traveler?SP.traveler.m:null};
ART.s2shop=/*SHOP*/{};ART.s2gate=(function(g){return {bg:g.bg,mode:g.mode,mot:g.mot,dep:{lulu:g.dep.lulu,king:g.dep.king}}})(/*GATE*/{});
var SC30=(function(){
 var root=null,msg0='',pl={id:'s2',name:'',snd:'cafe',tip:[''],v:[]};
 var id0=artIdFor;artIdFor=function(S){var d=S&&S.d;if(d&&d.ev2)return S.vid==='s2_gate'?'s2gate':/^s4_/.test(S.vid)?'s4ny':'s2shop';return id0(S)};
 function E(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 /* 声: 決まった文はこのページに入れた合成音声(あれば)。無い文はスマホの読み上げ */
 var V=/*VOICE*/{},Au={},live=null,say1=say,stop1=stopSay;
 function quiet(){if(live){var a=live;live=null;a.onended=a.onerror=null;try{a.pause()}catch(e){}}}
 stopSay=function(){quiet();return stop1.apply(this,arguments)};
 say=function(text,rate,pitch,done,who){var S=G.scene,T=S&&S.turns&&S.turns[G.ti],who2=(who==='npc'&&!(T&&T.cx&&T.npc===text))||who==='l_bag'||who==='n_bagel'?(S&&S.d&&S.d.staff)||'lulu':who==='demo'?'demo':'lulu',f=(V[who2]||{})[text];
  if(!f)return say1(text,rate,pitch,done,who);quiet();var a=Au[f]||(Au[f]=new Audio('v/'+f)),d=0;function fin(){if(d)return;d=1;if(live===a)live=null;if(done)done()}function alt(){if(live===a)live=null;if(!d){d=1;say1(text,rate,pitch,done,who)}}
  live=a;a.onended=fin;a.onerror=alt;try{a.currentTime=0}catch(e){}var p=a.play();if(p&&p.catch)p.catch(function(){if(live===a)alt()})};
 /* 1本の短い話: お菓子の店 → 搭乗ゲート */
 function play(v){home(false);startVid(pl,v,'sc30')}
 function card(t,f){G.sid++;clearTimers();stopSay();var o=E('div','',t);o.id='sc30go';document.body.appendChild(o);var d=0;function go(){if(d)return;d=1;f();setTimeout(function(){o.style.opacity=0;setTimeout(function(){o.remove()},420)},200)}o.addEventListener('click',go);setTimeout(go,1300)}
 function end(S){if(S.vid==='s2_shop')card('とうじょうゲート',function(){play('s2_gate')});else{if(S.vid==='s2_gate'||S.vid==='s4_meet')MEET3.met();card('またね',function(){S.sc30done=0;showMap()})}}
 /* はじめの1回だけ: マイクの許可を、入口で済ませる */
 var asked=false;
 function gate(go){var ok=null;try{ok=localStorage.getItem('sc30-mic')}catch(e){}if(ok==='1'||asked||!SR||PREF.silent||window.__sr!=null){go();return}asked=true;note('マイクやAIの許可を聞かれたら「許可」をえらんでください。');
  var r,d=false;function fin(y){if(d)return;d=true;try{r.abort()}catch(e){}if(y){try{localStorage.setItem('sc30-mic','1')}catch(e){}note('');go()}else note('マイクが使えませんでした。許可したあとは、もう一度押してください。Claudeアプリの中ではマイクが使えないので、Chromeで開いてください。指だけで試す時は、下の「話せないモード」を入れてください。')}
  try{r=new SR();r.lang='en-US';r.onaudiostart=function(){fin(true)};r.onstart=function(){setTimeout(function(){fin(true)},900)};r.onerror=function(e){fin(!/not-allowed|service|audio-capture/.test(e&&e.error||''))};r.onend=function(){setTimeout(function(){fin(false)},300)};r.start()}catch(e){fin(false)}}
 function note(t){msg0=t;var q=root&&root.querySelector('.ms');if(q)q.textContent=t}
 var CSS='#sc30p{position:fixed;inset:0;z-index:2500;background:#0d1226;color:#fff;overflow:auto;padding:max(18px,env(safe-area-inset-top)) 14px 24px;box-sizing:border-box;font-family:"M PLUS Rounded 1c",system-ui,sans-serif}#sc30p[hidden]{display:none}'
  +'#sc30p .in{max-width:520px;margin:0 auto}#sc30p h1{font-size:21px;margin:4px 0 6px;font-weight:800}#sc30p p{margin:6px 0 12px;font-size:14px;line-height:1.65;color:#d9e0f5}#sc30p .ms{color:#ffe08a;font-weight:800;min-height:1px}'
  +'#sc30p .g{background:#05070f;border:5px double #f4f1e8;border-radius:6px;padding:8px 10px;display:grid;gap:2px}#sc30p .g button{display:block;min-height:64px;text-align:left;font:inherit;font-weight:800;font-size:18px;color:#fff;background:none;border:0;padding:8px 6px;cursor:pointer}#sc30p .g button small{display:block;font-size:13px;font-weight:500;color:#b9c3e2;line-height:1.45}#sc30p button:focus-visible{outline:3px solid #ffe600}'
  +'#sc30p .f{margin-top:14px;display:flex;gap:10px;flex-wrap:wrap}#sc30p .f button{min-height:46px;font:inherit;font-weight:800;font-size:15px;color:#fff;background:#27325a;border:2px solid #f4f1e8;border-radius:8px;padding:6px 14px;cursor:pointer}#sc30p .f button[aria-pressed=true]{background:#ffe600;color:#10131f}'
  +'#sc30go{position:fixed;inset:0;z-index:2600;background:#05070f;color:#fff;display:flex;align-items:center;justify-content:center;font:800 22px "M PLUS Rounded 1c",system-ui,sans-serif;transition:opacity .4s}#chkBtn,#chkPan{display:none!important}.pkmov{z-index:2700!important}';
 function nm(k,t){return t}
 function sm(k,a){return a[Math.min(2,MEET3.to(k).n())]}
 function home(on){
  if(!root){var s=E('style');s.textContent=CSS;document.head.appendChild(s);root=E('div');root.id='sc30p';document.body.appendChild(root)}
  if(!on){root.hidden=true;return}root.hidden=false;root.textContent='';var w=E('div','in');root.appendChild(w);w.appendChild(E('h1','','スタッフの人柄 試作4'));w.appendChild(E('p','','2つの町の、店の人に会いに行きます。あなたが話した事が、次に行った時のお店に出てきます。途中でやめる時は、左上のボタンです。'));
  var g=E('div','g');[['n',nm('nyc','ニューヨークのベーグル屋'),sm('nyc',['長い列の店に、並んでみる','ベーグル屋へ、また行く','つぎの日、また行く。何か できているかも']),function(){MEET3.to('nyc').warm();play(MEET3.next())}],['b',nm('lis','リスボンのお菓子屋'),sm('lis',['切符を届けてくれた人に、会いに行く','切符を届けてくれた人に、会いに行く','つぎの日、また行く。何か できているかも']),function(){MEET3.to('lis').warm();play(MEET3.next())}],['a','リスボンの はじめの話','試作2と同じ。出会いから見る',function(){MEET3.to('lis');play('s2_shop')}]].forEach(function(r){var b=E('button','',r[1]);b.type='button';b.setAttribute('data-k',r[0]);b.appendChild(E('small','',r[2]));b.addEventListener('click',function(){gate(r[3])});g.appendChild(b)});w.appendChild(g);
  var ms=E('p','ms',msg0);ms.setAttribute('role','status');w.appendChild(ms);var f=E('div','f'),q=E('button','','話せないモード');q.type='button';q.setAttribute('aria-pressed',PREF.silent?'true':'false');q.addEventListener('click',function(){PREF.silent=PREF.silent?0:1;q.setAttribute('aria-pressed',PREF.silent?'true':'false');note(PREF.silent?'指で単語を押して進む形にしました。':'声で話す形に戻しました。')});f.appendChild(q);var z=E('button','','前の話を消す');z.type='button';z.addEventListener('click',function(){MEET3.clear();home(true);note('消しました。はじめから会う形に戻りました。')});f.appendChild(z);w.appendChild(f);
  w.appendChild(E('p','','人物と出来事は、作り話です。声の聞き取りは、いまのゲームと同じブラウザの機能を使います。声は録音しません。自由に話す所だけ、話した言葉が文字になってこのページのAI（Claude）へ送られ、返事が作られます。あなたのClaudeの使用量を少し使います。名前や住所は話さないでください。次に会う時のために残すのは、1人につき、話した物の言葉1つと会った回数だけで、このスマホの中に置きます。自由に話す所の声は、スマホの読み上げです。'));msg0=''}
 return {home:home,end:end,play:play}})();
/* 地図の代わり: 会話が終わって来た時は次へ、✕ で来た時は入口へ */
showMap=function(){var S=G.scene;G.phase='idle';try{clw244Clear()}catch(e){}if(S&&S.sc30done){SC30.end(S);return}G.view='map';G.sid++;clearTimers();stopSay();try{Snd.go(null)}catch(e){}G.scene=null;G.camp=null;luHelp=false;luTalk=false;speaker=null;STORY2.reset();$m('sceneView').hidden=true;$m('boothView').hidden=true;$m('mapView').hidden=true;SC30.home(true)};
var fin30=finishScene;finishScene=function(){if(G.scene)G.scene.sc30done=1;return fin30.apply(this,arguments)};
setTimeout(function(){showMap()},0);
