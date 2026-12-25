// 手つきと進み方の確かめ(画面なし)。使い方: node test_globe.js  (map.png は python で生の点に直して渡す)
const fs=require('fs'),path=require('path'),{execFileSync}=require('child_process');const H=path.join(__dirname,'..'),Globe=require(path.join(H,'src/globe.js'));
const m=JSON.parse(fs.readFileSync(path.join(H,'data/map.json')));m.px=execFileSync('python3',['-I','-c','import sys;from PIL import Image;sys.stdout.buffer.write(Image.open(sys.argv[1]).convert("RGB").tobytes())',path.join(H,'data/map.png')],{maxBuffer:1e8});m.n=3;
let ng=0;const ok=(n,c,x)=>{if(!c)ng++;console.log((c?'OK ':'NG ')+n+(x!=null?'  '+x:''))};const D=180/Math.PI;
const mk=(w=390,h=844,s=5/3)=>{const g=new Globe(m),log=[];g.log=log;g.on((n,v)=>log.push(n+(n==='say'?':'+v:'')));g.size(w,h,s);g.go();for(let i=0;i<115;i++)g.step(1/60);for(let i=0;i<150&&!(g.state().piece&&g.state().piece.st==='idle');i++)g.step(1/60);return g};
const run=(g,s,hz=60)=>{for(let i=0;i<s*hz;i++)g.step(1/hz)};let t=1e4;
const swipe=(g,x0,y0,x1,y1,ms,n=Math.max(2,Math.round(ms/8)),hold=0)=>{g.down(1,x0,y0,t,true);for(let i=1;i<=n;i++){t+=ms/n;g.move(1,x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,t);g.step(ms/n/1000)}t+=hold+4;g.up(1,x1,y1,t)};
{ // 回す
  const g=mk(),c=g.state().globe;g.set(0,0);swipe(g,c.x-50,c.y,c.x+50,c.y,400,50,200);const a=-g.state().yaw*D;ok('指100pxで地面がついてくる(まん中で1対1)',Math.abs(a-100/c.r*D)<3,a.toFixed(1)+'度');ok('止めてから離すと回らない',g.state().w<.01);
  g.set(0,0);swipe(g,c.x+80,c.y,c.x-80,c.y,110);const w0=g.state().w;let tot=0,s=0,p=g.state().yaw;const half=[];while(g.state().w>0&&s<20){g.step(1/120);s+=1/120;let q=g.state().yaw,d=q-p;if(d<-3)d+=2*Math.PI;tot+=d;p=q;if(!half.length&&g.state().w<w0/2)half.push(s)}
  ok('弾くと回って、ゆっくり止まる',w0>5&&tot*D>180&&s>2.5&&s<7,'速さ '+(w0/6.283).toFixed(2)+'周/秒 → '+(tot*D/360).toFixed(2)+'周まわって '+s.toFixed(1)+'秒で止まる(半分の速さまで '+half[0].toFixed(2)+'秒)');
  const f=hz=>{const g=mk();g.set(0,0);swipe(g,c.x+80,c.y,c.x-80,c.y,110);let tot=0,p=g.state().yaw;for(let i=0;i<8*hz;i++){g.step(1/hz);let d=g.state().yaw-p;if(d<-3)d+=6.283185;tot+=d;p=g.state().yaw}return tot};const r=[30,60,120].map(f);ok('30・60・120コマのスマホで同じだけ回る',Math.max(...r)/Math.min(...r)<1.05,r.map(x=>(x*D).toFixed(0)+'度').join(' / '));
  g.set(0,0);swipe(g,c.x+80,c.y,c.x-80,c.y,110);run(g,.4);g.down(1,c.x,c.y,t+=400);g.up(1,c.x,c.y,t+=120);ok('回っているときに触ると止まる',g.state().w<.01);
  g.set(0,0);for(let i=0;i<9;i++)swipe(g,c.x,c.y-100,c.x,c.y+100,90);run(g,2);ok('上下は行きすぎず戻る',Math.abs(g.state().pit*D)<=73,(g.state().pit*D).toFixed(1)+'度');
}
{ // はめる・はめ違い・何もない所
  const g=mk(),names=[];for(let k=0;k<3;k++){for(let i=0;i<400&&!(g.state().piece&&g.state().piece.st==='idle');i++)g.step(1/60);const a=g.state().piece.a,P=m.pieces.find(p=>p.a===a);
    if(k<2){const o=m.pieces[2];g.set(o.lon,o.lat);const p=g.state().piece,q=g.where('ITA');g.down(2,p.x,p.y,t,true);for(let i=1;i<=20;i++){g.move(2,p.x+(q.x-p.x)*i/20,p.y+(q.y+58-p.y)*i/20,t+=16);g.step(1/60)}g.up(2,q.x,q.y+58,t+=16);run(g,.3);ok(a+' をイタリアの穴へ→はまらずに戻る',g.state().snaps===k&&g.log.includes('miss'));run(g,1.5);ok('  ピースが元の所に戻った',g.state().piece&&g.state().piece.st==='idle'&&Math.abs(g.state().piece.x-195)<6)}
    if(k===0){const p=g.state().piece;g.set(-30,0);g.down(2,p.x,p.y,t,true);g.move(2,195,300,t+=30);run(g,.2);g.up(2,195,300,t+=30);run(g,.8);ok('海の上で離す→何も起きず戻る',g.state().snaps===0&&g.state().piece.st==='idle')}
    g.set(P.lon+35,P.lat-15);const p=g.state().piece;g.down(2,p.x,p.y,t,true);for(let i=1;i<=24;i++){const q=g.where(a);g.move(2,p.x+(q.x-p.x)*i/24,p.y+(q.y+58-p.y)*i/24,t+=16);g.step(1/60)}
    if(k===1)for(let i=0;i<60&&g.state().snaps===k;i++){const q=g.where(a);g.move(2,q.x,q.y+58,t+=16);g.step(1/60)}else{const q=g.where(a);g.up(2,q.x+12,q.y+58+12,t+=16)}run(g,.6);ok(P.n+(k===1?' 指を離さなくても吸いつく':' 少しずれて離してもはまる'),g.state().snaps===k+1&&g.log.includes('say:'+a));run(g,.3);names.push(g.state().name)}
  ok('名前が出る',names.join()==='Australia,United States,Italy',names.join());run(g,7);ok('3つで終わり: 夜と「つぎ」が出る',g.state().night===1&&g.state().btn);g.again();run(g,3);ok('次の3つが始まる',g.state().piece&&g.state().piece.a==='KEN');
  const q=mk();const o=m.pieces[0];q.set(o.lon,o.lat);const h=q.where('AUS');q.down(1,h.x,h.y,t);q.up(1,h.x,h.y,t+=80);run(q,.6);ok('穴をたたくだけでもはまる',q.state().snaps===1);
}
{ // 2本指・小さい画面
  const g=mk();const p=g.state().piece,c=g.state().globe;g.set(0,0);g.down(5,p.x,p.y,t,true);g.move(5,p.x+4,p.y-60,t+=10);g.down(6,c.x,c.y,t+=10,true);g.move(6,c.x-60,c.y,t+=40);ok('持ったまま、もう1本の指で回せる',g.state().yaw>.2&&g.state().piece.st==='drag');
  for(const [w,h] of [[390,844],[360,640],[412,915],[390,600],[844,390],[1280,800]]){const g=mk(w,h),s=g.state(),c=s.globe;ok('画面 '+w+'x'+h+' に地球とピースが入る',c.x-c.r>=0&&c.y-c.r>0&&s.piece.y<h-20&&s.piece.y>c.y+c.r,'地球の直径 '+Math.round(c.r*2)+'px ピースの高さ '+Math.round(s.piece.y))}
}
{const g=mk();let a=process.hrtime.bigint();for(let i=0;i<300;i++){g.set(i*3,20);g.step(1/60);g.draw()}console.log('手元の計算 1コマ '+(Number(process.hrtime.bigint()-a)/3e8).toFixed(2)+'ミリ秒')}
console.log(ng?'失敗 '+ng:'全部OK');process.exit(ng?1:0);
