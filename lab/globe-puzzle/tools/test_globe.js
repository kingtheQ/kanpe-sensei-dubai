// 手つきと進み方の確かめ(画面なし)。使い方: node test_globe.js   (python3 と Pillow が要る。地図の絵を点に直すため)
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');const H=path.join(__dirname,'..'),Globe=require(path.join(H,'src/globe.js'));
const m=JSON.parse(fs.readFileSync(path.join(H,'data/map.json')));m.px=execFileSync('python3',['-c','import sys;from PIL import Image;sys.stdout.buffer.write(Image.open(sys.argv[1]).convert("RGB").tobytes())',path.join(H,'data/map.png')],{maxBuffer:1e8});m.n=3;
let ng=0;const ok=(n,c,x)=>{if(!c)ng++;console.log((c?'OK ':'NG ')+n+(x!=null?'  '+x:''))};const D=180/Math.PI,by=a=>m.pieces.find(p=>p.a===a);
const run=(g,s,hz=60)=>{for(let i=0;i<s*hz;i++)g.step(1/hz)},idle=g=>{for(let i=0;i<500&&!(g.state().piece&&g.state().piece.st==='idle');i++)g.step(1/60)};let t=1e4;
const mk=(route=0,w=390,h=844,s=5/3)=>{const g=new Globe(m),log=[];g.log=log;g.on((n,v)=>log.push(n+(n==='say'?':'+v:'')));g.size(w,h,s);g.go();run(g,2.2);if(route!=null){g.pick(route);run(g,.5);idle(g)}return g};
const swipe=(g,x0,y0,x1,y1,ms,n=Math.max(2,Math.round(ms/8)),hold=0)=>{g.down(1,x0,y0,t,true);for(let i=1;i<=n;i++){t+=ms/n;g.move(1,x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,t);g.step(ms/n/1000)}t+=hold+4;g.up(1,x1,y1,t)};
const pinch=(g,k,x=195,y=316)=>{const a=k>1?28:28*Math.min(5,1/k);g.down(1,x-a,y,t+=16,true);g.down(2,x+a,y,t+=16,true);for(let i=1;i<=20;i++){const d=a*Math.pow(k,i/20);g.move(1,x-d,y,t+=16);g.move(2,x+d,y,t);g.step(1/60)}g.up(2,0,0,t+=16);g.up(1,0,0,t+=16);run(g,.4)};
const carry=(g,a,dx=0,dy=0,to=a)=>{const p=g.state().piece;let q;g.down(2,p.x,p.y,t,true);for(let i=1;i<=30;i++){q=g.where(to);g.move(2,p.x+(q.x+dx-p.x)*i/30,p.y+(q.y+58+dy-p.y)*i/30,t+=16);g.step(1/60)}for(let i=0;i<8&&g.state().piece&&g.state().piece.st==='drag';i++){q=g.where(to);g.move(2,q.x+dx,q.y+58+dy,t+=16);g.step(1/60)}g.up(2,q.x+dx,q.y+58+dy,t+=16)};
{ // 回す
  const g=mk(),c=g.state().globe;g.set(0,0);swipe(g,c.x-50,c.y,c.x+50,c.y,400,50,200);const a=-g.state().yaw*D;ok('指100pxで地面がついてくる(まん中で1対1)',Math.abs(a-100/c.r*D)<3,a.toFixed(1)+'度');ok('止めてから離すと回らない',g.state().w<.01);
  g.set(0,0);swipe(g,c.x+80,c.y,c.x-80,c.y,110);let tot=0,s=0,p=g.state().yaw;const w0=g.state().w;while(g.state().w>0&&s<20){g.step(1/120);s+=1/120;let q=g.state().yaw,d=q-p;if(d<-3)d+=2*Math.PI;tot+=d;p=q}ok('弾くと回って、ゆっくり止まる',w0>5&&tot*D>180&&s>2.5&&s<7,(tot*D/360).toFixed(2)+'周まわって '+s.toFixed(1)+'秒で止まる');
  g.set(0,0);swipe(g,c.x+80,c.y,c.x-80,c.y,110);run(g,.4);g.down(1,c.x,c.y,t+=400);g.up(1,c.x,c.y,t+=120);ok('回っているときに触ると止まる',g.state().w<.01);
  g.set(0,0);for(let i=0;i<9;i++)swipe(g,c.x,c.y-100,c.x,c.y+100,90);run(g,2);ok('上下は行きすぎず戻る',Math.abs(g.state().pit*D)<=73);
}
{ // 拡大
  const g=mk();g.set(10,45);const b=g.where('FRA');pinch(g,3,b.x,b.y);const s=g.state(),a=g.where('FRA');ok('指2本で3倍に拡大',Math.abs(s.Z-3)<.1,s.Z.toFixed(2)+'倍');ok('指の下の国が、拡大しても指の下に残る',Math.hypot(a.x-b.x,a.y-b.y)<30,Math.hypot(a.x-b.x,a.y-b.y).toFixed(0)+'pxずれ');
  const y0=g.state().yaw;swipe(g,195,300,295,300,400,50,200);ok('拡大したまま回せる(まん中で1対1)',Math.abs((y0-g.state().yaw)*g.state().globe.r*Math.cos(g.state().pit)-100)<12);pinch(g,8);ok('拡大は4.2倍まで',g.state().Z<=4.2&&g.state().r<4.3);pinch(g,.1);run(g,1);ok('縮めると元の大きさに戻る',g.state().Z===1&&Math.abs(g.state().r-1)<.02);
  g.set(-40,0);for(let i=0;i<2;i++){g.down(1,150,300,t+=60,true);g.up(1,150,300,t+=60)}run(g,1);ok('2回たたいても拡大',g.state().Z>2);
}
{ // はめ違い・何もない所・ずれ
  const g=mk();const p=g.state().piece;g.set(-30,0);g.down(2,p.x,p.y,t,true);g.move(2,195,300,t+=30);run(g,.2);g.up(2,195,300,t+=30);run(g,.8);ok('海の上で離す→元へ戻る',g.state().snaps===0&&g.state().piece.st==='idle');
  g.set(35,28);carry(g,'THA',0,0,'EGY');run(g,.4);ok('タイをエジプトの穴へ→はまらない',g.state().snaps===0&&g.log.includes('miss'));run(g,1.6);ok('ピースが元の所に戻った',g.state().piece&&g.state().piece.st==='idle');
  g.set(110,5);carry(g,'THA',12,12);run(g,.6);ok('少しずれてもはまる・名前を言う',g.state().snaps===1&&g.log.includes('say:THA'));run(g,.2);ok('名前が大きく出る',g.state().name==='Thailand');
}
m.routes.forEach((r,ri)=>{ // 全部の旅を最後まで。ピースを運んで
  const g=mk(ri),got=[];let fail='';for(let k=0;k<r.o.length;k++){idle(g);const a=g.state().piece&&g.state().piece.a;if(!a){fail+=' ピースなし'+k;break}const P=by(a);g.set(P.lon+22,Math.max(-50,Math.min(55,P.lat-12)));g.step(1/60);carry(g,a,5,5);run(g,.8);if(g.state().snaps!==k+1){fail+=' '+a;break}got.push(P.i)}
  ok(r.n+' '+r.o.length+'か国を日本から順番に最後まで',!fail&&got.join()===r.o.join(),fail);run(g,7);const s=g.state();ok('  夜・「Next trip」が出る',s.night===1&&s.btn);
  g.set(12,48);pinch(g,3);const seen=[...new Set(r.o.concat(1))].filter(k=>{const p=m.pieces[k-1];g.set(p.lon,p.lat);g.step(1/60);g.draw();return g.names&&g.names.includes(p.n)});ok('  拡大すると、はめた国の名前が全部出る',seen.length===r.o.length+1,seen.length+'/'+(r.o.length+1)+' '+r.o.filter(k=>!seen.includes(k)).map(k=>m.pieces[k-1].n));
  // となり合う国の色
  const near=[];for(const x of r.o)for(const y of r.o)if(x<y){const a=m.pieces[x-1],b=m.pieces[y-1],d=Math.acos(Math.min(1,Math.sin(a.lat/D)*Math.sin(b.lat/D)+Math.cos(a.lat/D)*Math.cos(b.lat/D)*Math.cos((a.lon-b.lon)/D)))*D;if(d<(a.r+b.r)*.75&&a.col===b.col)near.push(a.n+'='+b.n)}ok('  となりの国と色がちがう',!near.length,near.join());
  g.again();run(g,.5);ok('  旅を選ぶ所へ戻る',g.state().mode==='menu')});
{const g=mk(null);ok('はじめに旅を選ぶ',g.state().mode==='menu'&&g.state().done.length===0);const q=mk(1);q.draw();ok('はじめは国の名前が日本だけ',q.names.every(n=>n==='Japan'),q.names.join());
 const p=q.state().piece,c=q.state().globe;q.set(0,0);q.down(5,p.x,p.y,t,true);q.move(5,p.x+4,p.y-60,t+=10);q.down(6,c.x,c.y,t+=10,true);q.move(6,c.x-60,c.y,t+=40);ok('ピースを持ったまま、もう1本の指で回せる',q.state().yaw>.2&&q.state().piece.st==='drag');
 for(const [w,h] of [[390,844],[360,640],[412,915],[390,600],[1280,800]]){const g=mk(null,w,h),u=g.state();g.draw();const e=g.state().menu;const g2=mk(0,w,h).state();ok('画面 '+w+'x'+h+' に、旅の一覧・地球・ピースが入る',e.x>0&&e.x+e.w<w&&e.y+e.h*4<h&&e.h>=30&&g2.globe.x-g2.globe.r>=0&&g2.piece.y<h-20,'1行の高さ '+Math.round(e.h)+'px')}}
const miss=[];for(const p of m.pieces)for(const c of p.n)if(!Globe.FONT[c])miss.push(c);ok('字の絵が全部ある',!miss.length,miss.join());
for(const z of [1,4]){const g=mk();if(z>1)pinch(g,z);const a=process.hrtime.bigint();for(let i=0;i<200;i++){g.set(i*3,20);g.step(1/60);g.draw()}console.log('手元の計算 1コマ('+z+'倍) '+(Number(process.hrtime.bigint()-a)/2e8).toFixed(2)+'ミリ秒')}
// 飛行機・航路・都市の光・いつもの昼夜(2026-12-27)
{let n2=0;const chk=(n,c,x)=>{if(!c){n2++;process.exitCode=1}console.log((c?'OK ':'NG ')+n+(x!=null?'  '+x:''))};
 const g=mk(0);chk('はじめは飛んでいない',!g.state().flying&&g.state().arrived===0);g.set(110,5);carry(g,'THA',5,5);
 let sec=0,flew=false;while(sec<6&&g.state().arrived<1){g.step(1/60);g.draw();sec+=1/60;flew=flew||g.state().flying}
 chk('はめると飛行機が飛んで着く',flew&&g.state().arrived===1,sec.toFixed(1)+'秒');run(g,.6);chk('着いたあと次のピースが出る',!!g.state().piece);
 const h=mk(null);h.date=()=>new Date(Date.UTC(2026,11,27,3));run(h,1.2);const a=h.state().sun.lon;h.date=()=>new Date(Date.UTC(2026,11,27,15));run(h,1.2);chk('昼と夜は時刻で動く',Math.abs(Math.abs(a-h.state().sun.lon)-180)<2);
 console.log(n2?'追加の確かめ NGあり':'追加の確かめ 全部OK');}
console.log(ng?'失敗 '+ng:'全部OK');process.exit(ng?1:0);
