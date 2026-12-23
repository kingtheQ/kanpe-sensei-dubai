/* 2026-12-23(恒常テストの道具・ブラウザ不要): キング「おすすめどおり」の決めごとのうち、豆知識の出し方と水晶の日本語の文。
   boot(ページを node で動かす作り物)は crystal1221_harness.js と同じものを、そのファイルから読んで使う(二重に持たない)。
   使い方: node decide1223_harness.js <リポジトリの根> → 最後の行に JSON */
const fs=require('fs'),path=require('path'),vm=require('vm');
const H=fs.readFileSync(path.join(__dirname,'crystal1221_harness.js'),'utf8');
const a=H.indexOf('function stub('),b=H.indexOf('const ROOT=');
if(a<0||b<0){console.log(JSON.stringify({fatal:'crystal1221_harness.js の boot が見つからない'}));process.exit(0)}
eval(H.slice(a,b));   /* stub・flush・boot が使えるようになる */
const ROOT=process.argv[2];
function legs(n){const L=[['HND','NBO'],['NBO','DOH'],['DOH','RVN'],['RVN','ATH'],['ATH','FCO'],['FCO','ZRH'],['ZRH','FRA'],['FRA','LON'],['LON','LIS'],['LIS','JFK'],['JFK','HNL'],['HNL','AKL'],['AKL','SYD'],['SYD','SIN'],['SIN','BKK'],['BKK','HND']];return L.map((x,i)=>({i,fr:x[0],to:x[1],d:null,f:i<n?1:0,l:i<n?1:0}))}
const PAGES=[['NBO','tour/index.html',1],['DOH','tour/doha/index.html',2],['SIN','tour/singapore/index.html',14]];
function seed(code,n,first){
 const t0=Date.parse('2026-12-24T09:00:00Z');
 const trip={v:1,trip:1,rev:187,tk:'star',day:4,td:6,ph:'day',bun:1,r210:1,legs:legs(n),days:[],cur:{led:[],pick:[]},dd:'2026-12-24',c:{code,t0:t0-2*36e5,n:0,ld:'2026-12-24',lp:t0}};
 const sv={seen:{ticket_star:1},ticket:'star'};if(!first)sv.dr229=1;
 return {'kd_prefs_v1':'{"silent":1}','kanpe-tour-save-v1':JSON.stringify(sv),'kanpe-trip-v1':JSON.stringify(trip)}}
const out={pages:{}};
(async()=>{
 for(const [code,file,n] of PAGES){
  const o=out.pages[code]={};
  /* 1) ふつうの夢の夜: 最初に豆知識(賢者の英語・日本語の字幕)→ 2回目は出ない */
  let B=boot(path.join(ROOT,file),{ls:seed(code,n,false),search:'?pho=1'});
  o.errs=B.errs.slice(0,3);o.here=B.ev('TRIP.here()');o.keys=B.ev('Object.keys(TIP1221).sort().join(",")');
  o.crysTake=B.ev('typeof CRYS!=="undefined"');
  if(o.crysTake)B.ev('CRYS.take=function(){return false}');   /* 水晶の夜ではない晩 */
  B.ev('save.dr229=1;delete save.tip1221');   /* 最初の夢(229)は済んだ晩 */
  let d=0;B.ev('dreamStart')(function(){d++});await B.run(3300);
  const L=B.ev('DLG.dream_1&&DLG.dream_1.lines')||[];
  o.tip={l0:L[0]||null,l1:L[1]||null,n:L.length,mark:B.ev('save.tip1221&&save.tip1221['+JSON.stringify(code)+']')||0,vid:B.ev('G.scene&&G.scene.vid')};
  B.ev('delete DLG.dream_1');let d2=0;B.ev('dreamStart')(function(){d2++});await B.run(50);
  o.again={done:d2,dlg:!!B.ev('DLG.dream_1')};
  /* 2) 最初の夢(229)の夜: 豆知識は出さない・聞いた記録もつけない */
  B=boot(path.join(ROOT,file),{ls:seed(code,n,true),search:'?pho=1'});
  if(B.ev('typeof CRYS!=="undefined"'))B.ev('CRYS.take=function(){return false}');
  B.ev('delete save.dr229;delete save.tip1221');   /* まだ最初の夢(229)を見ていない晩 */
  B.ev('dreamStart')(function(){});await B.run(50);
  const F=B.ev('DLG.dream_1&&JSON.stringify(DLG.dream_1.lines)')||'';
  const tn=B.ev('TIP1221['+JSON.stringify(code)+']&&TIP1221['+JSON.stringify(code)+'][0].n')||'@@none@@';
  o.first={has229:F.indexOf('three thousand')>=0,tipIn:F.indexOf(JSON.stringify(tn).slice(1,-1))>=0,mark:B.ev('save.tip1221&&save.tip1221['+JSON.stringify(code)+']')||0,first229:B.ev('DLG.dream_1&&DLG.dream_1.first229')};
  /* 3) 水晶の夢の夜(CRYS.take が夜をもらう): 豆知識は出さない・聞いた記録もつけない(次の夢へ残る) */
  B=boot(path.join(ROOT,file),{ls:seed(code,n,false),search:'?pho=1'});
  B.ev('window.CRYS=window.CRYS||{};CRYS.take=function(done){window.__took=1;return true};save.dr229=1;delete save.tip1221');
  B.ev('dreamStart')(function(){});await B.run(50);
  o.crys={took:B.ev('window.__took')||0,dlg:!!B.ev('DLG.dream_1'),mark:B.ev('save.tip1221&&save.tip1221['+JSON.stringify(code)+']')||0};
 }
 /* 水晶の日本語の文: 生成ページ(ナイロビ)の差しかえ口と、CRYS.JP */
 const B=boot(path.join(ROOT,'tour/index.html'),{ls:seed('NBO',1,false),search:'?pho=1'});
 out.crysJP=B.ev('CRYS.JP');out.crysJPlen=B.ev('CRYS.JP.length');
 console.log(JSON.stringify(out))})().catch(e=>{console.log(JSON.stringify({fatal:String(e&&e.stack||e)}))});
