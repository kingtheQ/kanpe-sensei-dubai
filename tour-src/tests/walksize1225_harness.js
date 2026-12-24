/* test_walksize1225.py の道具: 生成ページを node で読み(stalk_harness.js と同じ作り物の画面)、歩いて入れる場面ごとに、キングの全身・頭と、歩く人の全身を出す。
   使い方: node walksize1225_harness.js <index.html> <都市コード> → 標準出力に JSON */
const fs=require('fs'),path=require('path');
let src=fs.readFileSync(path.join(__dirname,'stalk_harness.js'),'utf8');src=src.slice(0,src.indexOf('const file=process.argv[2]'));
const boot=new Function('require',src+';return boot')(require);
const r=boot(process.argv[2],'m'),C=process.argv[3];
if(!r.ctx.__T241){console.error(r.errs.join('\n'));process.exit(1)}
console.log(r.ctx.__T241.ev(`(function(){var o=[],seen={};
 function row(a,v,k){var c=ART[a],g=WK1222.geom(c),rm=(c.mode==='room'||c.cast==='room'||!!c.big2);
  /* キングの全身: 後ろ姿(tk-king-back)は 頭108px・全身229px。正面(king-idle)は、場面で決めた高さ kh か素材の高さ(room 248・wide 124) */
  var kh=g.back?g.head*229/108:(c.kh||(rm?248:124)),hd={};
  o.push({a:a,v:v,k:k,back:!!g.back,head:g.head,kh:kh,hd:hd,w:WK1222._D().w.map(function(q){hd[q.k]=q.hd;var p=WK1222.plan(c,{k:'walk',who:q.k});return [q.k,p.H,p.z]})})}
 function art(v){try{var a=artIdFor({vid:v,d:DLG[v],hub:null,ctx:null});return a&&ART[a]&&WK1222.ok(ART[a])?a:null}catch(e){return null}}
 ['chat2','rv_talk'].forEach(function(x){var v='${C}_'+x,a=DLG[v]&&art(v);if(a)row(a,v,'stalk')});
 Object.keys(PBY).forEach(function(p){var q=PBY[p];if(!q||!q.v||q.school)return;q.v.forEach(function(v){var a=DLG[v]&&!/^enc_/.test(v)&&art(v);if(a&&!seen[a]){seen[a]=1;row(a,v,'enc')}})});
 return JSON.stringify(o)})()`));
