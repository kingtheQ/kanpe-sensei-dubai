/* 水晶玉の試作(この lab/crystal-ball/ の中だけ)。声づくりを 複数の計算役で並べて進めるために、ページと声の部品へ2つの見出しを足すだけ。
   何も保存しない。ゲームのページには かからない。 */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);if(u.origin!==location.origin||!(q.mode==='navigate'||u.pathname.endsWith('/fast.js')))return;
 e.respondWith(fetch(q).then(r=>{if(!r.ok||r.type==='opaqueredirect')return r;const h=new Headers(r.headers);h.set('Cross-Origin-Opener-Policy','same-origin');h.set('Cross-Origin-Embedder-Policy','credentialless');return new Response(r.body,{status:r.status,statusText:r.statusText,headers:h})}))});
