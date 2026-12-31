/* ===== 話している間に台詞の枠をさわっても、場面が止まらない(2026-12-29。新しい5つの町を作っていて見つけた。キング「審査のあとに直す」) =====
   台詞の枠をさわると、相手の台詞をもう一度読む(キングの番で聞き直すため)。ところが、相手・ルルが話している最中にさわると、
   読みかけの声が捨てられ、「読み終わったら次へ進む」合図もいっしょに消えて、そのまま場面が動かなくなっていた。
   直し: 話が自分で次へ進む間は、さわっても読み直しを始めない。キングの番(カンペ・▶の選択)で聞き直すタップは、今までどおり。
   使う所: 土台の「台詞の枠を押した」処理(build.py)。恒常テスト: tests/test_tapfreeze1229.py */
var TAP1229=(function(){
 /* pass=言えたあとの相づち / rep=相手のひとこと / help=ルルが代わりに言う / echo=賢者の水晶 / menu242・bye242=先生のメニューとお別れ / free=自由な会話 / pa=放送のマイク */
 var W={pass:1,rep:1,help:1,echo:1,menu242:1,bye242:1,free:1,pa:1},on=0;
 if(typeof SPK!=='undefined'){var a=SPK.start,b=SPK.end,c=SPK.off;
  SPK.start=function(){return on=a.apply(this,arguments)};
  SPK.end=function(k){if(k===this.k)on=0;return b.apply(this,arguments)};
  SPK.off=function(){on=0;return c.apply(this,arguments)}}
 /* true=いまは読み直さない。npc=相手が台詞を言っている間 / retry=聞き返しとお手本が鳴っている間 */
 return function(){var p=G.phase;return !!(W[p]||(p==='npc'&&spSay)||(p==='retry'&&on))}})();
