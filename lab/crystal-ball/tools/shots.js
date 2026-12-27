/* 玉の絵を node で出す(ページと同じ orb.js)。使い方: node shots.js <出力先> <背景の生データ rgb 234×506>。390px のスマホと同じ大きさ。写真(ppm)と、1コマの計算時間・点滅の点検 */
const fs=require('fs'),path=require('path'),{ORB}=require('../orb.js');
const out=process.argv[2],R=109,W=234,FH=506,H=Math.ceil(R*2.86),cx=W>>1,cy=Math.round(R*1.42),raw=process.argv[3]?fs.readFileSync(process.argv[3]):Buffer.alloc(W*FH*3,60);
const top=Math.round(202-R*1.42);
fs.mkdirSync(out,{recursive:true});
const dk=(v,o,a)=>v*(1-a)+o*a,bgat=(x,y,a)=>{const i=((Math.min(FH-1,Math.max(0,y)))*W+x)*3;return [dk(raw[i],13,a),dk(raw[i+1],10,a),dk(raw[i+2],38,a)]};
const o=new ORB.Orb(R,W,H,cx,cy),buf=new Uint32Array(W*H);const bk=new Uint32Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++)bk[y*W+x]=ORB.abgr(bgat(x,y+top,.52));o.back(bk);let T=[],f=0;
function run(sec,fn){for(let i=0;i<sec*60;i++){if(fn)fn(i/60);const a=process.hrtime.bigint();o.step(1/60);o.render(buf);T.push(Number(process.hrtime.bigint()-a)/1e6);lum();f++}}
let LU=[];function lum(){let s=0,n=0;for(let y=cy-R;y<cy+R;y+=2)for(let x=cx-R;x<cx+R;x+=2){const c=buf[y*W+x],l=v=>Math.pow(v/255,2.2);s+=.2126*l(c&255)+.7152*l(c>>8&255)+.0722*l(c>>16&255);n++}LU.push(s/n)}
function shot(name){const b=Buffer.alloc(W*FH*3);for(let y=0;y<FH;y++)for(let x=0;x<W;x++){const g=bgat(x,y,.52),i=(y*W+x)*3;b[i]=g[0];b[i+1]=g[1];b[i+2]=g[2]}
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const Y=y+top;if(Y<0||Y>=FH)continue;const c=buf[y*W+x],a=(c>>>24)/255,i=(Y*W+x)*3;b[i]=(c&255)*a+b[i]*(1-a);b[i+1]=(c>>8&255)*a+b[i+1]*(1-a);b[i+2]=(c>>16&255)*a+b[i+2]*(1-a)}
 o.sparks((x,y,c)=>{y+=top;if(x<0||y<0||x>=W||y>=FH)return;const i=(y*W+x)*3;b[i]=c&255;b[i+1]=c>>8&255;b[i+2]=c>>16&255});
 fs.writeFileSync(path.join(out,name+'.ppm'),Buffer.concat([Buffer.from(`P6 ${W} ${FH} 255\n`),b]))}
const circ=(t,r,w)=>o.touch(true,Math.cos(t*w)*r,Math.sin(t*w)*r);
run(4);shot('01-idle');run(1.2,t=>circ(t,.55,5));shot('02-stroke');o.touch(false);run(1.5);
o.dimT=.7;o.toneT=.66;o.num=8;for(let k=0;k<8;k++)run(.2,t=>{o.voice=.3+.5*Math.abs(Math.sin(t*9+k))});shot('03-rec');o.voice=0;o.num=-1;o.dimT=1;o.toneT=.24;
o.gathT=1;const D=24;let sh=[[.03,'05-g03'],[.2,'06-g20'],[.45,'07-g45'],[.62,'08-g62'],[.8,'09-g80'],[.97,'10-g97']];let n=0;run(D,t=>{o.grow=Math.min(1,t/D);if(o.grow>.3&&o.grow<.7)circ(t,.6,5);else o.touch(false);if(sh.length&&o.grow>=sh[0][0])shot(sh.shift()[1])});
o.finish&&o.finish();for(let k=0;k<6;k++){run(.12);shot('11-fin'+k)}run(.6);o.sing=1;for(let k=0;k<4;k++)run(.6,t=>{o.voice=.5+.5*Math.sin(t*9+k)});shot('12-voice');o.voice=.9;run(.25);shot('13-voice2');o.voice=0;o.sing=0;o.gathT=0;o.grow=0;run(2);shot('14-after');
T.sort((a,b)=>a-b);console.log('frames',f,'px',o.n,'median ms',T[T.length>>1].toFixed(2),'p95',T[T.length*.95|0].toFixed(2));
/* 点滅: 玉ぜんたいの平均の明るさ(相対輝度)が 0.1 以上 上下する回数が、1秒に3回をこえないか */
let ext=LU[0],dir=0,ev=[];LU.forEach((v,i)=>{if(dir>=0&&v>ext)ext=v;else if(dir<=0&&v<ext)ext=v;else if(Math.abs(v-ext)>=.1){ev.push(i);dir=v>ext?1:-1;ext=v}});
let worst=0;LU.forEach((_,i)=>{worst=Math.max(worst,ev.filter(e=>e>=i&&e<i+60).length)});console.log('lum min',Math.min(...LU).toFixed(3),'max',Math.max(...LU).toFixed(3),'big changes/s worst',worst);
