/* 移動音(2026-12-17 キング依頼「環境音は入っているので、移動音だけ。移動手段ごとに分ける」)。
   音はすべてコードで作る(Web Audio。録音・外部の音源・音声ファイルなし)。環境音(amb236)とは別の層で、地図の移動のあいだだけ鳴る。
   手段ごとの音(makeMove241.KINDS が正本。報告・検査もここを読む):
     taxi   タクシー : エンジン「ブーン」(のこぎり波 約92Hz をローパスで丸め、ゆっくり脈打つ。出だしだけ音が上がる)＋路面のごく小さい音
     train  電車     : 「ガタゴト」(ガタ・ゴトの2拍をくり返すレールの継ぎ目の音＋低いごろごろ)
     tram   路面電車 : 電車より少し速く軽い「ガタゴト」
     bus    バス     : タクシーより低く太いエンジンと、路面の音
     boat   船       : 低い「ポンポン」というエンジンと、ゆっくり寄せる水の音
     walk   歩き     : 足音(控えめ。左右で高さを変える。絵の足の出る回数に合わせて step() を呼ぶ)
     plane  飛行機   : 離陸(エンジンが上がる＋滑走路のガタガタ→車輪が浮く)→巡航→着陸(エンジンが下がる→ドスン→ごろごろ)。plane(秒) で1回ぶん
   決まり: 高い音(約 3.5kHz 超)は入れない(シャカシャカしない・rules.md)。音量は 0.12 以下で作る(環境音より小さい)。
          スマホの小さなスピーカーは 100Hz 未満がほぼ出ないので、低い音は倍音(ローパスの手前)で聞かせる。
   つかいかた: var M=makeMove241({ac:()=>AudioContext|null, out:(a)=>出力ノード, on:()=>音が ON か, vol:()=>音量の倍率});
             M.set('taxi') / M.step() / M.stop() / M.plane(5.5)
   声(マイク)の間は、Snd 側のマスターが止まる(duck)ので、ここでは何もしない。 */
function makeMove241(env){
 var cur=null,nbuf=null,nbac=null,sn=0,GUARD=22000,lvl=0.9;
 var KN={taxi:1,train:1,tram:1,bus:1,boat:1,walk:1};
 function norm(k){k=String(k||'');return KN[k]?k:'taxi'}   /* 知らない乗り物はタクシー(onemap の絵の決まりと同じ) */
 function A(){try{if(!env.on())return null;var a=env.ac();if(!a||a.state==='closed')return null;return a}catch(e){return null}}
 function NB(a){if(nbuf&&nbac===a)return nbuf;var b=a.createBuffer(1,Math.max(1,Math.floor(a.sampleRate*2)),a.sampleRate),d=b.getChannelData(0),i,s=12345;
  for(i=0;i<d.length;i++){s=(s*16807)%2147483647;d[i]=s/1073741823-1}nbuf=b;nbac=a;return b}
 /* 1回だけ鳴る音 */
 function osc(a,dst,type,f0,f1,t,d,v){var x=a.createOscillator(),g=a.createGain();x.type=type;x.frequency.setValueAtTime(f0,t);if(f1&&f1!==f0)x.frequency.exponentialRampToValueAtTime(f1,t+d);
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+Math.min(.012,d/3));g.gain.exponentialRampToValueAtTime(.0001,t+d);x.connect(g);g.connect(dst);x.start(t);x.stop(t+d+.03)}
 function nz(a,dst,t,d,v,fr,type,q){var s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();s.buffer=NB(a);f.type=type||'bandpass';f.frequency.value=fr;if(q)f.Q.value=q;
  g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+d);s.connect(f);f.connect(g);g.connect(dst);s.start(t);s.stop(t+d+.03)}
 /* ずっと鳴る音(止めるときに c.nodes をまとめて止める) */
 function loopNz(a,c,dst,fr,type,q,v,lfoHz,lfoDepth){var s=a.createBufferSource(),f=a.createBiquadFilter(),g=a.createGain();s.buffer=NB(a);s.loop=true;f.type=type;f.frequency.value=fr;f.Q.value=q||.7;g.gain.value=v;
  if(lfoHz){var l=a.createOscillator(),lg=a.createGain();l.frequency.value=lfoHz;lg.gain.value=lfoDepth;l.connect(lg);lg.connect(g.gain);l.start();c.nodes.push(l)}
  s.connect(f);f.connect(g);g.connect(dst);s.start();c.nodes.push(s)}
 /* エンジン: のこぎり波(基本音 f)を丸め(lp)、ゆっくり脈打たせる(rate Hz・depth 割合)。出だしは 0.7倍の高さから上がる */
 function engine(a,c,dst,o){var t=a.currentTime,x=a.createOscillator(),x2=a.createOscillator(),f=a.createBiquadFilter(),g=a.createGain(),l=a.createOscillator(),lg=a.createGain();
  x.type='sawtooth';x.frequency.setValueAtTime(o.f*.7,t);x.frequency.exponentialRampToValueAtTime(o.f,t+.55);
  x2.type='triangle';x2.frequency.setValueAtTime(o.f*1.5,t);x2.frequency.exponentialRampToValueAtTime(o.f*2.02,t+.55);
  f.type='lowpass';f.frequency.value=o.lp;f.Q.value=1.8;g.gain.value=o.v;
  l.frequency.value=o.rate;lg.gain.value=o.v*o.depth;l.connect(lg);lg.connect(g.gain);
  var g2=a.createGain();g2.gain.value=.5;x2.connect(g2);g2.connect(f);x.connect(f);f.connect(g);g.connect(dst);
  x.start(t);x2.start(t);l.start(t);c.nodes.push(x,x2,l);
  loopNz(a,c,dst,o.road,'lowpass',.6,o.roadV,0,0)}
 /* くり返しの音(電車・船): いまから period 秒ごとに fn(時刻) を鳴らす。先読みして置く */
 function pulse(a,c,period,fn){c.next=a.currentTime+.04;
  function run(){if(cur!==c)return;var lim=a.currentTime+.3;while(c.next<lim){fn(c.next);c.next+=period}}
  c.tm=setInterval(run,60);run()}
 var REC={
  taxi:function(a,c,dst){engine(a,c,dst,{f:92,lp:700,rate:9,depth:.28,v:.085,road:240,roadV:.02})},
  bus:function(a,c,dst){engine(a,c,dst,{f:68,lp:520,rate:6.5,depth:.34,v:.1,road:200,roadV:.03})},
  train:function(a,c,dst){loopNz(a,c,dst,170,'lowpass',.6,.05,0,0);loopNz(a,c,dst,520,'bandpass',.5,.007,0,0);
   pulse(a,c,.62,function(t){nz(a,dst,t,.06,.1,1250,'bandpass',1.6);osc(a,dst,'sine',150,70,t,.09,.06);nz(a,dst,t+.15,.07,.08,880,'bandpass',1.4);osc(a,dst,'sine',130,62,t+.15,.1,.05)})},
  tram:function(a,c,dst){loopNz(a,c,dst,200,'lowpass',.6,.04,0,0);
   pulse(a,c,.5,function(t){nz(a,dst,t,.05,.085,1450,'bandpass',1.8);osc(a,dst,'sine',170,80,t,.08,.05);nz(a,dst,t+.12,.055,.07,1000,'bandpass',1.5);osc(a,dst,'sine',150,70,t+.12,.08,.04)})},
  boat:function(a,c,dst){loopNz(a,c,dst,520,'bandpass',.6,.02,.5,.012);loopNz(a,c,dst,160,'lowpass',.6,.03,0,0);
   pulse(a,c,.27,function(t){osc(a,dst,'sawtooth',105,80,t,.12,.045);nz(a,dst,t,.08,.03,380,'lowpass',.7)})},
  walk:function(){}   /* 足音は step() で1歩ずつ */
 };
 function halt(fade){var c=cur;cur=null;if(!c)return;clearTimeout(c.guard);clearInterval(c.tm);
  try{var t=c.a.currentTime;c.mg.gain.cancelScheduledValues(t);c.mg.gain.setValueAtTime(Math.max(.0001,c.mg.gain.value),t);c.mg.gain.linearRampToValueAtTime(.0001,t+fade);
   c.nodes.forEach(function(n){try{n.stop(t+fade+.05)}catch(e){}});setTimeout(function(){try{c.mg.disconnect()}catch(e){}},(fade+.2)*1000)}catch(e){}}
 function open(kind,ms){var a=A();if(!a)return null;var t=a.currentTime,mg=a.createGain();mg.gain.setValueAtTime(.0001,t);mg.gain.linearRampToValueAtTime(Math.max(.0001,env.vol()*lvl),t+(kind==='walk'?.02:.15));mg.connect(env.out(a));
  var c={kind:kind,a:a,mg:mg,nodes:[],tm:0,next:0,guard:0};c.guard=setTimeout(function(){if(cur===c)halt(.3)},ms||GUARD);return c}
 function set(kind){var k=norm(kind);if(cur&&cur.kind===k)return k;halt(.12);var c=open(k);if(!c)return null;cur=c;REC[k](c.a,c,c.mg);return k}
 /* 歩きの1歩。絵の足が替わるたびに呼ぶ。小さく・短く・左右で高さを変える */
 function step(){var c=cur;if(!c||c.kind!=='walk')return false;var a=c.a,t=a.currentTime+.004,L=(sn++%2);
  osc(a,c.mg,'sine',L?124:104,52,t,.06,.03);nz(a,c.mg,t,.035,.026,L?1150:900,'lowpass',.7);return true}
 function stop(){halt(.25)}
 /* 飛行機 1回ぶん(秒)。離陸(エンジンが上がる・滑走路のガタガタ・車輪が浮く)→巡航→着陸(エンジンが下がる・ドスン・ごろごろ) */
 function planPlan(T){T=Math.max(3,+T||5.5);var up=Math.min(1.8,T*.33),dn=Math.min(1.8,T*.33);
  return {T:T,takeoff:[0,up],cruise:[up,T-dn],landing:[T-dn,T],liftoff:+(up*.62).toFixed(3),touch:+(T-dn*.55).toFixed(3)}}
 function plane(T){var P=planPlan(T);halt(.1);var c=open('plane',(P.T+3)*1000);if(!c)return null;cur=c;var a=c.a,dst=c.mg,t0=a.currentTime+.03,e=function(s){return t0+s};
  /* エンジン本体: 高さ・丸め・大きさを 1本の曲線で動かす */
  var x=a.createOscillator(),x2=a.createOscillator(),f=a.createBiquadFilter(),g=a.createGain(),g2=a.createGain();
  x.type='sawtooth';x2.type='triangle';f.type='lowpass';f.Q.value=1.2;
  x.frequency.setValueAtTime(90,e(0));x.frequency.exponentialRampToValueAtTime(250,e(P.takeoff[1]));x.frequency.exponentialRampToValueAtTime(165,e(P.takeoff[1]+.9));
  x.frequency.setValueAtTime(165,e(P.landing[0]));x.frequency.exponentialRampToValueAtTime(215,e(P.touch));x.frequency.exponentialRampToValueAtTime(105,e(P.T));
  x2.frequency.setValueAtTime(135,e(0));x2.frequency.exponentialRampToValueAtTime(375,e(P.takeoff[1]));x2.frequency.exponentialRampToValueAtTime(248,e(P.takeoff[1]+.9));
  x2.frequency.setValueAtTime(248,e(P.landing[0]));x2.frequency.exponentialRampToValueAtTime(320,e(P.touch));x2.frequency.exponentialRampToValueAtTime(158,e(P.T));
  f.frequency.setValueAtTime(380,e(0));f.frequency.linearRampToValueAtTime(1500,e(P.takeoff[1]));f.frequency.linearRampToValueAtTime(800,e(P.takeoff[1]+.9));
  f.frequency.setValueAtTime(800,e(P.landing[0]));f.frequency.linearRampToValueAtTime(1100,e(P.touch));f.frequency.linearRampToValueAtTime(420,e(P.T));
  g.gain.setValueAtTime(.0001,e(0));g.gain.linearRampToValueAtTime(.075,e(P.takeoff[1]));g.gain.linearRampToValueAtTime(.04,e(P.takeoff[1]+.9));
  g.gain.setValueAtTime(.04,e(P.landing[0]));g.gain.linearRampToValueAtTime(.065,e(P.touch));g.gain.linearRampToValueAtTime(.0001,e(P.T+.25));
  g2.gain.value=.5;x2.connect(g2);g2.connect(f);x.connect(f);f.connect(g);g.connect(dst);
  x.start(e(0));x2.start(e(0));x.stop(e(P.T+.4));x2.stop(e(P.T+.4));
  /* 風を切る音(上がる・巡航・下がる) */
  var w=a.createBufferSource(),wf=a.createBiquadFilter(),wg=a.createGain();w.buffer=NB(a);w.loop=true;wf.type='bandpass';wf.frequency.value=650;wf.Q.value=.5;
  wg.gain.setValueAtTime(.0001,e(0));wg.gain.linearRampToValueAtTime(.03,e(P.takeoff[1]));wg.gain.linearRampToValueAtTime(.014,e(P.takeoff[1]+.9));wg.gain.setValueAtTime(.014,e(P.landing[0]));wg.gain.linearRampToValueAtTime(.034,e(P.touch));wg.gain.linearRampToValueAtTime(.0001,e(P.T+.25));
  w.connect(wf);wf.connect(wg);wg.connect(dst);w.start(e(0));w.stop(e(P.T+.4));
  /* 滑走路のガタガタ: 離陸は車輪が浮くまで、着陸はドスンのあとから(だんだん小さく) */
  function rumble(s0,s1,v0,v1){var r=a.createBufferSource(),rf=a.createBiquadFilter(),rg=a.createGain(),l=a.createOscillator(),lg=a.createGain();r.buffer=NB(a);r.loop=true;rf.type='lowpass';rf.frequency.value=230;rf.Q.value=.7;
   rg.gain.setValueAtTime(.0001,e(s0));rg.gain.linearRampToValueAtTime(v0,e(s0+.12));rg.gain.linearRampToValueAtTime(v1,e(s1));rg.gain.linearRampToValueAtTime(.0001,e(s1+.12));
   l.frequency.value=15;lg.gain.value=v0*.6;l.connect(lg);lg.connect(rg.gain);r.connect(rf);rf.connect(rg);rg.connect(dst);r.start(e(s0));r.stop(e(s1+.2));l.start(e(s0));l.stop(e(s1+.2))}
  rumble(.05,P.liftoff,.05,.03);
  osc(a,dst,'sine',110,60,e(P.liftoff+.45),.14,.05);   /* 車輪をしまう「コトン」 */
  /* 着陸: ドスン(車輪が地面に着く)＋ごろごろ＋逆噴射のうなり */
  osc(a,dst,'sine',130,46,e(P.touch),.2,.1);nz(a,dst,e(P.touch),.16,.06,520,'lowpass',.7);
  rumble(P.touch+.05,P.T,.055,.012);
  var rv=a.createBufferSource(),rvf=a.createBiquadFilter(),rvg=a.createGain();rv.buffer=NB(a);rv.loop=true;rvf.type='bandpass';rvf.frequency.value=720;rvf.Q.value=.8;
  rvg.gain.setValueAtTime(.0001,e(P.touch));rvg.gain.linearRampToValueAtTime(.04,e(P.touch+.12));rvg.gain.linearRampToValueAtTime(.0001,e(P.T+.2));rv.connect(rvf);rvf.connect(rvg);rvg.connect(dst);rv.start(e(P.touch));rv.stop(e(P.T+.3));
  c.nodes.push(x,x2,w,rv);return P}
 try{document.addEventListener('visibilitychange',function(){if(document.hidden)halt(.05)})}catch(e){}
 return {set:set,step:step,stop:stop,plane:plane,planPlan:planPlan,now:function(){return cur?cur.kind:null},kinds:Object.keys(KN).concat(['plane'])}}
/* 手段ごとの音の説明(報告・検査用の正本) */
makeMove241.KINDS={
 taxi:['タクシー','エンジン「ブーン」(約92Hzののこぎり波をローパスで丸め、ゆっくり脈打つ。出だしだけ音が上がる)'],
 train:['電車','レールの継ぎ目「ガタゴト」(ガタ・ゴトの2拍を0.62秒ごとにくり返す＋低いごろごろ)'],
 tram:['路面電車','電車より速く軽い「ガタゴト」(0.5秒ごと)'],
 bus:['バス','タクシーより低く太いエンジンと路面の音'],
 boat:['船','低い「ポンポン」というエンジンと、ゆっくり寄せる水の音'],
 walk:['歩き','足音(控えめ。左右で高さを変える。絵の足が替わるたびに1歩)'],
 plane:['飛行機','離陸(エンジンが上がる・滑走路のガタガタ・車輪が浮く)→巡航→着陸(エンジンが下がる・ドスン・ごろごろ)']};
