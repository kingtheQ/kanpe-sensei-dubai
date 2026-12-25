/* 音: 全部この中で計算して鳴らす(国の名前の声だけ mp3)。高いシャカシャカした音は使わない(キング) */
function Sound(voices){
  var A=null,out=null,V={},muted=false,noise=null;
  function boot(){if(!A){var K=window.AudioContext||window.webkitAudioContext;if(!K)return;try{A=new K({latencyHint:'interactive'})}catch(e){return}
      out=A.createGain();out.gain.value=muted?0:.9;var c=A.createDynamicsCompressor();c.threshold.value=-10;c.ratio.value=6;out.connect(c);c.connect(A.destination);
      noise=A.createBuffer(1,A.sampleRate*.25,A.sampleRate);var d=noise.getChannelData(0);for(var i=0;i<d.length;i++)d[i]=Math.random()*2-1;
      Object.keys(voices).forEach(function(k){var s=atob(voices[k]),b=new Uint8Array(s.length);for(var i=0;i<s.length;i++)b[i]=s.charCodeAt(i);A.decodeAudioData(b.buffer,function(x){V[k]=x},function(){})})}
    if(A.state!=='running')A.resume().catch(function(){})}
  function env(t,g,a,d){var e=A.createGain();e.gain.setValueAtTime(0.0001,t);e.gain.linearRampToValueAtTime(g,t+a);e.gain.exponentialRampToValueAtTime(.0001,t+a+d);e.connect(out);return e}
  function osc(ty,f0,f1,t,g,a,d){var o=A.createOscillator();o.type=ty;o.frequency.setValueAtTime(f0,t);if(f1!==f0)o.frequency.exponentialRampToValueAtTime(f1,t+a+d*.7);o.connect(env(t,g,a,d));o.start(t);o.stop(t+a+d+.05)}
  function hit(f,q,t,g,d){var s=A.createBufferSource(),b=A.createBiquadFilter();s.buffer=noise;b.type='bandpass';b.frequency.value=f;b.Q.value=q;s.connect(b);b.connect(env(t,g,.001,d));s.start(t);s.stop(t+d+.03)}
  function bell(f,t,g,d){osc('sine',f,f,t,g,.004,d);osc('sine',f*2,f*2,t,g*.28,.003,d*.5);osc('triangle',f*3.01,f*3.01,t,g*.07,.002,d*.18)}
  var S={
    tick:function(t,v){osc('triangle',560+160*v,330,t,.10+.13*v,.001,.030);osc('sine',240,150,t,.10+.10*v,.002,.035)},                       /* 木の軸がころころ鳴る */
    open:function(t){[523,659,784,1047].forEach(function(f,i){bell(f/2,t+i*.09,.16,.6)});osc('sine',110,330,t,.10,.3,.6)},
    rise:function(t){osc('sine',260,430,t,.16,.012,.09)},                                        /* ぽこっ(ピースが浮く) */
    grab:function(t){osc('sine',300,430,t,.20,.004,.07)},
    back:function(t){osc('sine',330,220,t,.10,.004,.10)},
    fly:function(t){osc('sine',220,520,t,.07,.10,.16)},
    snap:function(t){   /* カチャッ: 当たる→かみ合う→おさまる。鐘の音は入れない(キング 2026-12-26) */
      hit(3100,1.3,t,2.6,.007);hit(1700,2.4,t+.001,2.2,.016);osc('triangle',1150,760,t,.20,.001,.018);
      hit(2300,1.4,t+.055,3.4,.009);hit(1050,2.0,t+.056,4.2,.026);osc('triangle',820,470,t+.055,.46,.001,.034);osc('sine',230,110,t+.056,.66,.001,.075);
      hit(1500,3.0,t+.088,.7,.012)},
    miss:function(t){osc('triangle',360,215,t,.34,.004,.12);osc('triangle',250,345,t+.11,.22,.02,.15)},   /* ボヨン */
    end:function(t){[262,330,392,523,659,784].forEach(function(f,i){bell(f,t+i*.11,.15,1.5)});[131,196,262].forEach(function(f){osc('triangle',f,f,t+.66,.07,.25,2.2)})}
  };
  return {boot:boot,play:function(n,v){if(!A||A.state!=='running')return;var t=A.currentTime+.002;
      if(n==='say'||n==='again'){var b=V[v];if(!b)return;var s=A.createBufferSource(),g=A.createGain();s.buffer=b;g.gain.value=1.25;s.connect(g);g.connect(out);s.start(t+(n==='say'?.26:0));return}
      if(S[n])S[n](t,v||0)},mute:function(m){muted=m;if(out)out.gain.setTargetAtTime(m?0:.9,A.currentTime,.01)},state:function(){return A?A.state+' '+Object.keys(V).length:'なし'}};
}
