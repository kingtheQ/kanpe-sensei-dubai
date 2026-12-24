/* 固定の台詞の音声ファイル化(2026-12-24・第1段階): 声が出る文を全部数えて、3つに分け、費用と容量を見積もる。
   通信しない・音声を作らない・リポジトリの中のファイルを書きかえない。
     node tour-src/voicefile/count.js                 … 集計を画面に出す(いつもこれで数え直せる)
     node tour-src/voicefile/count.js --json out.json … 1行ずつの一覧(文・声・ピッチ・速さ・使う場面)も書き出す
     node tour-src/voicefile/count.js --md out.md     … 集計をMarkdownの表で書き出す
   しくみ: 生成済みのページ(tour/ 14枚・tour/ending)を node の vm で開き(tests/enc1223_harness.js の boot)、ゲーム本体の関数(turnsOf・ctxAt・applyCtx・AZV.who・AZV.voiceOf・
   AZV.jaLine・AZV.rate …)をそのまま使って「どの文が・だれの声・どの速さで鳴るか」を決める。鍵(ファイル名)は AZV.keyStr と同じ式。 */
'use strict';
const fs=require('fs'),path=require('path'),crypto=require('crypto');
const ROOT=path.resolve(__dirname,'../..')+'/',SRC=ROOT+'tour-src/';
const rd=f=>fs.readFileSync(f,'utf8');
const hs=rd(SRC+'tests/enc1223_harness.js'),cut=hs.indexOf('const ROOT=process.argv[2]');
if(cut<0)throw new Error('tests/enc1223_harness.js の形が変わった(boot を取り出せない)');
const {boot}=(new Function('require',hs.slice(0,cut)+';return {boot}'))(require);
const PAGE_JS=rd(__dirname+'/collect_in_page.js').replace(/^\/\*[\s\S]*?\*\/\s*/,'').trim();
const PAGES={nbo:'tour/index.html',doh:'tour/doha/index.html',rvn:'tour/rovaniemi/index.html',ath:'tour/athens/index.html',rom:'tour/rome/index.html',zur:'tour/zurich/index.html',fra:'tour/frankfurt/index.html',lon:'tour/london/index.html',lis:'tour/lisbon/index.html',nyc:'tour/newyork/index.html',hnl:'tour/honolulu/index.html',syd:'tour/sydney/index.html',sin:'tour/singapore/index.html',bkk:'tour/bangkok/index.html',end:'tour/ending/index.html'};
const CITY={hnd:'羽田(冒頭・窓口をふくむ)',nbo:'ナイロビ',doh:'ドーハ',rvn:'ロヴァニエミ',ath:'アテネ',rom:'ローマ',zur:'チューリッヒ',fra:'フランクフルト',lon:'ロンドン',lis:'リスボン',nyc:'ニューヨーク',hnl:'ホノルル',syd:'シドニー',sin:'シンガポール',bkk:'バンコク',end:'終わりのアルバム',title:'タイトル',all:'共通(どの都市でも使う)'};
/* 閉じた部品の中の値だけを、元の JS から読む。形が変わって読めないときは止める(数え落としを黙って通さない) */
function lit(file,re){const s=rd(SRC+file),m=re.exec(s);if(!m)throw new Error(file+': '+re+' が見つからない');let j=m.index+m[0].length,k=j,d=0,q=null;
 for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\')k++;else if(c===q)q=null;continue}if(c==='/'&&s[k+1]==='*'){k=s.indexOf('*/',k)+1;continue}if(c==='"'||c==="'")q=c;else if('{['.includes(c))d++;else if('}]'.includes(c)&&--d===0){k++;break}}
 return (new Function('return ('+s.slice(j,k)+')'))()}
const flat=o=>typeof o==='string'?[o]:Array.isArray(o)?[].concat(...o.map(flat)):Object.keys(o).reduce((a,k)=>a.concat(flat(o[k])),[]);
const strs=(s,re)=>{const a=[];let m;while(m=re.exec(s))a.push((new Function('return '+m[1]))());return a};
const V=n=>new RegExp('var '+n+'\\s*=\\s*(?=[{\\[])');
function ext(c){const E={lulu:[],king:[],sage:[],lines:[],c:[]},add=(s,L,r)=>E.lulu.push({s,L:flat(L),r}),STR='(\'(?:[^\'\\\\]|\\\\.)*\'|"(?:[^"\\\\]|\\\\.)*")';
 if(c==='end'){const s=rd(SRC+'ending.js'),dt=strs(rd(ROOT+PAGES.end),new RegExp('DECL_TEXT\\s*=\\s*'+STR,'g'))[0];if(!dt)throw new Error('ending: DECL_TEXT');
  const L=strs(s,new RegExp("endSay\\('Lulu','lulu',"+STR+'(?=,)','g')).concat(strs(s,new RegExp('npc:'+STR,'g')),["Let's keep this page.",'Here is the day we left, and here is today.','Listen. This is the sentence, then and now.','Listen. The day we left, and today.'],[dt]);
  if(L.length<12)throw new Error('ending.js の台詞が読めない: '+L.length);
  [...new Set(L)].forEach(t=>E.lines.push({k:'終わりのアルバムのルル',vid:'ending',t,sp:'lulu',p:1.35}));
  E.c=[{k:'旅の合計金額',vid:'ending',t:'We spent ¥… It was worth it.'},{k:'旅の日ごとのメモ',vid:'ending',t:'Day N. …'}];return E}
 const cr=rd(SRC+'crystal.js');E.sage=[...new Set(strs(cr,new RegExp('\\{n:'+STR,'g')).concat(strs(cr,new RegExp('(?:sagePanel|bye)\\('+STR,'g')),['This is the last crystal ball gift.']))];if(E.sage.length<8)throw new Error('crystal.js の台詞が読めない');
 add('onemap',lit('onemap.js',V('FINL').source?/FINL\s*=\s*(?=\{)|var FINL=(?=\{)/:0));
 if(c==='nbo'){E.lines.push({k:'窓口の一言',vid:'win_pick',t:strs(rd(SRC+'window.js'),new RegExp('PICKQ1221='+STR,'g'))[0],sp:'desk_rtw'});
  strs(rd(SRC+'window.js'),new RegExp('L\\.push\\(\\{n:'+STR+'(?=,)','g')).forEach(t=>{if(!/'\+/.test(t))E.lines.push({k:'窓口の一言',vid:'win_memo',t,sp:'desk_rtw'})});
  E.lines.push({k:'窓口の一言',vid:'win_consent',t:'King, one question before we start.',sp:'lulu',p:1.35},{k:'窓口の一言',vid:'win_pick',t:'Which ticket, King?',sp:'lulu',p:1.35},
   {k:'機内のマイクの場面',vid:'hnd_ev_ca',t:'No problem. I will do it myself. Thank you!',sp:'hnd:tk_crew'},{k:'機内のマイクの場面',vid:'hnd_ev_ca',t:'Perfect! Thank you so much!',sp:'hnd:tk_crew'});
  E.c=[{k:'前の旅のメモ(窓口)',vid:'win_memo',t:'前回、…に行きたいと言っていましたね。'},{k:'前の旅のメモ(窓口)',vid:'win_memo',t:'前回は、「…」の音が少しむずかしかったですね。'}]}
 if(c==='rvn'){add('mapfx1222',lit('mapfx1222.js',V('LINES')));const M=lit('rvnnight.js',V('MENU'));add('rvnnight',[M.q,...flat(lit('rvnnight.js',V('WINDOW_LINES'))),'Look.']);E.king.push({s:'rvnnight',L:[M.aur,M.room],r:.9})}
 if(c==='nyc'){const L=lit('skate.js',V('LINES'));add('skate',[L.ok,L.fall,L.clear]);E.lines.push({k:'ミニゲームの店員の一言',vid:'skate',t:L.invite[0],sp:'nyc:n_skate'})}
 if(c==='hnl'){add('cliff',lit('cliff.js',V('LINES')));add('sea',lit('sea1223.js',V('LINES')),1)}
 if(c==='sin')add('jewel',lit('jewel1221.js',/ LINES:(?=\{)/));
 return E}
const cjk=t=>(t.match(/[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]/g)||[]).length;   /* 漢字は2文字ぶんの課金(公式) */
function bill(r){const p=Math.round((r.rate-1)*100);let mk=0;if(p||r.p)mk+=('<prosody'+(p?' rate="'+(p>0?'+':'')+p+'%"':'')+(r.p?' pitch="'+r.p+'"':'')+'></prosody>').length;if(r.ml)mk+='<lang xml:lang="en-US"></lang>'.length;return [...r.t].length+cjk(r.t)+mk}
const secs=r=>r.ja?[...r.t].length*.16/r.rate:[...r.t].length*.079*(r.v==='en-US-AnaNeural'?.95/r.rate:1);   /* 長さの見こみは多めの側(実測の幅 0.0606〜0.079秒/字。voice-size-report-v1) */
const keyOf=r=>crypto.createHash('sha256').update(r.v+'|'+r.p+'|'+r.rate.toFixed(2)+'|'+r.t+(r.ph?'|ph:'+r.ph:'')).digest('hex').slice(0,20);
/* A の中の分け方 */
const G1={'ルルが代わりに言う(カンペの文)':'A2','手紙の読み方(ほかの先生30人)':'A3','フリートークの決まり文(先生)':'A3','知らない人(声は毎回くじ引き)':'A4'};
const GN={A1:'A1 旅で鳴る固定の台詞',A2:'A2 ルルがカンペを代わりに言う声',A3:'A3 英語の先生30人ぶんの声(手紙・フリートーク)',A4:'A4 道で会う知らない人(27の声×88話題)'};
const warn=[];let all=[],checked=0;
for(const c of Object.keys(PAGES)){const p=boot(ROOT+PAGES[c]);if(p.errs.length)warn.push(c+': ページが開けない '+p.errs[0]);
 const j=JSON.parse(p.ev('('+PAGE_JS+')('+JSON.stringify(c)+','+JSON.stringify(ext(c))+')'));all=all.concat(j.o);j.w.forEach(w=>warn.push(w));checked+=j.nc}
/* タイトルの語り(world/index.html の NARRV。AZV とは別の作り) */
{const w=rd(ROOT+'world/index.html'),m=/var OPENING_LINES=(\[[\s\S]*?\]);/.exec(w);if(!m)throw new Error('world: OPENING_LINES');(new Function('return '+m[1]))().forEach(t=>all.push({m:'azure',k:'タイトルの語り',t,v:'ja-JP-AoiNeural',p:'+5%',rate:1.15,ja:1,vid:'title',pg:'title',sp:'lulu'}))}
const cityOf=r=>/^(hnd|win|ticket|sage)_/.test(r.vid||'')?'hnd':r.pg;
const F={};   /* 1ファイル = 1つの鍵 */
all.filter(r=>r.m==='azure').forEach(r=>{const h=keyOf(r),g=G1[r.k]||'A1',o=F[h]||(F[h]={h,t:r.t,v:r.v,p:r.p,rate:r.rate,ja:r.ja||0,ml:r.ml||0,ph:r.ph||'',g,k:new Set(),pg:new Set(),sp:new Set(),vid:new Set(),n:0});
 if(g<o.g)o.g=g;o.k.add(r.k);o.pg.add(cityOf(r));o.sp.add(r.sp);if(o.vid.size<6)o.vid.add(r.vid)});
/* 「行数」= 台本に書かれた行(場面・話者・文の組)。ページごとの同じ部品は1回だけ数える */
const seen=new Set();all.forEach(r=>{const own=/^場面の台詞/.test(r.k)||r.k==='会話の締めの一言';const id=[r.m,r.k,r.sp,r.t,r.rate,own?r.vid:''].join('|');if(seen.has(id))return;seen.add(id);r.u=1;if(r.m==='azure')F[keyOf(r)].n++});
const files=Object.values(F);files.forEach(f=>{f.c=[...f.t].length;f.b=bill(f);f.s=secs(f);f.city=f.pg.size>1?'all':[...f.pg][0]});
const agg=(L,fn)=>{const o={};L.forEach(f=>{const k=fn(f),x=o[k]||(o[k]={lines:0,files:0,chars:0,bill:0,sec:0});x.lines+=f.n;x.files++;x.chars+=f.c;x.bill+=f.b;x.sec+=f.s});return o};
const PRICE=15,JPY=2386.425;   /* 100万文字あたり。2026-12-16 に公式の価格表(Azure Retail Prices API・S1 Neural Text To Speech Characters)で確認した値 */
const nf=n=>Math.round(n).toLocaleString('en-US'),mb=(s,k)=>(s*k/8/1000).toFixed(0);
const out=[];const P=s=>out.push(s);
function table(title,o,name){P('\n### '+title+'\n');P('| '+name+' | 行数 | ファイル | 文字数 | 課金文字数 | 費用(ドル) | 費用(円) | 長さ(時間) | MP3 48k(MB) | Opus 24k(MB) |');P('|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|');
 const T={lines:0,files:0,chars:0,bill:0,sec:0};const row=(k,x)=>P('| '+[k,nf(x.lines),nf(x.files),nf(x.chars),nf(x.bill),(x.bill*PRICE/1e6).toFixed(2),nf(x.bill*JPY/1e6),(x.sec/3600).toFixed(1),mb(x.sec,48),mb(x.sec,24)].join(' | ')+' |');
 Object.keys(o).sort((a,b)=>name==='声'?o[b].bill-o[a].bill:0).forEach(k=>{row(k,o[k]);for(const q in T)T[q]+=o[k][q]});row('**合計**',T);return T}
P('# 数えた結果(tour-src/voicefile/count.js の出力)');
table('Aの中の分け方',(()=>{const o=agg(files,f=>f.g),r={};Object.keys(GN).forEach(k=>{if(o[k])r[GN[k]]=o[k]});return r})(),'分け方');
const A1=files.filter(f=>f.g==='A1');
{const o=agg(A1,f=>f.city),r={};Object.keys(CITY).forEach(k=>{if(o[k])r[CITY[k]]=o[k]});table('A1 を都市別',r,'都市')}
{const o=agg(files.filter(f=>f.g==='A2'),f=>f.city),r={};Object.keys(CITY).forEach(k=>{if(o[k])r[CITY[k]]=o[k]});table('A2 を都市別',r,'都市')}
table('A1 を種類別',agg(A1,f=>[...f.k][0]),'種類');
table('A全体を言語別',agg(files,f=>f.ja?'日本語':'英語'),'言語');
table('A1+A2 を声別',agg(files.filter(f=>f.g<'A3'),f=>f.v+(f.p?' '+f.p:'')),'声');
/* B */
{const K=all.filter(r=>r.m==='king'),t={},r2={};K.forEach(r=>{t[r.t]=1;r2[r.t+'|'+r.rate]=1});const a=Object.keys(t),ch=a.reduce((s,x)=>s+[...x].length,0),sec=ch*.079;
 P('\n### B キングの台詞・お手本・選択肢(いまは端末の読み上げ)\n');P('| 文(重複なし) | 文字数 | 速さちがいも別に数えると | 1つの声で1回ずつ作る費用(ドル / 円) | 長さ(時間) | MP3 48k(MB) |');P('|--:|--:|--:|--:|--:|--:|');
 P('| '+[nf(a.length),nf(ch),nf(Object.keys(r2).length),(ch*PRICE/1e6).toFixed(2)+' / '+nf(ch*JPY/1e6),(sec/3600).toFixed(1),mb(sec,48)].join(' | ')+' |');
 const lu={};files.filter(f=>f.v==='en-US-AnaNeural').forEach(f=>{lu[f.t]=1});P('\nこのうち、A2でルルの声のファイルができる文: '+nf(a.filter(x=>lu[x]).length))}
/* 声のない人・放送 */
{const o={};all.filter(r=>r.u&&(r.m==='native'||r.m==='pa')).forEach(r=>{const k=r.m==='pa'?'放送(空港・機内)':(r.sp?r.pg+':'+r.sp:'話者の指定なし');(o[k]=o[k]||{n:{},v:new Set()}).n[r.t]=1;o[k].v.add(r.vid)});
 P('\n### 相手の台詞なのに、いま端末の読み上げで鳴っているもの\n');P('| 話す人 | 文 | 文字数 | 場面 |');P('|---|--:|--:|---|');let n=0,c=0;Object.keys(o).forEach(k=>{const t=Object.keys(o[k].n),ch=t.reduce((s,x)=>s+[...x].length,0);n+=t.length;c+=ch;P('| '+[k,t.length,nf(ch),[...o[k].v].slice(0,5).join('・')].join(' | ')+' |')});P('| **合計** | '+n+' | '+nf(c)+' | |')}
{const o={};all.filter(r=>r.m==='var'||r.m==='combo').forEach(r=>{const x=o[r.k]||(o[r.k]={s:new Set(),e:r.t});x.s.add((r.sp||'')+r.t)});P('\n### C ファイルにできない・しない文(道具が見つけたぶん)\n');P('| 種類 | 組み合わせの数 | 例 |');P('|---|--:|---|');Object.keys(o).forEach(k=>P('| '+[k,nf(o[k].s.size),o[k].e.slice(0,90)].join(' | ')+' |'))}
P('\n数えなかった、いまの流れで使わない窓口の場面: '+[...new Set(all.filter(r=>r.m==='old').map(r=>r.t))].length);
P('\n本物の読み上げ(sayVoiced)が求める鍵と突き合わせた回数: '+nf(checked)+'(違い '+warn.filter(w=>/鍵が違う/.test(w)).length+')');
warn.forEach(w=>P('\n注意(数えそこねの疑い): '+w));
const text=out.join('\n')+'\n',arg=n=>{const i=process.argv.indexOf(n);return i>0?process.argv[i+1]:null};
if(arg('--md'))fs.writeFileSync(arg('--md'),text);
if(arg('--json'))fs.writeFileSync(arg('--json'),JSON.stringify({files:files.map(f=>Object.assign({},f,{k:[...f.k],pg:[...f.pg],sp:[...f.sp],vid:[...f.vid]})),king:[...new Set(all.filter(r=>r.m==='king').map(r=>r.t))]}));
process.stdout.write(text);process.exitCode=warn.length?1:0;
