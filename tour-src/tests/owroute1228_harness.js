/* 2026-12-28(恒常テストの道具・ブラウザ不要): 作ったページから、券ごとの「できあがった台詞」と場所の札を読む。使い方: node owroute1228_harness.js <リポジトリの根> */
const fs=require('fs'),vm=require('vm'),ROOT=process.argv[2],J=JSON.stringify;
const PAGE={NBO:'',DOH:'doha',RVN:'rovaniemi',ATH:'athens',FCO:'rome',ZRH:'zurich',FRA:'frankfurt',LON:'london',LIS:'lisbon',JFK:'newyork',HNL:'honolulu',SYD:'sydney',SIN:'singapore',BKK:'bangkok'};
function json(h,at){let d=0,s=false,e=false,i=at;for(;i<h.length;i++){const c=h[i];if(s){if(e)e=false;else if(c==='\\')e=true;else if(c==='"')s=false;continue}if(c==='"')s=true;else if(c==='{')d++;else if(c==='}'&&!--d)break}return JSON.parse(h.slice(at,i+1))}
const out={dlg:{},tip:{},trip:null};
for(const c of Object.keys(PAGE)){
 const h=fs.readFileSync(ROOT+'/tour/'+(PAGE[c]?PAGE[c]+'/':'')+'index.html','utf8'),D=json(h,h.search(/\bvar TOURDLG=\{/)+'var TOURDLG='.length);
 const tips={};for(const m of h.matchAll(/(?:"id": "([a-z0-9]+)"|\bid:'([a-z0-9]+)')[^{}]{0,400}?\b"?tip"?: ?(\["[^\]]*\]|\['[^\]]*\])/g)){try{tips[m[1]||m[2]]=vm.runInNewContext(m[3])}catch(e){}}
 const heads={};for(const m of h.matchAll(/\b(arr|city|dep|stay|air|opt|xap|hdep):\{p:[^{}]*?h:'([^']*)'/g))heads[m[1]]=m[2];
 const code=(h.match(/window\.OW1224=\{[\s\S]*?OW1224\.apply\(\);/)||[''])[0];
 for(const tk of ['star','ow','old']){
  const DLG=JSON.parse(J(D)),PBY=Object.fromEntries(Object.entries(tips).map(([k,v])=>[k,{tip:v.slice()}])),MODES=Object.fromEntries(Object.entries(heads).map(([k,v])=>[k,{h:v}])),w={DLG,PBY,MODES,TRIP:{state:()=>({tk:tk==='old'?'ow':tk}),owOld1228:()=>tk==='old'}};w.window=w;
  let r=null;if(code){vm.createContext(w);vm.runInContext(code,w);r=w.OW1224.on}
  const ch=Object.keys(D).filter(v=>J(D[v])!==J(DLG[v]));
  (out.dlg[tk]=out.dlg[tk]||{})[c]={D:DLG,changed:ch,on:r,tip:Object.fromEntries(Object.entries(PBY).map(([k,v])=>[k,v.tip])),head:Object.fromEntries(Object.entries(MODES).map(([k,v])=>[k,v.h]))}}}
const T={console,localStorage:{getItem:()=>null,setItem(){},removeItem(){}},document:{createElement:()=>({style:{}}),getElementById:()=>null,addEventListener(){}},setTimeout(){},Intl,Date,Math,JSON};T.window=T;vm.createContext(T);
vm.runInContext(fs.readFileSync(ROOT+'/tour-src/trip.js','utf8'),T);const R=T.TRIP;
out.trip={LEGS:R.LEGS,ROWS:R.ROWS,IMPL:R.IMPL,AIRP:R.AIRP,OLD:R.OWOLD1228,GROUPS:R.GROUPS};
process.stdout.write(J(out));
