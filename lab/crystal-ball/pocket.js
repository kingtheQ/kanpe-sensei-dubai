/* 水晶玉の試作: ルルのポッケ(キング 2026-12-27)。「入れる」を選んだ言葉の玉だけを、このスマホの中(IndexedDB)に置く。外へは送らない。
   1つの玉 = 作った日時・お題・英語・できた英語の声(24kHz の16ビット)。日本語の録音と 聞き取った文字は 入れない。 */
window.POCKET=(()=>{'use strict';
const DB='kanpe-crystal-proto-pocket';let db=null;const mem=new Map();
const open=()=>db||(db=new Promise((ok,ng)=>{const q=indexedDB.open(DB,1);q.onupgradeneeded=()=>{q.result.createObjectStore('tama',{keyPath:'id'});q.result.createObjectStore('koe',{keyPath:'id'})};q.onsuccess=()=>ok(q.result);q.onerror=q.onblocked=()=>ng(q.error||new Error('blocked'))}),db.catch(()=>{db=null}),db);
const run=(st,mode,f)=>open().then(d=>new Promise((ok,ng)=>{const t=d.transaction(st,mode);let r;const q=f(t);if(q)q.onsuccess=()=>{r=q.result};t.oncomplete=()=>ok(r);t.onabort=t.onerror=()=>ng(t.error||new Error('abort'))}));
/* あるかどうかだけ見る(まだ1つも入れていなければ、入れものも作らない) */
const has=async()=>{try{return !indexedDB.databases||(await indexedDB.databases()).some(d=>d.name===DB)}catch(e){return true}};
const list=async()=>{if(!window.indexedDB||!await has())return [];return (await run(['tama'],'readonly',t=>t.objectStore('tama').getAll())||[]).sort((a,b)=>b.at-a.at)};
const i16=x=>{const y=new Int16Array(x.length);for(let i=0;i<x.length;i++)y[i]=Math.max(-1,Math.min(1,x[i]))*32767;return y},f32=y=>{const x=new Float32Array(y.length);for(let i=0;i<x.length;i++)x[i]=y[i]/32767;return x};
/* 文字と声は いっしょに入る。どちらかが だめなら 何も残らない */
const put=(o,pcm)=>run(['tama','koe'],'readwrite',t=>{t.objectStore('tama').add(o);t.objectStore('koe').add({id:o.id,pcm:i16(pcm).buffer})}).then(()=>{mem.set(o.id,pcm);return o});
const koe=async id=>{if(!mem.has(id)){const k=await run(['koe'],'readonly',t=>t.objectStore('koe').get(id));if(!k)throw new Error('none');mem.set(id,f32(new Int16Array(k.pcm)))}return mem.get(id)};
const del=async id=>{await run(['tama','koe'],'readwrite',t=>{t.objectStore('tama').delete(id);t.objectStore('koe').delete(id)});mem.delete(id);if(!(await list()).length){try{(await open()).close()}catch(e){}db=null;await new Promise(ok=>{const q=indexedDB.deleteDatabase(DB);q.onsuccess=q.onerror=q.onblocked=ok})}};
/* 押したら すぐ鳴るように、ポッケを ひらいたときに 声を読んでおく(新しい12こ) */
const ready=L=>Promise.all(L.slice(0,12).map(o=>koe(o.id).catch(()=>{}))),rest=()=>mem.clear();
return {list,put,koe,del,ready,rest,DB}})();
