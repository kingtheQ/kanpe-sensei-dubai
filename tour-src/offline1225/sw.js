/* 空港えいご物語: ネットにつながらないときの1枚だけを受け持つ(2026-12-25 キング)。build.py が作る。手で直さない(もとは tour-src/offline1225/)。
   いちばん大事な決まり: ゲームの中身は1つもためない。
    ・ページを開くときは、かならずネットへ取りに行く(ブラウザの一時保存も使わず、新しいかを毎回たずねる)。だから直しはすぐ届く
    ・つながらないとき・サーバーがこけたときだけ、下の PAGE を返す。絵や音などほかの通信にはさわらない
    ・Cache Storage は開かない・消さない(「未来の声の水晶」の部品が使っているため)
    ・PAGE はこのファイルの中の文字。新しい sw.js が届くと、次からは新しい1枚になる
   やめたくなったら: この中身を「install で skipWaiting、activate で registration.unregister()」だけにして置く(ファイルを消すだけでは止まらない)。 */
var VER='/*VER*/',PAGE=/*PAGE*/'';
self.addEventListener('install',function(){self.skipWaiting()});
self.addEventListener('activate',function(e){e.waitUntil(self.clients.claim())});
function page(why){return new Response(PAGE.replace('data-why="off"','data-why="'+why+'"').replace('/*HOME*/',new URL('world/',self.registration.scope).href),
 {status:200,headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'no-store','X-Kanpe-Offline':why+' '+VER}})}
self.addEventListener('fetch',function(e){
 var q=e.request;if(q.method!=='GET'||q.mode!=='navigate')return;
 e.respondWith(fetch(q.url,{cache:q.cache==='reload'||q.cache==='no-store'?q.cache:'no-cache',credentials:'same-origin',redirect:'manual'}).then(
  function(r){return r.status===404||r.status>=500?page('busy'):r},
  function(){return page('off')}))});
