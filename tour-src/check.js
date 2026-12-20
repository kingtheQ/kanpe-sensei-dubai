/* ===== チェックモード(タスク056): ?check=1 を付けた時だけ動く。付けなければ、ここは何もしない =====
   (1) 場所は全部ロックなしで開く(build.py 側で lockedPlace・タブの鍵・券のタブの出し入れを window.__CHK で外す)
   (2) 「CHECK」ボタンから場面一覧を開き、どの場面でも直接始められる。券は Star / oneworld をここで切りかえる
   (3) 前提は満たしたものとして扱う: 券は選んだ扱い・前の場面の言い分け(持ち越し)は返る・割りこみ(出来事)は自動では入らない
   (4) 進行は専用の記録(chk1:)へ。通常のセーブは変わらない(check_shim.js)。旅の骨組み(TRIP: DAY・お金・場所の鍵)は動かさない */
(function(){
if(!window.__CHK)return;
/*C149DATA*/
/*CIDXDATA*/
if(save.ticket!=='star'&&save.ticket!=='ow')save.ticket='ow';
try{document.title='[CHECK] '+document.title}catch(e){}
var css=document.createElement('style');
css.textContent='body:has(#panel>*) #chkBtn{top:calc(env(safe-area-inset-top,0px) + 56px)}'   /* タスク138: 会話中は、CHECK を絵の左上へ(下の選ぶカードにかぶせない) */
+'#chkBtn{position:fixed;left:0;top:46%;z-index:99990;min-width:48px;min-height:40px;padding:4px 8px;border-left:0!important;border-radius:0 8px 8px 0!important;font:700 13px monospace;color:#10131f;background:#ffc72c;border:2px solid #10131f;opacity:.9}'
+'#chkPan{position:fixed;inset:0;z-index:99991;overflow:auto;-webkit-overflow-scrolling:touch;background:#10131f;color:#fff;font:14px/1.45 monospace;padding:12px 12px 80px;box-sizing:border-box}'
+'#chkPan[hidden]{display:none}#chkPan h2{margin:0 0 4px;font-size:16px;color:#ffc72c}#chkPan h3{margin:14px 0 4px;font-size:14px;color:#9ad0e4;border-bottom:1px solid #3a4260}'
+'#chkPan .row{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:4px 0}#chkPan .pn{flex:0 0 100%;font-size:12px;color:#c9cfe4}'
+'#chkPan button,#chkPan a.b{min-height:40px;padding:6px 10px;font:13px monospace;color:#fff;background:#2a3050;border:2px solid #6a74a8;border-radius:6px;text-decoration:none;display:inline-flex;align-items:center}'
+'#chkPan button.on{background:#ffc72c;color:#10131f;border-color:#fff}#chkPan .x{position:sticky;top:0;float:right;background:#8a1538;border-color:#fff}#chkPan p{margin:4px 0;font-size:12px;color:#c9cfe4}'
+'#chkPan .c149{margin:6px 0 0}#chkPan .c149 details{margin:6px 0;border:1px solid #3a4260;border-radius:6px}#chkPan .c149 summary{min-height:40px;padding:6px 8px;display:flex;flex-wrap:wrap;align-items:center;gap:6px;cursor:pointer;font-size:13px;color:#fff}'
+'#chkPan .c149 .tg{padding:1px 6px;border-radius:4px;font-size:11px;background:#2f6b3a;color:#fff}#chkPan .c149 .tg.pend{background:#b8741a}#chkPan .c149 .cn{margin-left:auto;color:#ffc72c}'
+'#chkPan .c149 .in{padding:4px 8px 8px}#chkPan .c149 .ct{margin:8px 0 2px;font-size:12px;color:#9ad0e4}#chkPan .c149 .rw{margin:6px 0;padding:6px 0;border-top:1px dashed #3a4260;min-width:0}'
+'#chkPan .c149 .rw .pn{font-size:13px;color:#fff;word-break:break-all}#chkPan .c149 .rw .wh{font-size:12px;color:#c9cfe4;margin:2px 0;word-break:break-all}#chkPan .c149 .rw .row{margin:4px 0}'
+'#chkPan .c149 .rw button{flex:1 1 130px;justify-content:center;min-width:0}#chkPan .c149 .rw button.dn{background:#2f6b3a;border-color:#fff}#chkPan .c149 .pd{color:#ffb84d}#chkPan .c149 .sr{font-size:11px;color:#8d96bd;word-break:break-all}'
+'#chkPan .cix{margin:6px 0 0}#chkPan .cix .cs{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}#chkPan .cix .cs a.b,#chkPan .cix .cs span.cur{flex:1 1 140px;justify-content:space-between;min-width:0;box-sizing:border-box}'
+'#chkPan .cix .cs span.cur{min-height:40px;padding:6px 10px;display:inline-flex;align-items:center;font:700 13px monospace;color:#10131f;background:#ffc72c;border:2px solid #fff;border-radius:6px}#chkPan .cix .cs .ct2{margin-left:8px;color:#9ad0e4}#chkPan .cix .cs span.cur .ct2{color:#10131f}'
+'#chkPan .cix details{margin:6px 0;border:1px solid #3a4260;border-radius:6px}#chkPan .cix summary{min-height:40px;padding:6px 8px;display:flex;align-items:center;gap:6px;cursor:pointer;font-size:13px;color:#fff}#chkPan .cix .cn{margin-left:auto;color:#ffc72c}'
+'#chkPan .cix .in{padding:2px 8px 8px}#chkPan .cix .rw{display:flex;align-items:center;gap:8px;margin:4px 0;padding:4px 0;border-top:1px dashed #3a4260;min-width:0}#chkPan .cix .rw .pn{flex:1 1 auto;min-width:0;font-size:13px;color:#fff;word-break:break-all}#chkPan .cix .rw button{flex:0 0 auto;min-width:72px;justify-content:center}#chkPan .cix .rw .pd{flex:1 1 100%;color:#ffb84d;font-size:12px}#chkPan .cix .rw.nx{flex-wrap:wrap}';
document.head.appendChild(css);
var btn=el('button','','CHECK');btn.id='chkBtn';btn.type='button';document.body.appendChild(btn);
var pan=el('div','');pan.id='chkPan';pan.hidden=true;document.body.appendChild(pan);
function close(){pan.hidden=true}
/* タスク233: タスク136・137 のルルの声の聞き比べ画面は外した。ルルの声は決まっている(タスク171: Ana・ピッチ −6%・速さ 1.15。voice_data.py の LULU)のに、一覧の Ana の現行の行が速さ 1.00 のままで本番と食い違っていた古いデモのため */
function modeOf(id){var ks=Object.keys(MODES),i,j;for(i=0;i<ks.length;i++){var ps=MODES[ks[i]].p;for(j=0;j<ps.length;j++)if(ps[j].id===id)return ks[i]}return null}
/* 場面を直接始める。前の場面・券・お金は満たしたものとして、場所の鍵は見ない */
function start(pl,vid,from){
 if(!DLG[vid])return;close();
 var mk=modeOf(pl.id);if(mk&&MODE!==mk)setMode(mk);G.at=pl.id;showMap();
 G.evCont=null;startVid(pl,vid,from||null)}
function startPA(from){
 var pl=PBY.hplane;if(!pl||!window.PA)return;close();
 var mk=modeOf(pl.id);if(mk&&MODE!==mk)setMode(mk);G.at=pl.id;showMap();G.evCont=null;
 PA.chk(pl,save.ticket==='star'?'star':'ow',from)}
function startWin(key){
 var i=WSTEP.indexOf(key);if(i<0)return;close();
 if(MODE!=='sage'&&MODES.sage){setMode('sage')}G.at='ticket';showMap();
 save.win={step:i,m:{},cont:5,pick:'star',dk:1};storeSave();winRun()}   /* dk:1 = 選んだ段へ直接(デスクの1枚は飛ばす) */
/* タスク130: 世界一周デスクの1枚から窓口の最初の段まで、本番と同じ順に通す(▶ Next のあと win_memo/win_decl…へ続く) */
function startDesk(){
 if(typeof winDesk!=='function')return;close();
 if(MODE!=='sage'&&MODES.sage){setMode('sage')}G.at='ticket';showMap();
 save.win={step:0,m:{},cont:5,pick:'star'};storeSave();winRun()}
function openPlace(pl){close();var mk=modeOf(pl.id);if(mk&&MODE!==mk)setMode(mk);G.at=pl.id;showMap();enterPlace(pl.id)}
var SLOTS4=['m','d','e','n'];
function vids(p){var a=[],add=function(v){if(v&&a.indexOf(v)<0&&DLG[v])a.push(v)};(p.v||[]).forEach(add);if(p.tkv)Object.keys(p.tkv).forEach(function(k){p.tkv[k].forEach(add)});if(p.menu)p.menu.forEach(function(m){add(m[1])});return a}
function sbtn(t,fn,on){var b=el('button',on?'on':'',t);b.type='button';b.addEventListener('click',fn);return b}
/* ===== タスク149: 変更点チェック(タスク138〜146で変わった場面だけを確認する。C149 = chk149_data.js) =====
   確認済みは localStorage の kanpe-chk149-done。?check=1 では check_shim が chk1: へ向けるので、通常のセーブには触れない。
   別都市の場面は、その都市のページへ ?check=1&chk149=場面ID で移り、着いた先でここ(下の c149auto)が開く */
var C149K='kanpe-chk149-done',C149M=(location.pathname.match(/\/tour\/([a-z]+)\//)||[])[1]||'nbo',C149R=C149M==='nbo'?'./':'../';
function c149done(){try{return JSON.parse(localStorage.getItem(C149K)||'{}')||{}}catch(e){return {}}}
function c149set(k,on){var d=c149done();if(on)d[k]=1;else delete d[k];try{localStorage.setItem(C149K,JSON.stringify(d))}catch(e){}}
function c149items(t){var a=[];t.all.forEach(function(g,i){a.push({key:t.n+':all'+i,g:g})});t.rows.forEach(function(r){a.push({key:t.n+':'+r.v,r:r})});return a}
function c149find(v){var f=null;C149.tasks.forEach(function(t){c149items(t).forEach(function(it){var rs=it.r?[it.r]:it.g.r;rs.forEach(function(r){if(!f&&r.v===v)f=r})})});return f}
function c149open(r){
 var k=r.k||'s',v=r.v,pl,f=null;
 if(k==='none')return false;
 if(k==='pa'){startPA('ca');return true}
 if(k==='place'||k==='hub'){pl=PBY[r.p];if(!pl)return false;close();var m0=modeOf(pl.id);if(m0&&MODE!==m0)setMode(m0);G.at=pl.id;showMap();
  if(k==='place'){enterPlace(pl.id);return true}
  enterPlace(pl.id);runStory(r.a||v);return true}
 Object.keys(MODES).forEach(function(m){MODES[m].p.forEach(function(p){if(!f&&vids(p).indexOf(v)>=0)f=p})});
 if(f){start(f,v,f.hub?'hub':null);return true}
 var sl=null;(typeof EVSLOTS!=='undefined'?EVSLOTS:[]).forEach(function(s){if(!sl&&s.vid===v&&DLG[v])sl=s});
 if(sl){start(PBY[sl.key]||PBY[Object.keys(PBY)[0]],v,'ev');return true}
 Object.keys(MODES).forEach(function(m){MODES[m].p.forEach(function(p){if(!f&&p.hub&&p.tbl&&Object.keys(p.tbl).some(function(k2){return SLOTS4.some(function(s2){return p.tbl[k2][s2]===v})}))f=p})});
 if(f){close();var m1=modeOf(f.id);if(m1&&MODE!==m1)setMode(m1);G.at=f.id;showMap();enterPlace(f.id);runStory(v);return true}
 return false}
/* タスク199: 「CAアナウンス(羽田の機内)」は羽田の機内の場面(PBY.hplane と PA)があるページ(tour/)だけで開ける。ほかの都市ページでは、開けないボタンではなく tour/ へ移って開く */
function c149here(r){return r.c===C149M||(r.k==='pa'&&!!PBY.hplane&&!!window.PA&&!!PA.chk)}
function c149go(r){
 if(c149here(r)){if(!c149open(r)){build();pan.hidden=false;var w=el('p','pd','この場面はここから直接は開けませんでした: '+r.v);pan.insertBefore(w,pan.children[2])}return}
 location.href=C149R+(r.c==='nbo'?'':r.c+'/')+'?check=1&chk149='+encodeURIComponent(r.v)}
function c149auto(){
 var m=location.search.match(/[?&]chk149=([^&#]*)/);if(!m)return;
 var v=decodeURIComponent(m[1]);try{history.replaceState(null,'',location.pathname+'?check=1'+location.hash)}catch(e){}
 var r=c149find(v)||{v:v,c:C149M};
 setTimeout(function(){if(!c149open(r)){build();pan.hidden=false;pan.insertBefore(el('p','pd','自動で開けませんでした: '+v+'。下の一覧から開いてください。'),pan.children[2])}},900)}
function c149tog(key,tg,n){
 var on=!c149done()[key];c149set(key,on);tg.className=on?'dn':'';tg.textContent=(on?'☑':'☐')+' 確認済み';tg.setAttribute('aria-pressed',on?'true':'false');
 var D=c149done(),tot=0,dn=0,per={};C149.tasks.forEach(function(t){var it=c149items(t),d=0;it.forEach(function(x){tot++;if(D[x.key]){dn++;d++}});per[t.n]=d+'/'+it.length});
 var a=document.getElementById('c149all');if(a)a.textContent='全体 '+dn+'/'+tot+'件 確認済み';
 [].forEach.call(document.querySelectorAll('#chkPan .c149 .cn'),function(e){if(per[e.dataset.t])e.textContent=per[e.dataset.t]})}
function c149sec(){
 var D=c149done(),tot=0,dn=0,box=el('div','c149');
 C149.tasks.forEach(function(t){c149items(t).forEach(function(it){tot++;if(D[it.key])dn++})});
 box.appendChild(el('h3','','変更点チェック(タスク138〜146)'));
 var pr=el('p','','全体 '+dn+'/'+tot+'件 確認済み');pr.id='c149all';pr.style.cssText='font-size:14px;color:#ffc72c;font-weight:700';box.appendChild(pr);
 box.appendChild(el('p','','確認済みは専用の記録(chk1:)に保存。「専用の記録を消す」で確認済みも一緒に消えます。ジャンプは別の都市なら、その都市へ移って自動で開きます。'));
 C149.tasks.forEach(function(t){
  var its=c149items(t),d1=0;its.forEach(function(it){if(D[it.key])d1++});
  var det=el('details',''),sm=el('summary','');det.appendChild(sm);
  sm.appendChild(el('b','',String(t.n)));sm.appendChild(el('span','',t.t));
  sm.appendChild(el('span','tg'+(t.st==='pend'?' pend':''),t.st==='pend'?'反映待ち':'反映済み'));
  var cn=el('span','cn',d1+'/'+its.length);cn.dataset.t=t.n;sm.appendChild(cn);
  var inn=el('div','in');det.appendChild(inn);
  if(t.st==='pend')inn.appendChild(el('p','pd','反映待ち: まだ変更前の姿が見えます(場面は開けます)。'));
  inn.appendChild(el('p','sr','出典: '+t.src));
  function line(it,r,head){
   var rw=el('div','rw'),done=!!D[it.key];
   rw.appendChild(el('div','pn',(r.n||r.v)+'  ['+r.v+']  ・'+t.n+(t.st==='pend'?'(反映待ち)':'')));
   rw.appendChild(el('div','wh',head));
   if(r.why)rw.appendChild(el('div','wh pd',r.why));
   var bt=el('div','row');
   if(!r.why&&r.k!=='none'){var j=el('button','',c149here(r)?'ここで開く':(C149.cities[r.c]||r.c)+'へ移って開く');j.type='button';j.addEventListener('click',function(){c149go(r)});bt.appendChild(j)}
   var tg=el('button',done?'dn':'',(done?'☑':'☐')+' 確認済み');tg.type='button';tg.setAttribute('aria-pressed',done?'true':'false');
   tg.addEventListener('click',function(){c149tog(it.key,tg,t.n)});
   bt.appendChild(tg);rw.appendChild(bt);return rw}
  t.all.forEach(function(g,i){var it=its[i],D2=D[it.key];var rw=el('div','rw');rw.appendChild(el('div','pn','全場面: '+g.t));
   var bt=el('div','row');g.r.forEach(function(r){var j=el('button','',(r.n||r.v)+' ['+r.v+']'+(r.c===C149M?'':' →'+(C149.cities[r.c]||r.c)));j.type='button';j.addEventListener('click',function(){c149go(r)});bt.appendChild(j)});
   var tg=el('button',D2?'dn':'',(D2?'☑':'☐')+' 確認済み');tg.type='button';tg.setAttribute('aria-pressed',D2?'true':'false');tg.addEventListener('click',function(){c149tog(it.key,tg,t.n)});bt.appendChild(tg);rw.appendChild(bt);inn.appendChild(rw)});
  var last=null;t.rows.forEach(function(r){var it={key:t.n+':'+r.v};if(r.c!==last){last=r.c;inn.appendChild(el('div','ct',C149.cities[r.c]||r.c))}inn.appendChild(line(it,r,r.w))});
  box.appendChild(det)});
 return box}
/* ===== タスク165: 全都市・全場面インデックス(CIDX = build.py が各ページの場所・台詞・出来事から機械的に作る。手書きの一覧はない) =====
   今いる都市は全場面を「開く」ボタンつきで並べる(開き方は上の start/startPA/startWin/openPlace と、タスク149の c149open と同じ)。
   他の都市は、その都市のページへ ?check=1&chkidx=1 で移り、着いた先ではその都市の画面に着地する(タスク169: パネルは自動で開かない)。保存は何もしない(chk1: へも書かない) */
function cidxOpen(r){
 var k=r.k||'s',v=r.v,pl=PBY[r.p];
 if(k==='none')return false;
 if(k==='pa'){if(!(window.PA&&PA.chk&&PBY.hplane))return false;if(r.a==='meal')startPA('meal');else startPA('ca');return true}
 if(k==='win'){if(typeof WSTEP==='undefined'||!MODES.sage||WSTEP.indexOf(v)<0)return false;startWin(v);return true}
 if(k==='desk'){if(typeof winDesk!=='function')return false;startDesk();return true}
 if(k==='ev'){var sl=null;(typeof EVSLOTS!=='undefined'?EVSLOTS:[]).forEach(function(s){if(!sl&&s.vid===v&&DLG[v])sl=s});if(!sl)return false;start(PBY[sl.key]||pl||PBY[Object.keys(PBY)[0]],v,'ev');return true}
 if(!pl)return false;
 if(k==='place'){openPlace(pl);return true}
 if(k==='hl'){close();var mk=modeOf(pl.id);if(mk&&MODE!==mk)setMode(mk);G.at=pl.id;showMap();enterPlace(pl.id);runStory(v);return true}
 if(!DLG[v])return false;
 start(pl,v,pl.hub?'hub':null);return true}
/* ===== 友達(世界の友達13人+ナイロビの歌手): 出会い・チャット・困りごと・イベントへ直接 =====
   点検モードは割りこみ(出来事)を切ってあり(EVQ='off')、地図に戻ってもチャットは自動で開かない(FR.onMap)。そのため、このモードでは友達に会えない。
   ここから、友達ごとに4つの場面を直接開く。出会い=その友達の国のページ / 困りごと・イベント=チャットが届く次の国のページ(別の都市なら、そのページへ移って自動で開く) /
   チャット=どのページでもその場で開く。本番の起こり方(順番・条件)は変えない: 本番どおりに起こすのは通常モード。記録は専用の置き場(chk1:)だけ */
function frScene(vid){
 var sl=null;(typeof EVSLOTS!=='undefined'?EVSLOTS:[]).forEach(function(s){if(!sl&&s.vid===vid&&DLG[vid])sl=s});
 if(!sl)return false;start(PBY[sl.key]||PBY[Object.keys(PBY)[0]],vid,'ev');return true}
function frRun(c,k){
 if(!window.FR)return false;
 if(k==='m')return frScene('fr_'+c+'_meet');
 if(k==='t')return frScene('fr_'+c+'_trouble');
 if(k==='e')return frScene('fr_'+c+'_event');
 var h=FR.D.f[c]&&(k==='c'||(k==='u'&&FR.D.f[c].afterT)||(k==='v'&&FR.D.f[c].afterE));
 if(!h)return false;close();return FR.chk(c,k==='u'?'T':k==='v'?'E':'C')}
function frPage(c,k){var D=FR.D,f=D.f[c];return k==='m'?D.pg[c]:(k==='t'||k==='e')?D.pg[f.host]:C149M}
function frGo(c,k){
 var pg=frPage(c,k);
 if(pg===C149M){if(!frRun(c,k)){build();pan.hidden=false;pan.insertBefore(el('p','pd','この場面はここから直接は開けませんでした: '+c+' '+k),pan.children[2])}return}
 location.href=C149R+(pg==='nbo'?'':pg+'/')+'?check=1&frgo='+c+'.'+k}
function frauto(){
 var m=location.search.match(/[?&]frgo=([a-z]+)\.([mcteuv])/);if(!m)return;
 try{history.replaceState(null,'',location.pathname+'?check=1'+location.hash)}catch(e){}
 setTimeout(function(){if(!frRun(m[1],m[2])){build();pan.hidden=false;pan.insertBefore(el('p','pd','自動で開けませんでした: '+m[1]+' '+m[2]+'。下の一覧から開いてください。'),pan.children[2])}},900)}
function frSec(){
 var box=el('div','');box.id='chkFr';box.appendChild(el('h3','','友達(出会い・チャット・困りごと・イベントへ直接)'));
 var D=window.FR&&FR.D;if(!D||!D.f){box.appendChild(el('p','','このページには友達のデータがありません'));return box}
 box.appendChild(el('p','','点検モードでは友達の出会いは自動で起きません(割りこみを切ってあるため)。ここから直接開きます。別の都市の場面は、その都市へ移って自動で開きます。チャットはこのページでそのまま開きます。'));
 var nm={};CIDX.cities.forEach(function(c){nm[c.id]=c.n});
 Object.keys(D.f).forEach(function(c){
  var f=D.f[c],row=el('div','row'),pg0=D.pg[c],hs=D.pg[f.host],hasT=!!D.scn['fr_'+c+'_trouble'];
  row.appendChild(el('div','pn',f.name+'  ['+c+']  出会い: '+(nm[pg0]||pg0)+(hasT?' / 困りごと・イベント: '+(nm[hs]||hs):' / チャット: '+(nm[hs]||hs)+'に着いたとき')));
  function b(t,k,pg){row.appendChild(sbtn(t+(pg&&pg!==C149M?' →'+(nm[pg]||pg):''),function(){frGo(c,k)}))}
  b('出会う','m',pg0);b('チャット','c');
  if(hasT){b('困りごと','t',hs);b('困りごとのあとの一言','u');b('イベント','e',hs);b('イベントのあとの一言','v')}
  box.appendChild(row)});
 return box}
function cidxSec(){
 var box=el('div','cix');box.appendChild(el('h3','','全都市・全場面インデックス(タスク165)'));
 box.appendChild(el('p','','都市をタップ: 別の都市はそのページへ移って、このパネルが開いた状態になります。今いる都市は全場面を「開く」で開けます。'));
 var cs=el('div','cs');
 CIDX.cities.forEach(function(c){
  var cnt=CIDXCNT[c.id],t=c.n+(typeof cnt==='number'?'':'');
  if(c.id===CIDX.city){var sp=el('span','cur',t);sp.appendChild(el('span','ct2',(typeof cnt==='number'?cnt:'')+'件・いま'));cs.appendChild(sp)}
  else{var a=el('a','b',t);a.appendChild(el('span','ct2',typeof cnt==='number'?cnt+'件':''));a.href=(C149M==='nbo'?'./':'../')+(c.id==='nbo'?'':c.id+'/')+'?check=1&chkidx=1';cs.appendChild(a)}});
 box.appendChild(cs);
 var tot=0;CIDX.groups.forEach(function(g){tot+=g.r.length});
 box.appendChild(el('p','','いまの都市の場面: '+tot+'件(開けるもの+理由つき)'));
 CIDX.groups.forEach(function(g){
  var det=el('details',''),sm=el('summary','');det.appendChild(sm);sm.appendChild(el('b','',g.t));sm.appendChild(el('span','cn',String(g.r.length)));
  var inn=el('div','in');det.appendChild(inn);
  g.r.forEach(function(r){
   var rw=el('div','rw'+(r.why?' nx':''));rw.dataset.v=r.v;rw.dataset.p=r.p||'';rw.dataset.k=r.k||'s';rw.appendChild(el('div','pn',(r.n||r.p)+'  ['+r.v+']'));
   if(r.why)rw.appendChild(el('div','pd',r.why));
   else{var b=el('button','','開く');b.type='button';b.addEventListener('click',function(){if(!cidxOpen(r)){build();pan.hidden=false;pan.insertBefore(el('p','pd','この場面はここから直接は開けませんでした: '+r.v),pan.children[2])}});rw.appendChild(b)}
   inn.appendChild(rw)});
  box.appendChild(det)});
 return box}
/* タスク211(キング決定 2026-12-13): 画面に出さない3語(復習・テスト・測定)が、このページの台詞・場面の説明・賢者の字幕・ヒント・いまの画面の文字に無いかを調べる。
   語はページの文字に混ざらないよう、文字コードで持つ。点検パネル自身の文字は数えない */
var NG211=['\u5fa9\u7fd2','\u30c6\u30b9\u30c8','\u6e2c\u5b9a'];
function ng211scan(){var src=[],hits=[];
 function add(name,v){try{src.push([name,typeof v==='string'?v:JSON.stringify(v)])}catch(e){}}
 if(typeof DLG!=='undefined')Object.keys(DLG).forEach(function(k){add('DLG.'+k,DLG[k])});
 if(typeof PBY!=='undefined')add('PBY',PBY);
 if(typeof REVLINES!=='undefined')add('賢者の字幕',REVLINES);
 if(typeof HINT211!=='undefined')add('羽田のヒント',HINT211.map(function(h){return h[1]}));
 var keep=pan.hidden;pan.hidden=true;try{add('いまの画面',document.body.innerText||'')}catch(e){}pan.hidden=keep;
 src.forEach(function(x){NG211.forEach(function(w){var i=x[1].indexOf(w);if(i>=0)hits.push(x[0]+': …'+x[1].slice(Math.max(0,i-12),i+w.length+12)+'…')})});
 return {n:src.length,hits:hits}}
function ng211sec(){var box=el('div','');box.appendChild(el('h3','','表に出さない3語の点検(211)'));
 var out=el('p','','');var r=el('div','row');r.appendChild(sbtn('このページを調べる',function(){var x=ng211scan();out.textContent=x.hits.length?('見つかった: '+x.hits.length+'件 / '+x.hits.slice(0,8).join(' ／ ')):('見つかりませんでした(調べた所 '+x.n+'か所)')}));
 box.appendChild(r);box.appendChild(out);return box}
/* タスク212: 引きの手紙・都市ごとの上達の一言・つづきから写真の見本(記録には何も書かない) */
function t212sec(){var box=el('div','');box.id='chk212';box.appendChild(el('h3','','引きの手紙・上達の一言・つづきから写真(212)'));
 if(typeof TRIP==='undefined'||!TRIP.L212){box.appendChild(el('p','','このページには ありません'));return box}
 var C=['NBO','DOH','RVN','ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK'],N={NBO:'ナイロビ',DOH:'ドーハ',RVN:'ロヴァニエミ',ATH:'アテネ',FCO:'ローマ',ZRH:'チューリッヒ',FRA:'フランクフルト',LON:'ロンドン',LIS:'リスボン',JFK:'ニューヨーク',HNL:'ホノルル',SYD:'シドニー',SIN:'シンガポール',BKK:'バンコク'};
 box.appendChild(el('p','','手紙＝その都市の最後の夜に届く、次の都市からの手紙。一言＝その都市のスタッフ。字幕は設定「場面の説明」に従う。'));
 var r1=el('div','row');C.forEach(function(c){r1.appendChild(sbtn('手紙 '+N[c],function(){close();TRIP.letter212(c,null,true)}))});box.appendChild(r1);
 var r2=el('div','row');C.forEach(function(c){r2.appendChild(sbtn('一言 '+N[c],function(){close();TRIP.up212Preview(c,null)}))});box.appendChild(r2);
 var out=el('p','',''),r3=el('div','row');r3.appendChild(sbtn('つづきから写真(いまの旅の記録)',function(){var ph=TRIP.lastPhoto();if(!ph){out.textContent='写真はまだありません(旅の記録なし)';return}out.textContent='';var cv=document.createElement('canvas');cv.width=320;cv.height=150;cv.style.width='100%';cv.style.maxWidth='300px';cv.style.height='auto';TRIP.drawPhoto(cv,ph);out.appendChild(cv)}));
 box.appendChild(r3);box.appendChild(out);return box}
/* タスク235(キング 2026-12-14): チェックモードでも、その都市の到着直後の開き方(手続き中は町が閉じて光らない→手続きを終えると開く)を確かめられるようにする。
   既定は今までどおり全部開く。切替と「到着直後にもどす」は点検の専用の記録(chk1:)だけに効く。通常のプレイの画面には出ない(このファイルは ?check=1 のときだけ走る) */
function open235sec(){var box=el('div','');box.id='chk235';box.appendChild(el('h3','','地図の開き方(235)'));
 var OM=window.OM198;
 if(!OM||!OM.setNormal||!OM.mapOf||!OM.mapOf(MODE)){box.appendChild(el('p','','この画面には都市の地図がありません'));return box}
 var nm=OM.chkNormal(),r=el('div','row');
 r.appendChild(sbtn('全部開く(点検の既定)',function(){OM.setNormal(false);mark235();build()},!nm));
 r.appendChild(sbtn('通常の開き方で見る',function(){OM.setNormal(true);mark235();build()},nm));
 box.appendChild(r);
 var r2=el('div','row');r2.appendChild(sbtn('この都市を到着直後にもどす',function(){OM.arrive();close()}));box.appendChild(r2);
 box.appendChild(el('p','',nm?'いま: 通常の開き方。到着の手続き中は町が閉じて光りません。手続きを終えると町が開いて光ります(旅と同じ順番)。':'いま: 全部開く。どこでも押せば入れます(光り方だけは旅と同じ順番)。'));
 box.appendChild(el('p','','「到着直後にもどす」は、この都市の地図の済みを点検の記録の中だけで消します。通常のセーブには触れません。'));
 return box}
/* 切替がオンのあいだは、CHECK の札に「通常」と出す(どちらの開き方で見ているか分かるように) */
function mark235(){try{btn.textContent=(window.OM198&&OM198.chkNormal&&OM198.chkNormal())?'CHECK 通常':'CHECK'}catch(e){}}
/* ===== 水晶の入口(キング指摘 2026-12-16「チェックモードに水晶の入口が見当たりません」) =====
   水晶の本体(crystal.js・crystal_cmp.js)はナイロビ(tour/)にだけある。ナイロビの点検パネルでは本体の欄をそのまま出し、
   ほかの都市の点検パネルでは「ナイロビへ移って開く」入口を出す(別の都市から友達へ移るのと同じやり方: ?check=1&crys=…)。
   どちらも都市インデックスのすぐ下(友達の欄より上)。入口の動きは CRYS.chkGo の1か所だけ */
function crysTop(){
 var box=el('div','');box.id='chkCrysTop';
 if(window.CRYS&&CRYS.chkSec){box.appendChild(CRYS.chkSec(el,sbtn,close,build));
  if(window.CRYSCMP&&CRYSCMP.chkSec)box.appendChild(CRYSCMP.chkSec(el,sbtn,close,build));return box}
 box.appendChild(el('h3','','未来の声の水晶'));
 box.appendChild(el('p','','水晶はナイロビにあります。ここから、ナイロビへ移って直接開きます(点検モードのまま)。'));
 var r=el('div','row');r.id='chkCrysGo';
 [['日本語の宣言を のこす →ナイロビ','jp'],['3日目の夢へ(ほしいか聞かれる) →ナイロビ','dream'],['水晶の聞き比べ →ナイロビ','cmp']].forEach(function(q){
  r.appendChild(sbtn(q[0],function(){location.href=C149R+'?check=1&crys='+q[1]}))});
 box.appendChild(r);return box}
function crysauto(){
 var m=location.search.match(/[?&]crys=(jp|dream|cmp)(?:&|#|$)/);if(!m)return;
 try{history.replaceState(null,'',location.pathname+'?check=1'+location.hash)}catch(e){}
 setTimeout(function(){
  if(m[1]==='cmp'){build();pan.hidden=false;var t=document.getElementById('chkCrysCmp');if(t&&t.scrollIntoView)t.scrollIntoView();return}
  if(window.CRYS&&CRYS.chkGo&&CRYS.chkGo(m[1]))return;
  build();pan.hidden=false;pan.insertBefore(el('p','pd','水晶を自動で開けませんでした。下の水晶の欄から開いてください。'),pan.children[2])},900)}
function build(){
 pan.textContent='';
 var x=sbtn('閉じる',close);x.className='x';pan.appendChild(x);
 pan.appendChild(el('h2','','点検モード(?check=1)'));
 pan.appendChild(el('p','','記録は専用の置き場。通常のセーブは読みも書きも消しもしません。'));
 pan.appendChild(cidxSec());
 pan.appendChild(crysTop());   /* 水晶(日本語の宣言をのこす／3日目の夢へ／聞き比べ): 都市インデックスのすぐ下。友達の欄より上 */
 pan.appendChild(frSec());   /* 友達(出会い・チャット・困りごと・イベントへ直接) */
 pan.appendChild(open235sec());   /* タスク235: 地図の開き方(全部開く／通常の開き方で見る) */
 if(typeof carlTest==='function'){var ch=el('h3','','カールおじさん(遭遇をすぐ出す)');ch.id='chkCarl';pan.appendChild(ch);var rk=el('div','row');[0,1,2,3].forEach(function(k){rk.appendChild(sbtn('カール '+(k+1)+'回目',function(){close();carlTest(k)}))});rk.appendChild(sbtn('次の移動で出す',function(){carlArm();close()}));pan.appendChild(rk);if(typeof ENC!=='undefined'){var re=el('div','row');re.appendChild(sbtn('知らない人に声をかけられる',function(){close();ENC.stranger(null)}));re.appendChild(sbtn('友達とばったり',function(){close();var f=ENC.friendList();if(!f.length&&window.FR&&FR.D)f=Object.keys(FR.D.f);if(f.length)ENC.friend(null,{fr:f[0]})}));pan.appendChild(re)}   /* 2026-12-20: カール以外の回(enc1220.js)をすぐ出す */if(typeof CARL!=='undefined'&&CARL.order){var rl=el('div','row'),sl=document.createElement('select');sl.id='chkCarlLetter';var o0=document.createElement('option');o0.value='';o0.textContent='手紙: このページの都市';sl.appendChild(o0);CARL.order.forEach(function(kk){var o=document.createElement('option');o.value=kk;o.textContent=kk+' '+CARL.letters[kk].ja;sl.appendChild(o)});rl.appendChild(sl);rl.appendChild(sbtn('この手紙で出す',function(){var kk=sl.value;close();carlTest(Math.max(0,(carlSv().n|0)),kk)}));pan.appendChild(rl)}}   /* タスク246: 16通の手紙をどのページでも選んで出せる(回数=いまの読んだ回数) */   /* タスク199: 全都市ページの点検パネルで、都市インデックスのすぐ下・変更点チェックより上に出す(インデックスが先頭=タスク165は守る)。1〜3回目=手紙／チケット／伝言メモ(3回目で名乗る)・4回目=名前が分かったあと。次の移動で出す=裏の回数を目安まで進める */
 pan.appendChild(c149sec());
 pan.appendChild(ng211sec());   /* タスク211: 表に出さない3語の点検 */
 pan.appendChild(t212sec());   /* タスク212 */
 pan.appendChild(el('h3','','券(場面が券ごとに分かれる場所に効く)'));
 var r1=el('div','row');
 r1.appendChild(sbtn('Star Alliance',function(){save.ticket='star';storeSave();build()},save.ticket==='star'));
 r1.appendChild(sbtn('oneworld',function(){save.ticket='ow';storeSave();build()},save.ticket==='ow'));
 pan.appendChild(r1);
 /* 時間帯(タスク117): 場所×時間帯・台詞の出し分けを、いつでも確かめられるように選ぶ。自動=いまの現地時刻(場所に物語の時刻があればそれ)。選んだ時間帯は専用の記録だけに置く */
 if(typeof TOD!=='undefined'){
  pan.appendChild(el('h3','','時間帯(場所×時間帯・台詞の出し分け)'));
  var rt=el('div','row'),cur=TOD.forced();
  rt.appendChild(sbtn('自動',function(){TOD.set(null);build()},!cur));
  [['m','朝 5-10時'],['d','昼 11-16時'],['e','夕 17-20時'],['n','夜 21-4時']].forEach(function(q){rt.appendChild(sbtn(q[1],function(){TOD.set(q[0]);build()},cur===q[0]))});
  pan.appendChild(rt);pan.appendChild(el('p','','いまの時間帯: '+TOD.now()+'(現地 '+TOD.hour()+'時'+(cur?'・選択中':'・自動')+')。背景は 朝・昼=昼版 / 夕・夜=夜版。'))}
 pan.appendChild(el('h3','','ページ'));
 var r2=el('div','row');
 (function(){var cs=CIDX.cities,i=-1,k;for(k=0;k<cs.length;k++)if(cs[k].id===CIDX.city)i=k;   /* タスク199: 前後の都市は全都市インデックス(CIDX)の並びから作る。手書きの隣り合わせはない */
  [[i-1,'前の都市'],[i+1,'次の都市']].forEach(function(q){var c=cs[q[0]];if(!c)return;var a=el('a','b',q[1]+': '+c.n+'(点検モードのまま)');a.href=C149R+(c.id==='nbo'?'':c.id+'/')+'?check=1';r2.appendChild(a)})})();
 var a2=el('a','b','通常モードで開く');a2.href=location.pathname;r2.appendChild(a2);
 r2.appendChild(sbtn('専用の記録を消す',function(){if(window.__chkReset)window.__chkReset();location.reload()}));
 pan.appendChild(r2);
 Object.keys(MODES).forEach(function(k){
  if(k==='camp')return;   /* タスク202: 合宿の場面・場所は一覧に出さない。カールの練習が裏で使う部品としてだけ残る */
  pan.appendChild(el('h3','','場面一覧: '+MODES[k].b));
  MODES[k].p.forEach(function(p){
   var row=el('div','row');row.appendChild(el('div','pn',(p.name||p.id)+'  ['+p.id+']'));
   var vs=vids(p);
   vs.forEach(function(v){row.appendChild(sbtn(v,function(){start(p,v,p.hub?'hub':null)}))});
   if(p.tbl&&p.hub){var hv=[];Object.keys(p.tbl).forEach(function(k){SLOTS4.forEach(function(sl){var v=p.tbl[k][sl];if(v&&hv.indexOf(v)<0&&!DLG[v])hv.push(v)})});
    hv.forEach(function(v){row.appendChild(sbtn(v,function(){close();var mk=modeOf(p.id);if(mk&&MODE!==mk)setMode(mk);G.at=p.id;showMap();enterPlace(p.id);runStory(v)}))})}   /* ハブの時間帯の行き先(DLG にない聞くだけの場面)を直接開く */
   if(!vs.length||p.listen||p.rest)row.appendChild(sbtn('開く',function(){openPlace(p)}));
   pan.appendChild(row)})});
 try{if(typeof SCH208!=='undefined'&&SCH208.chkRow)SCH208.chkRow(pan,el,sbtn,close)}catch(e){}   /* タスク208: 先生チェンジの問い(点検の入口) */
 var evs=[];(typeof EVSLOTS!=='undefined'?EVSLOTS:[]).forEach(function(s){if(DLG[s.vid]&&evs.indexOf(s.vid)<0)evs.push(s.vid)});
 if(evs.length){pan.appendChild(el('h3','','割りこみ・顔なじみ(出来事の場面)'));var re=el('div','row');
  evs.forEach(function(v){var sl=null;EVSLOTS.forEach(function(s){if(s.vid===v&&!sl)sl=s});var pl=(sl&&PBY[sl.key])||PBY[Object.keys(PBY)[0]];re.appendChild(sbtn(v,function(){start(pl,v,'ev')}))});pan.appendChild(re)}
 if(window.PA&&PA.chk&&PBY.hplane){var pk=save.ticket==='star'?'star':'ow',pr=el('div','row');
  pr.appendChild(el('div','pn','CAアナウンス(048): いまの券 '+(pk==='star'?'Star Alliance → Istanbul':'oneworld → Doha')+'(券は上で切りかえ)'));
  pr.appendChild(sbtn('CAアナウンス 通し',function(){startPA('ca')}));
  pr.appendChild(sbtn('機内食の場面だけ',function(){startPA('meal')}));
  pan.appendChild(pr);pan.appendChild(el('p','','通し: CA場面 → マイク → 機内食で自分の声。声は専用の置き場だけ。終わると地図へ戻る。'))}
 if(typeof WSTEP!=='undefined'&&MODES.sage){pan.appendChild(el('h3','','窓口の流れ(選んだ段から先へ進む)'));var rw=el('div','row');
  rw.appendChild(sbtn('win_desk',startDesk));   /* 130: 世界一周デスク(賢者のあと・窓口の会話の前) */
  WSTEP.forEach(function(k){rw.appendChild(sbtn(k,function(){startWin(k)}))});pan.appendChild(rw)}
}
btn.addEventListener('click',function(){build();pan.hidden=false;pan.scrollTop=0});
/* タスク235(キング実機指摘 2026-12-14「左の CHECK が紙の Gate の頭を隠している」): カールの紙(便箋の形の文のカード)が出ているあいだは、
   CHECK の札を紙の下・右はしへ移す(先生は左に立つので右は空いている)。紙の文字には重ならない。紙が消えたら元の位置へ。紙の見た目・大きさは通常と同じまま */
var c235=document.createElement('style');
c235.textContent='#chkBtn.c235{left:auto;right:0;border-left:2px solid #10131f!important;border-right:0!important;border-radius:8px 0 0 8px!important}';
document.head.appendChild(c235);
var pl235=0;
function place235(){pl235=0;try{
 var sv=document.getElementById('sceneView'),lp=sv&&sv.classList.contains('mtLetter')?document.querySelector('#mtCard.letter .lp'):null,r=lp&&lp.getBoundingClientRect();
 if(!r||!r.height){if(btn.classList.contains('c235')){btn.classList.remove('c235');btn.style.top=''}return}
 var h=window.innerHeight||640,t=Math.round(r.bottom+8);if(t+44>h)t=Math.max(Math.round(r.bottom+2),h-46);
 if(!btn.classList.contains('c235'))btn.classList.add('c235');if(btn.style.top!==t+'px')btn.style.top=t+'px'}catch(e){}}
function q235(){if(pl235)return;pl235=1;(window.requestAnimationFrame||setTimeout)(place235)}
try{new MutationObserver(function(ms){for(var i=0;i<ms.length;i++)if(ms[i].target!==btn){q235();return}}).observe(document.body,{subtree:true,childList:true,attributes:true,attributeFilter:['class','style']})}catch(e){}
window.addEventListener('resize',q235);
setTimeout(mark235,0);
c149auto();
frauto();   /* 友達の入口から別の都市へ移ってきたとき */
crysauto();   /* 水晶の入口から、ナイロビへ移ってきたとき */
/* タスク165: 他の都市から ?check=1&chkidx=1 で来る。タスク169: 着いた先ではパネルを自動で開かず、その都市の画面にそのまま着地する(クエリは使ったら消す。点検パネルは CHECK ボタンで開く) */
if(/[?&]chkidx=1(?:&|#|$)/.test(location.search)){try{history.replaceState(null,'',location.pathname+'?check=1'+location.hash)}catch(e){}}
})();
