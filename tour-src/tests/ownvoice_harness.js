/* 自分の声のお手本(試作・恒常テストの道具・ブラウザ不要): 生成ページから OWNV の部品を取り出し、node の vm で動かす。
   見るもの: 声パックの読みこみ(OWNV.parse)・形の違うファイルを断る・お手本(sayD)の差しかえ(自分の声/パックに無い文/再生の失敗/?ownv=off)。
   IndexedDB は使わない(O.get を差しかえる)。使い方: node ownvoice_harness.js <ページ> <声パック> → 最後の行に JSON */
const fs=require('fs'),vm=require('vm');
const html=fs.readFileSync(process.argv[2],'utf8');
const a=html.indexOf('var OWNV=(function(){'),b=html.indexOf('return O})();',a);
if(a<0||b<0){console.log(JSON.stringify({ok:false,why:'no OWNV'}));process.exit(0)}
const src=html.slice(a,b+'return O})();'.length);
const out={};
function ctx(search){
 const plays=[],c={location:{search:search||''},TextDecoder,Uint8Array,DataView,Set,Promise,JSON,Math,String,Array,Blob:function(p,o){this.p=p;this.o=o},
  URL:{createObjectURL:()=>'blob:x',revokeObjectURL:()=>{}},speechSynthesis:{cancel(){}},PREF:{rate:1},sayTok:0,
  AZV:{audio:{playbackRate:1},play(url,s,e,er,who){plays.push({url,who});c.__cb={s,e,er}}}};
 vm.createContext(c);vm.runInContext(src+';this.OWNV=OWNV;',c);c.plays=plays;return c}
(async()=>{
 const c=ctx('');const O=c.OWNV;
 await new Promise(r=>setImmediate(r));   // 起動時の O.load()(IndexedDB なし→空)が終わってから
 const buf=fs.readFileSync(process.argv[3]);
 const p=O.parse(buf.buffer.slice(buf.byteOffset,buf.byteOffset+buf.byteLength));
 out.n=p.items.length;out.first=p.items[0].t;out.name=p.head.name;out.bytes0=p.items[0].bytes.length;
 const bad=[];for(const x of [new Uint8Array([1,2,3]),new Uint8Array([75,86,80,49,255,255,255,255])]){try{O.parse(x.buffer);bad.push('accepted')}catch(e){bad.push(String(e))}}
 out.bad=bad;
 // パックが空 → false(今までどおり)
 out.emptyFalse=O.sayD('Can I pay by card?',.9,1,()=>{},()=>{})===false;
 // パックに入っている → 自分の声
 O.keys=new Set(p.items.map(x=>x.t));O.get=()=>Promise.resolve({});
 let done=0,fb=0;
 out.ownTrue=O.sayD('Can I  pay by card?',.8,1,()=>done++,()=>fb++)===true;
 await new Promise(r=>setImmediate(r));
 out.who=c.plays[0]&&c.plays[0].who;c.__cb.s();out.rate=+c.AZV.audio.playbackRate.toFixed(3);c.__cb.e();out.done=done;out.fb=fb;
 out.notInPack=O.sayD('Hello there.',.9,1,()=>{},()=>{})===false;
 // 再生の失敗 → 今までどおりの読み上げへ
 let fb2=0;O.sayD('Carrot cake, please.',.9,1,()=>{},()=>fb2++);await new Promise(r=>setImmediate(r));c.__cb.er('x');out.fallbackOnErr=fb2;
 // 取り出し失敗 → 今までどおり
 let fb3=0;O.get=()=>Promise.reject('missing');O.sayD('Carrot cake, please.',.9,1,()=>{},()=>fb3++);await new Promise(r=>setImmediate(r));await new Promise(r=>setImmediate(r));out.fallbackOnMissing=fb3;
 // 別の読み上げが始まったら(sayTok が進んだら)何もしない
 let d4=0,f4=0;O.get=()=>Promise.resolve({});const before=c.plays.length;O.sayD('Carrot cake, please.',.9,1,()=>d4++,()=>f4++);c.sayTok++;await new Promise(r=>setImmediate(r));out.staleIgnored=(c.plays.length===before&&d4===0&&f4===0);
 // ?ownv=off
 const c2=ctx('?ownv=off');await new Promise(r=>setImmediate(r));c2.OWNV.keys=new Set(['Carrot cake, please.']);out.offFalse=c2.OWNV.sayD('Carrot cake, please.',.9,1,()=>{},()=>{})===false;
 out.ok=true;console.log(JSON.stringify(out));
})().catch(e=>{console.log(JSON.stringify({ok:false,why:String(e&&e.stack||e)}))});
