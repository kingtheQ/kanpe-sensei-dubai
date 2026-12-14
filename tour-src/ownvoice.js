/* ===== 自分の声のお手本(試作): 端末に取り込んだ「声パック」で、お手本(sayD)を自分の声で鳴らす =====
   ・声パック(.kvp)は ownvoice_pack.py が作る。取り込みは ownvoice/ のページ(ファイルを選ぶだけ)。保存は端末の IndexedDB(kanpe-ownvoice-v1)だけ。
   ・この部品は通信しない(fetch・送信のコードなし)。声のファイルは公開リポジトリ・GitHub Pages に置かない。
   ・パックに無い文・パックが無い端末・再生の失敗は、今までどおりのお手本(端末の読み上げ。タスク114)。URL に ?ownv=off を付けると使わない(聞き比べ用)。
   ・速さ: お手本は .9(カードの見本)/.8(言い直し前)で呼ばれる。自分の声は人の速さで録れているので、.9 を「そのまま」とし、rate/.9 倍で鳴らす(.8 → 約0.89倍)。設定の話す速さ(PREF.rate)も掛ける。
   ・音量はお手本と同じ(volMul('demo'))。鳴らすのは azvoice.js の AZV.play(同じ <audio>。stopSay で止まる・iOS の再生許可も共通)。 */
var OWNV=(function(){
 var O={DB:'kanpe-ownvoice-v1',keys:null,meta:null,trace:[],
  off:(function(){try{return /[?&]ownv=off\b/.test(location.search)}catch(e){return false}})(),
  LIM:{head:4194304,items:5000,text:300,total:209715200}};
 O.norm=function(s){return String(s==null?'':s).replace(/\*/g,'').replace(/\s+/g,' ').trim()};
 /* 声パックを読む(ArrayBuffer → {head, items:[{t, bytes}]})。形が違えば例外 */
 O.parse=function(buf){
  var u=new Uint8Array(buf);
  if(u.length>O.LIM.total)throw 'too_big';
  if(u.length<8||u[0]!==75||u[1]!==86||u[2]!==80||u[3]!==49)throw 'not_pack';   /* 'KVP1' */
  var hl=new DataView(u.buffer,u.byteOffset,u.byteLength).getUint32(4,true);
  if(hl>O.LIM.head||8+hl>u.length)throw 'bad_head';
  var h=JSON.parse(new TextDecoder('utf-8').decode(u.subarray(8,8+hl)));
  if(!h||h.v!==1||!Array.isArray(h.items))throw 'bad_head';
  if(h.items.length>O.LIM.items)throw 'too_many';
  var base=8+hl,out=[];
  h.items.forEach(function(it){
   var t=O.norm(it&&it.t),o=+(it&&it.o),l=+(it&&it.l);
   if(!t||t.length>O.LIM.text||!(o>=0)||!(l>0)||base+o+l>u.length||Math.floor(o)!==o||Math.floor(l)!==l)throw 'bad_item';
   out.push({t:t,bytes:u.subarray(base+o,base+o+l)})});
  return {head:{name:String(h.name||'').slice(0,80),made:String(h.made||'').slice(0,20),n:out.length},items:out}};
 /* ---- 端末の中の保存(IndexedDB) ---- */
 function db(){return new Promise(function(res,rej){
  try{if(typeof indexedDB==='undefined'){rej('no_idb');return}
   var r=indexedDB.open(O.DB,1);
   r.onupgradeneeded=function(){var d=r.result;if(!d.objectStoreNames.contains('clips'))d.createObjectStore('clips');if(!d.objectStoreNames.contains('meta'))d.createObjectStore('meta')};
   r.onsuccess=function(){res(r.result)};r.onerror=function(){rej(r.error||'idb')}}catch(e){rej(e)}})}
 function tx(d,stores,mode,fn){return new Promise(function(res,rej){try{var t=d.transaction(stores,mode),out=fn(t);t.oncomplete=function(){res(out&&out.result!==undefined?out.result:out)};t.onerror=function(){rej(t.error)};t.onabort=function(){rej(t.error||'abort')}}catch(e){rej(e)}})}
 O.load=function(){
  return db().then(function(d){
   var ks=null,mt=null;
   return tx(d,['clips','meta'],'readonly',function(t){
    var a=t.objectStore('clips').getAllKeys();a.onsuccess=function(){ks=a.result};
    var b=t.objectStore('meta').get('pack');b.onsuccess=function(){mt=b.result||null}}).then(function(){
    O.keys=new Set((ks||[]).map(String));O.meta=mt;d.close();return O.keys.size})})
  .catch(function(){O.keys=new Set();O.meta=null;return 0})};
 /* 取り込み: いまのパックを消してから入れる(1端末に1つ) */
 O.save=function(p){
  return db().then(function(d){
   return tx(d,['clips','meta'],'readwrite',function(t){
    var c=t.objectStore('clips');c.clear();
    p.items.forEach(function(it){c.put(new Blob([it.bytes],{type:'audio/mpeg'}),it.t)});
    t.objectStore('meta').put({name:p.head.name,made:p.head.made,n:p.items.length,at:new Date().toISOString().slice(0,10)},'pack')}).then(function(){d.close();return O.load()})})};
 O.clear=function(){
  return db().then(function(d){return tx(d,['clips','meta'],'readwrite',function(t){t.objectStore('clips').clear();t.objectStore('meta').clear()}).then(function(){d.close();return O.load()})})};
 O.get=function(text){
  var k=O.norm(text);
  return db().then(function(d){var g=null;return tx(d,['clips'],'readonly',function(t){var q=t.objectStore('clips').get(k);q.onsuccess=function(){g=q.result}}).then(function(){d.close();if(!g)throw 'missing';return g})})};
 O.list=function(){return Array.from(O.keys||[])};
 O.has=function(text){return !O.off&&!!O.keys&&O.keys.size>0&&O.keys.has(O.norm(text))};
 O.rateOf=function(rate){var p=1;try{p=+PREF.rate||1}catch(e){}return Math.max(.5,Math.min(2,(+rate||.9)/.9*p))};
 O.note=function(text,src){O.trace.push({t:O.norm(text).slice(0,80),src:src});if(O.trace.length>100)O.trace.shift()};
 /* お手本の入口。パックにあれば自分の声で鳴らして true。無ければ false(呼び手が今までどおり読む) */
 O.sayD=function(text,rate,pitch,done,fallback){
  if(!O.has(text))return false;
  if(typeof AZV==='undefined'||!AZV||!AZV.play)return false;
  var my=(typeof sayTok!=='undefined')?++sayTok:0,fired=false;
  function cur(){return typeof sayTok==='undefined'||my===sayTok}
  function fin(){if(fired||!cur())return;fired=true;if(done)done()}
  function back(why){if(fired||!cur())return;fired=true;O.note(text,'fallback:'+why);fallback()}
  O.get(text).then(function(blob){
   if(fired||!cur())return;
   try{speechSynthesis.cancel()}catch(e){}
   var url=URL.createObjectURL(blob);
   AZV.play(url,function(){O.note(text,'own');try{AZV.audio.playbackRate=O.rateOf(rate)}catch(e){}},
    function(){try{URL.revokeObjectURL(url)}catch(e){}fin()},
    function(e){try{URL.revokeObjectURL(url)}catch(x){}back(String(e))},'demo');
   try{AZV.audio.playbackRate=O.rateOf(rate)}catch(e){}
  },function(e){back(String(e))});
  return true};
 try{O.load()}catch(e){}
 return O})();
