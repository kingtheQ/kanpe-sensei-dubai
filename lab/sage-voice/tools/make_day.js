/* 見本の1日(ドーハ)を作る。文はゲームの本物の台詞、聞き取れた文は【作った見本】(実際の声の記録ではない)。照らし合わせはゲーム本体の analyze() をそのまま使う。
   node tools/make_day.js > day.json */
var fs=require('fs'),path=require('path'),g=fs.readFileSync(path.join(__dirname,'../../../dubai/index.html'),'utf8');
eval(g.slice(g.indexOf('var ONES=['),g.indexOf('/* ---------- 発音チェック: ブラウザ標準')).replace(/^var /gm,'var ')+';global.analyze=analyze;');
var L=[
 ['doh_immig1',1,'Two nights. Then we fly to Lapland.','two nights den we fly to lap land'],
 ['doh_immig1',2,'Yes. It is on my phone. Here.','yes it is on my phone here'],
 ['doh_immig2',3,'Sightseeing. We want to see the old market.','sightseeing we want to see the old market'],
 ['doh_bag1',1,'Belt eight. Is it far from here?','belt eight is it far from here'],
 ['doh_bag2',0,'Sorry, but I think it is ours. Look at the name tag.','sorry but I think it is ours look at the name tag'],
 ['doh_bag2',2,'A red ribbon? I see one over there!','a red ribbon I see one over dare'],
 ['doh_sim1',1,'Seven days is fine. How much is it?','seven days is fine how much is it'],
 ['doh_metro',1,'The Red Line to Msheireb. Got it.','the led line to machine got it'],
 ['doh_metro',3,'A day pass, then. How long does it take?','a day pass Zen how long does it take'],
 ['doh_city_t3',3,'Thank you. That is very kind.','thank you that is very kind'],
 ['doh_city_h4',2,'Yes. There is a small souvenir.','yes dare is a small souvenir'],
 ['doh_rv_talk',1,'Can I really taste them at the shop?','can I really taste dam at the shop'],
 ['doh_rv_talk',1,'Can I really taste them at the shop?','can I really taste damn at the shop',2],
 ['doh_rv_talk',2,"Then I'll visit more than one shop.","then I'll visit more than one shop"],
 ['doh_city_c2',1,'When does the next boat leave?','when does'],
 ['doh_city_c2',4,'Thank you. This is exciting!','play some music']];
var t0=Date.UTC(2026,11,27,1,0),K=function(s){return String(s).replace(/[^A-Za-z']/g,'').toLowerCase()};
var R=L.map(function(x,i){var tg=x[2].split(' '),a=analyze(tg,x[3]);
 return {ts:t0+i*95000,v:x[0],i:x[1],c:'doh',d:5,a:x[4]||1,tg:x[2],hd:x[3],cf:.8,ok:a.okN,n:a.n,p:a.ratio>=.7?1:0,miss:a.words.filter(function(w){return !w.ok}).map(function(w){return {t:K(w.t),h:w.h,k:w.k}})}});
process.stdout.write(JSON.stringify(R,null,1));
