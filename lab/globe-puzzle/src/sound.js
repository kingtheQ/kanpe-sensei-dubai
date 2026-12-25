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
    tick:function(t,v){osc('sine',210+60*v,130,t,.05+.07*v,.002,.035)},                       /* 木の軸がころころ鳴る */
    open:function(t){[523,659,784,1047].forEach(function(f,i){bell(f/2,t+i*.09,.16,.6)});osc('sine',110,330,t,.10,.3,.6)},
    rise:function(t){[392,523].forEach(function(f,i){bell(f,t+i*.08,.12,.35)})},
    grab:function(t){osc('sine',300,430,t,.20,.004,.07)},
    back:function(t){osc('sine',330,220,t,.10,.004,.10)},
    fly:function(t){osc('sine',220,520,t,.07,.10,.16)},
    snap:function(t,n){hit(1500,2.2,t,.75,.012);hit(900,3,t+.028,.95,.02);osc('sine',190,88,t+.026,.60,.001,.11);osc('triangle',620,420,t+.026,.22,.001,.03);   /* カチッ(2段)＋コトン */
      var r=[523.25,659.25,783.99][n]||523.25;bell(r,t+.10,.20,1.1);bell(r*1.5,t+.18,.12,.9);if(n===2)bell(1046.5,t+.27,.13,1.2)},
    miss:function(t){osc('sine',190,120,t,.34,.004,.12);osc('sine',150,205,t+.11,.18,.02,.14)},   /* ボヨン */
    end:function(t){[262,330,392,523,659,784].forEach(function(f,i){bell(f,t+i*.11,.15,1.5)});[131,196,262].forEach(function(f){osc('triangle',f,f,t+.66,.07,.25,2.2)})}
  };
  return {boot:boot,play:function(n,v){if(!A||A.state!=='running')return;var t=A.currentTime+.002;
      if(n==='say'){var b=V[v];if(!b)return;var s=A.createBufferSource(),g=A.createGain();s.buffer=b;g.gain.value=1.6;s.connect(g);g.connect(out);s.start(t+(this.quick?0:.42));this.quick=false;return}
      if(S[n])S[n](t,v||0)},mute:function(m){muted=m;if(out)out.gain.setTargetAtTime(m?0:.9,A.currentTime,.01)},state:function(){return A?A.state+' '+Object.keys(V).length:'なし'}};
}
