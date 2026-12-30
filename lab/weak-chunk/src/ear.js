/* ===== 耳: 声の「長さ・山の数・大きさ」を、スマホの中だけで見る。声は送らない・録音しない・言葉は聞き取らない ===== */
const EARLIB=(()=>{
 /* x の o から N 個(30ミリ秒)。rms=大きさ v=声らしさ(周期の強さ 0〜1) */
 function frame(x,o,fs){const N=Math.round(fs*.03);let mu=0,e=0;for(let i=0;i<N;i++)mu+=x[o+i];mu/=N;for(let i=0;i<N;i++){const s=x[o+i]-mu;e+=s*s}
  const D=Math.max(1,Math.round(fs/5333)),L=Math.floor(N/D),y=new Float32Array(L);for(let i=0;i<L;i++){let s=0;for(let k=0;k<D;k++)s+=x[o+i*D+k];y[i]=s/D-mu}
  const r=fs/D;let v=0;for(let g=Math.floor(r/400);g<=Math.min(L-20,Math.ceil(r/75));g++){let a=0,b=0,c=0;for(let i=0;i+g<L;i++){a+=y[i]*y[i+g];b+=y[i]*y[i];c+=y[i+g]*y[i+g]}const z=a/Math.sqrt(b*c+1e-12);if(z>v)v=z}
  return {rms:Math.sqrt(e/N),v}}
 /* 1回の声をまとめる。push(こま,時刻ms) を続けて呼ぶ。言い終わったら {dur:声の長さms, peaks:山の数, loud} 、途中は null。
    end = これだけ静かなら言い終わり(ひと息の間は、切らない) */
 function hear(o){o=Object.assign({end:420,min:70,max:6000},o||{});let nf=.002,B=[],last=-1e9,pk=0,on=0;const self={talk:false,ms:0,loud:0};
  self.reset=()=>{B=[];last=-1e9;pk=0;on=0;self.talk=false;self.ms=0};
  self.set=k=>Object.assign(o,k);
  self.push=(f,t)=>{const vo=f.rms>Math.max(.004,nf*3.2,pk*.06)&&(f.v>.4||B.length>0&&t-last<90);
   nf=f.rms<nf?nf*.8+f.rms*.2:Math.min(.05,nf*(f.v>.5&&f.rms>nf*3?1.0005:1.01)+1e-6);self.loud=f.rms;
   if(vo){if(!B.length)on=t;last=t;pk=Math.max(pk,f.rms);self.talk=true}
   if(B.length||vo)B.push([t,f.rms,f.v]);
   if(B.length)self.ms=last-on+12;
   if(!B.length)return null;
   if(t-last<o.end&&t-on<o.max)return null;
   const r=sum(B,pk);self.reset();return r&&r.dur>=o.min?r:null};
  return self}
 function sum(B,pk){const th=pk*.1,q=B.filter(b=>b[1]>th&&b[2]>.25);if(q.length<2)return null;const a=q[0][0],z=q[q.length-1][0];
  /* 山の数: 大きさ(dB)をならして、前後の谷より3dB以上高い所 */
  const u=B.filter(b=>b[0]>=a-10&&b[0]<=z+10),d=u.map(b=>20*Math.log10(b[1]+1e-6)),s=d.map((_,i)=>{let n=0,t=0;for(let k=-1;k<=1;k++)if(d[i+k]!=null){t+=d[i+k];n++}return t/n});
  let n=0,lo=s[0],hi=-1e9,up=true;for(const x of s){if(up){if(x>hi)hi=x;else if(x<hi-3){if(hi>20*Math.log10(pk)-18)n++;up=false;lo=x}}else{if(x<lo)lo=x;else if(x>lo+3){up=true;hi=x}}}if(up&&hi>20*Math.log10(pk)-18)n++;
  return {dur:Math.round(z-a+12),peaks:Math.max(1,n),loud:pk,on:a,off:z}}
 return {frame,hear,sum}})();
if(typeof module!=='undefined')module.exports=EARLIB;
