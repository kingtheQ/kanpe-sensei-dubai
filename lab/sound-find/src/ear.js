/* ===== 耳: 声の「母音の色」を、スマホの中だけで見る。声は送らない・録音しない =====
   1こま(30ミリ秒)の声 → 24本の帯の強さ → cap 側(0) / cup 側(1) / どちらでもない(2) の見込み。
   言葉そのものは聞き取っていない。見ているのは、声の出ている所の母音だけ。 */
const EARLIB=(()=>{
 const NB=24,LO=150,HI=5200,mel=f=>2595*Math.log10(1+f/700),hz=m=>700*(10**(m/2595)-1);
 const C={};
 function plan(fs){if(C[fs])return C[fs];const N=Math.round(fs*.03);let n=1;while(n<N*2)n*=2;
  const win=new Float32Array(N);for(let i=0;i<N;i++)win[i]=.54-.46*Math.cos(2*Math.PI*i/(N-1));
  const p=[];for(let k=0;k<NB+2;k++)p.push(hz(mel(LO)+(mel(HI)-mel(LO))*k/(NB+1)));
  const B=[];for(let k=0;k<NB;k++){const a=Math.ceil(p[k]*n/fs),b=Math.floor(p[k+2]*n/fs),w=[];let s=0;for(let i=a;i<=b;i++){const f=i*fs/n,v=Math.max(0,Math.min((f-p[k])/(p[k+1]-p[k]),(p[k+2]-f)/(p[k+2]-p[k+1])));s+=v;w.push(v)}
   B.push([a,w.map((v,i)=>v/s*(1.9409-1.94*Math.cos(2*Math.PI*(a+i)*fs/n/16000)))])}
  const co=new Float32Array(n/2),si=new Float32Array(n/2);for(let i=0;i<n/2;i++){co[i]=Math.cos(2*Math.PI*i/n);si[i]=Math.sin(2*Math.PI*i/n)}
  return C[fs]={fs,N,n,win,B,co,si,re:new Float32Array(n),im:new Float32Array(n)}}
 function fft(P){const {n,re,im,co,si}=P;for(let i=1,j=0;i<n;i++){let b=n>>1;for(;j&b;b>>=1)j^=b;j^=b;if(i<j){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}
  for(let l=2;l<=n;l<<=1){const h=l>>1,s=n/l;for(let i=0;i<n;i+=l)for(let k=0;k<h;k++){const c=co[k*s],d=-si[k*s],a=i+k,b=a+h,x=re[b]*c-im[b]*d,y=re[b]*d+im[b]*c;re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y}}}
 /* x の o から 30ミリ秒。返す物: rms=大きさ v=声らしさ(周期の強さ 0〜1) m=帯の強さ(平均0) */
 function frame(x,o,fs){const P=plan(fs),{N,n,win,re,im}=P;let mu=0,e=0;for(let i=0;i<N;i++)mu+=x[o+i];mu/=N;for(let i=0;i<N;i++){const s=x[o+i]-mu;e+=s*s}
  const rms=Math.sqrt(e/N);re.fill(0);im.fill(0);for(let i=0;i<N;i++)re[i]=(x[o+i]-mu)*win[i];fft(P);
  const m=new Float32Array(NB);let q=0;for(let k=0;k<NB;k++){const [a,w]=P.B[k];let s=0;for(let i=0;i<w.length;i++){const b=a+i;s+=w[i]*(re[b]*re[b]+im[b]*im[b])}m[k]=Math.log(s/N+1e-10);q+=m[k]}for(let k=0;k<NB;k++)m[k]-=q/NB;
  /* 周期: 約5.3kHzに間引いて、自己相関の山 */
  const D=Math.max(1,Math.round(fs/5333)),L=Math.floor(N/D),y=new Float32Array(L);for(let i=0;i<L;i++){let s=0;for(let k=0;k<D;k++)s+=x[o+i*D+k];y[i]=s/D-mu}
  const r=fs/D;let v=0;for(let g=Math.floor(r/400);g<=Math.min(L-20,Math.ceil(r/75));g++){let a=0,b=0,c=0;for(let i=0;i+g<L;i++){a+=y[i]*y[i+g];b+=y[i]*y[i];c+=y[i+g]*y[i+g]}const z=a/Math.sqrt(b*c+1e-12);if(z>v)v=z}
  return {rms,v,m}}
 function net(W,m){const {a,b,c,d}=W,H=b.length,h=new Float32Array(H);for(let j=0;j<H;j++){let s=b[j];for(let i=0;i<NB;i++)s+=a[j][i]*m[i];h[j]=Math.tanh(s)}const o=d.map((t,k)=>{let s=t;for(let j=0;j<H;j++)s+=c[k][j]*h[j];return s}),mx=Math.max(...o),e=o.map(t=>Math.exp(t-mx)),z=e.reduce((p,q)=>p+q);return e.map(t=>t/z)}
 /* 1回の声をまとめて決める。push(こま, 時刻ms) を続けて呼ぶ。返す物: 言い終わったら {k:0=cap側 1=cup側 2=まんなか 3=ほかの母音, s, dur} 、途中は null。
    live = いまの声がどちら寄りか(-1=cap側 〜 +1=cup側)。声が無い時と、出はじめ(まだ分からない)は null */
 function judge(W,o){o=Object.assign({mid:.5,oth:.93,sh:.4,end:150,gap:45},o||{});let nf=.002,B=[],cur=null,last=-1e9,q=0,nq=0,pk=0,self={live:null,loud:0,talk:false};
  const lg=p=>Math.log(p+1e-5);
  self.reset=()=>{B=[];cur=null;last=-1e9;q=0;nq=0;pk=0;self.live=null;self.talk=false};
  self.push=(f,t)=>{const vo=f.v>.5&&f.rms>Math.max(.003,nf*3);nf=f.rms<nf?nf*.8+f.rms*.2:Math.min(.05,nf*(vo?1.0005:1.01)+1e-6);self.loud=f.rms;
   if(vo){const p=net(W,f.m);if(!cur||t-last>o.gap){cur=[];B.push(cur)}cur.push([t,f.rms,lg(p[0]),lg(p[1]),lg(p[2])]);last=t;self.talk=true;pk=Math.max(pk,f.rms);if(f.rms>pk*.35){nq++;const d=lg(p[1])-lg(p[0]),w=Math.exp(lg(p[2]));q+=(Math.max(-4,Math.min(4,d))/4*(1-w*.8)-q)*.3}self.live=nq>5?q:null;if(t-B[0][0][0]<4000)return null}
   else if(!B.length||t-last<o.end)return null;
   const r=self.sum(B);self.reset();return r};
  self.sum=B=>{let b=null,m=0;for(const c of B){const s=c.reduce((p,x)=>p+x[1],0);if(s>m){m=s;b=c}}if(!b)return null;const pk=Math.max(...b.map(x=>x[1])),c=b.filter(x=>x[1]>pk*.35),n=c.length;if(n<4||c[n-1][0]-c[0][0]<38)return null;
   const a=Math.floor(n*.2),z=Math.max(a+2,Math.ceil(n*.75)),u=c.slice(a,z),av=i=>u.reduce((p,x)=>p+x[i],0)/u.length,A=av(2),U=av(3),O=av(4),s=U-A-o.sh,mx=Math.max(A,U,O),E=[A,U,O].map(x=>Math.exp(x-mx)),po=E[2]/(E[0]+E[1]+E[2]);
   return {k:po>o.oth?3:Math.abs(s)<o.mid?2:s<0?0:1,s,po,dur:b[b.length-1][0]-b[0][0]+10}};
  return self}
 return {plan,frame,net,judge,NB}})();
if(typeof module!=='undefined')module.exports=EARLIB;
