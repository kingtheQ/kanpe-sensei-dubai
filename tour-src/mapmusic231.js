/* タスク231: マップの音楽。どの都市も同じメロディ・同じ低音・同じ速さ。都市ごとに楽器(音色)だけを変える。
   データ(メロディ・低音・打楽器の位置・都市ごとの楽器)は mapmusic231_data.py が入れる。音はすべてコードで作る(音声ファイルなし)。
   この部品は Snd の中に入る(tone・noise・hz・AC・kg・ngt を使う)。 */
function mm231D(){return mm231D.d||(mm231D.d=/*MM231DATA*/null)}
/* 1音: 発振器 → (フィルター) → 音量の山 → kg。o: type, v(音量), att(立ち上がり), sus(伸ばす=1), det(ずらす倍率), lp/lp2(フィルターの始めと終わり), bp(帯域), q,
   vib(ふるえの深さ 倍率), vibHz, vibAt(ふるえ始め 秒), from(出だしの高さの倍率。すべって本来の高さへ) */
function mmo(f,t,d,o){
 var x=AC.createOscillator(),g=AC.createGain(),n=x,v=Math.max(.0002,o.v),a=o.att||.005;x.type=o.type||'sine';
 var f0=f*(o.det||1);x.frequency.setValueAtTime(o.from?f0*o.from:f0,t);if(o.from)x.frequency.exponentialRampToValueAtTime(f0,t+(o.glide||.06));
 if(o.lp||o.bp){var fl=AC.createBiquadFilter();fl.type=o.bp?'bandpass':'lowpass';fl.Q.value=o.q||.7;fl.frequency.setValueAtTime(o.bp||o.lp,t);if(o.lp2)fl.frequency.exponentialRampToValueAtTime(o.lp2,t+Math.min(d,.35));x.connect(fl);n=fl}
 if(o.vib){var l=AC.createOscillator(),lg=AC.createGain();l.frequency.value=o.vibHz||5.5;lg.gain.setValueAtTime(0,t);lg.gain.linearRampToValueAtTime(f0*o.vib,t+(o.vibAt||.15)+.1);l.connect(lg);lg.connect(x.frequency);l.start(t);l.stop(t+d+.1)}
 g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v,t+a);
 if(o.sus){g.gain.setValueAtTime(v,t+Math.max(a,d-.08));g.gain.exponentialRampToValueAtTime(.0001,t+d)}else g.gain.exponentialRampToValueAtTime(.0001,t+d);
 n.connect(g);g.connect(kg);x.start(t);x.stop(t+d+.05)}
/* メロディの楽器(f=高さ Hz, t=時刻, d=音の長さ 秒, v=音量) */
var MM231L={
 koto:function(f,t,d,v){var r=Math.max(.9,d*1.3);mmo(f,t,r,{type:'triangle',v:v,from:1.025,glide:.07});mmo(f*2,t,r*.45,{type:'square',v:v*.12,lp:2600,lp2:900});mmo(f*3,t,.12,{type:'sawtooth',v:v*.08,lp:4000});noise(t,.02,v*.6,3500,'bandpass',2)},
 kalimba:function(f,t,d,v){mmo(f,t,1.2,{v:v*1.1});mmo(f*5.95,t,.09,{v:v*.3});mmo(f*2,t,.35,{v:v*.15});noise(t,.012,v*.5,2800,'bandpass',3)},
 oud:function(f,t,d,v){mmo(f,t,Math.max(.6,d*1.2),{type:'sawtooth',v:v*.75,lp:2200,lp2:520,q:2});mmo(f,t,Math.max(.6,d*1.2),{type:'triangle',v:v*.4,det:1.004});noise(t,.03,v*.5,1500,'bandpass',1.5)},
 celesta:function(f,t,d,v){mmo(f,t,1.8,{v:v*.9});mmo(f*4,t,.6,{v:v*.22});mmo(f*2.76,t,.9,{v:v*.12});mmo(f*5.4,t,.25,{v:v*.08})},
 bouzouki:function(f,t,d,v){var r=Math.max(.45,d*.9);mmo(f,t,r,{type:'sawtooth',v:v*.4,det:.997,bp:2400,q:1});mmo(f,t,r,{type:'sawtooth',v:v*.4,det:1.003,bp:2400,q:1});mmo(f*2,t,r*.6,{type:'square',v:v*.1,lp:5000});noise(t,.015,v*.6,5000,'highpass')},
 mandolin:function(f,t,d,v){var k=Math.max(1,Math.round(d/.075)),i;for(i=0;i<k;i++){var w=i?.65:1;mmo(f,t+i*.075,.12,{type:'triangle',v:v*.8*w});mmo(f*2,t+i*.075,.07,{type:'square',v:v*.12*w,lp:3500})}},
 accordion:function(f,t,d,v){var o={type:'sawtooth',v:v*.32,att:.03,sus:1,lp:2000};mmo(f,t,d*.96,Object.assign({det:.996},o));mmo(f,t,d*.96,Object.assign({det:1.004},o));mmo(f*2,t,d*.96,{type:'square',v:v*.1,att:.03,sus:1,lp:2400})},
 organ:function(f,t,d,v){[1,2,3,4,8].forEach(function(h,i){mmo(f*h,t,d*.96,{v:v*[.42,.32,.16,.12,.05][i],att:.02,sus:1})})},
 ukulele:function(f,t,d,v){mmo(f,t,.55,{type:'triangle',v:v});mmo(f*2,t,.3,{v:v*.3});mmo(f*3,t,.12,{type:'square',v:v*.06,lp:3000});noise(t,.03,v*.5,2200,'bandpass',1)},
 whistle:function(f,t,d,v){mmo(f*2,t,d*.95,{v:v*.55,att:.04,sus:1,vib:.007,vibHz:5.5,vibAt:.18});mmo(f,t,d*.95,{v:v*.18,att:.04,sus:1});noise(t,Math.max(.1,d*.6),v*.08,f*2,'bandpass',6)},
 erhu:function(f,t,d,v){mmo(f,t,d*.97,{type:'sawtooth',v:v*.45,att:.07,sus:1,bp:1100,q:1.6,from:.97,glide:.09,vib:.012,vibHz:6,vibAt:.12});mmo(f*2,t,d*.97,{type:'sawtooth',v:v*.12,att:.07,sus:1,bp:2600,q:2})},
 sax:function(f,t,d,v){mmo(f,t,d*.95,{type:'sawtooth',v:v*.5,att:.04,sus:1,lp:900,lp2:1800,vib:.006,vibHz:5,vibAt:.25});mmo(f,t,d*.95,{type:'square',v:v*.14,att:.04,sus:1,bp:1400,q:3});noise(t,Math.max(.08,d*.5),v*.05,1800,'bandpass',4)},
 guitarra:function(f,t,d,v){var r=Math.max(.9,d*1.4);mmo(f,t,r,{type:'sawtooth',v:v*.4,lp:4200,lp2:1300});mmo(f,t,r,{type:'triangle',v:v*.4,det:1.006});mmo(f*2,t,r*.7,{type:'triangle',v:v*.18});noise(t,.012,v*.6,6000,'highpass')},
 brass:function(f,t,d,v){mmo(f,t,d*.95,{type:'sawtooth',v:v*.5,att:.05,sus:1,lp:400,lp2:2200,q:1.2});mmo(f*.5,t,d*.95,{type:'sine',v:v*.08,att:.05,sus:1})},
 ranat:function(f,t,d,v){mmo(f,t,.32,{v:v*1.1});mmo(f*3.93,t,.08,{v:v*.35});noise(t,.015,v*.7,2500,'bandpass',2)}
};
/* 低音の楽器 */
var MM231B={
 soft:function(f,t,d,v){mmo(f,t,d,{v:v,att:.4})},
 marimba:function(f,t,d,v){[0,2,4,6].forEach(function(i){mmo(f,t+i*d/8,.35,{v:v*.9});mmo(f*4,t+i*d/8,.06,{v:v*.2})})},
 pluck:function(f,t,d,v){mmo(f,t,Math.min(d,1.2),{type:'triangle',v:v*1.1,lp:900})},
 oompah:function(f,t,d,v){[0,4].forEach(function(i){mmo(f,t+i*d/8,d/8*1.6,{type:'square',v:v*.35,lp:700,att:.01})});[2,6].forEach(function(i){mmo(f*2,t+i*d/8,d/8*1.4,{type:'sawtooth',v:v*.2,lp:1200,att:.01})})},
 pedal:function(f,t,d,v){mmo(f,t,d*.97,{v:v*.9,att:.05,sus:1});mmo(f*2,t,d*.97,{v:v*.35,att:.05,sus:1})},
 didge:function(f,t,d,v){var x=AC.createOscillator(),fl=AC.createBiquadFilter(),g=AC.createGain(),l=AC.createOscillator(),lg=AC.createGain();x.type='sawtooth';x.frequency.setValueAtTime(f,t);
  fl.type='lowpass';fl.Q.value=6;fl.frequency.setValueAtTime(420,t);l.frequency.value=1.6;lg.gain.value=260;l.connect(lg);lg.connect(fl.frequency);
  g.gain.setValueAtTime(.0001,t);g.gain.exponentialRampToValueAtTime(v*.5,t+.15);g.gain.setValueAtTime(v*.5,t+d-.1);g.gain.exponentialRampToValueAtTime(.0001,t+d);
  x.connect(fl);fl.connect(g);g.connect(kg);x.start(t);x.stop(t+d+.05);l.start(t);l.stop(t+d+.05)},
 upright:function(f,t,d,v){[0,2,4,6].forEach(function(i){mmo(f,t+i*d/8,.4,{type:'triangle',v:v*.9,lp:600})})},
 tuba:function(f,t,d,v){[0,4].forEach(function(i){mmo(f,t+i*d/8,d/8*3,{type:'sawtooth',v:v*.45,att:.03,sus:1,lp:450})})},
 gong:function(f,t,d,v){mmo(f,t,d*1.1,{v:v});mmo(f*2.4,t,d*.6,{v:v*.25});mmo(f*3.7,t,d*.3,{v:v*.1})}
};
/* 打楽器(w = 'a' 強 / 'b' 弱) */
var MM231P={
 none:function(){},
 taiko:function(t,w){var v=w==='a'?.32:.18,x=AC.createOscillator(),g=AC.createGain();x.type='sine';x.frequency.setValueAtTime(110,t);x.frequency.exponentialRampToValueAtTime(48,t+.3);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+.5);x.connect(g);g.connect(kg);x.start(t);x.stop(t+.55);noise(t,.05,v*.3,400,'lowpass')},
 djembe:function(t,w){if(w==='a')dum(t,.26);else{mmo(330,t,.12,{v:.12});noise(t,.06,.12,1800,'bandpass',1.4)}},
 darbuka:function(t,w){if(w==='a')dum(t,.22);else tak(t,.14)},
 sleigh:function(t,w){var k=w==='a'?3:2,i;for(i=0;i<k;i++)noise(t+i*.035,.06,.05,8000,'highpass')},
 tamburello:function(t,w){noise(t,.09,w==='a'?.09:.05,7000,'bandpass',1.5);if(w==='a')mmo(160,t,.12,{v:.08})},
 cowbell:function(t,w){var v=w==='a'?.05:.025;mmo(800,t,.25,{type:'square',v:v,bp:900,q:3});mmo(540,t,.25,{type:'square',v:v,bp:900,q:3})},
 ipu:function(t,w){var v=w==='a'?.24:.12,x=AC.createOscillator(),g=AC.createGain();x.type='sine';x.frequency.setValueAtTime(95,t);x.frequency.exponentialRampToValueAtTime(70,t+.15);g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.0001,t+.25);x.connect(g);g.connect(kg);x.start(t);x.stop(t+.3);noise(t,.04,v*.25,600,'lowpass')},
 clapsticks:function(t,w){noise(t,.025,w==='a'?.18:.1,2600,'bandpass',8);if(w==='a')noise(t+.11,.025,.1,2600,'bandpass',8)},
 woodblock:function(t,w){mmo(w==='a'?900:1200,t,.07,{v:w==='a'?.09:.06});noise(t,.02,.05,1500,'bandpass',5)},
 brush:function(t,w){noise(t,w==='a'?.18:.12,w==='a'?.035:.025,4500,'highpass')},
 snare:function(t,w){noise(t,.12,w==='a'?.12:.06,1800,'bandpass',.9);if(w==='a')mmo(190,t,.08,{v:.08})},
 ching:function(t,w){if(w==='a'){mmo(3150,t,.6,{v:.025});mmo(4870,t,.5,{v:.018})}else noise(t,.03,.05,6000,'highpass')}
};
function mm231K(city){var D=mm231D(),c=D.cities[city];
 return {city:city,mm231:1,
  bpm:function(){return ngt?D.bpm[1]:D.bpm[0]},
  amb:function(){loopNoise(300,.5,.010,.06,.005,'lowpass')},
  st:function(s,t,e){var q=s%D.steps,m=D.mel[q],b=D.bass[q],p=(q%8) in D.perc?D.perc[q%8]:null,nv=ngt?.7:1,R=typeof window!=='undefined'&&window.__MM231rec;
   if(m){MM231L[c.lead](hz(m[0]),t,e*m[1],.11*nv);if(R)R.push([city,'mel',m[0],q,m[1],c.lead,t])}
   if(b){MM231B[c.bass](hz(b[0]),t,e*b[1],.07*nv);if(R)R.push([city,'bass',b[0],q,b[1],c.bass,t])}
   if(p&&c.perc!=='none'){MM231P[c.perc](t,p);if(R)R.push([city,'perc',p,q,0,c.perc,t])}}}}
