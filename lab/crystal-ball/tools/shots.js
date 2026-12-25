/* 玉の絵を node で出す(ページと同じ orb.js)。使い方: node shots.js <出力先> [R]。写真(ppm)と、1コマの計算時間を出す */
const fs=require('fs'),path=require('path'),{ORB}=require('../orb.js');
const out=process.argv[2],R=+(process.argv[3]||118),W=Math.round(R*390/180)&~1,H=Math.round(R*2.9),cx=W>>1,cy=(H>>1);
fs.mkdirSync(out,{recursive:true});
const o=new ORB.Orb(R,W,H,cx,cy),buf=new Uint32Array(W*H);let T=[],f=0;
function run(sec,fn){for(let i=0;i<sec*60;i++){if(fn)fn(i/60);const a=process.hrtime.bigint();o.step(1/60);o.render(buf);T.push(Number(process.hrtime.bigint()-a)/1e6);lum();f++}}
let LU=[];function lum(){let s=0,n=0;for(let y=cy-R;y<cy+R;y+=2)for(let x=cx-R;x<cx+R;x+=2){const c=buf[y*W+x],l=v=>Math.pow(v/255,2.2);s+=.2126*l(c&255)+.7152*l(c>>8&255)+.0722*l(c>>16&255);n++}LU.push(s/n)}
function shot(name){const b=Buffer.alloc(W*H*3);for(let i=0;i<W*H;i++){const c=buf[i],a=(c>>>24)/255,bg=[27,25,66];b[i*3]=(c&255)*a+bg[0]*(1-a);b[i*3+1]=(c>>8&255)*a+bg[1]*(1-a);b[i*3+2]=(c>>16&255)*a+bg[2]*(1-a)}
 o.sparks((x,y,c)=>{if(x<0||y<0||x>=W||y>=H)return;const i=(y*W+x)*3;b[i]=c&255;b[i+1]=c>>8&255;b[i+2]=c>>16&255});
 fs.writeFileSync(path.join(out,name+'.ppm'),Buffer.concat([Buffer.from(`P6 ${W} ${H} 255\n`),b]))}
run(3);shot('01-idle');run(2);shot('02-idle2');
const circ=(t,r,w)=>o.touch(true,Math.cos(t*w)*r,Math.sin(t*w)*r);
run(.35,t=>o.touch(true,-.7+t*2,.2-t*.8));shot('03-swipe-start');run(.35,t=>o.touch(true,t*1.9,-.08+t*.9));shot('04-swipe-end');o.touch(false);run(.5);shot('05-let-go');run(1.2);shot('06-after');
run(1.6,t=>circ(t,.55,4.2));shot('07-circle');run(1.2,t=>circ(t+1.6,.55,9));shot('08-circle-fast');
o.burst(80,1);o.touch(false);o.suck=1.1;run(.6);shot('09-gather');run(.7);
o.charge=0;for(let k=0;k<5;k++){o.ring(1,[0,.33,.66][k%3]);run(.5,t=>{o.voice=.5+.5*Math.sin(t*9+k)})}shot('10-voice');o.voice=0;run(3);
o.gems=18.4;o.num=19;run(.5);shot('11-count');o.gems=-1;o.num=-1;
T.sort((a,b)=>a-b);console.log('frames',f,'px',o.n,'median ms',T[T.length>>1].toFixed(2),'p95',T[T.length*.95|0].toFixed(2));
/* 点滅: 玉ぜんたいの平均の明るさ(相対輝度)が 0.1 以上 上下する回数が、1秒に3回をこえないか */
let ext=LU[0],dir=0,ev=[];LU.forEach((v,i)=>{if(dir>=0&&v>ext)ext=v;else if(dir<=0&&v<ext)ext=v;else if(Math.abs(v-ext)>=.1){ev.push(i);dir=v>ext?1:-1;ext=v}});
let worst=0;LU.forEach((_,i)=>{worst=Math.max(worst,ev.filter(e=>e>=i&&e<i+60).length)});console.log('lum min',Math.min(...LU).toFixed(3),'max',Math.max(...LU).toFixed(3),'big changes/s worst',worst);
