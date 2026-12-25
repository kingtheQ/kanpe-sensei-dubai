/* ===== AIの返事・手紙を、作った人に知らせる(キング 2026-12-25「知らせるボタンは、設定の中でいいです。世界観が重要です」) =====
   ・出る所は「せってい」のいちばん下の1つだけ。会話の画面と手紙には、ボタンも印も置かない。知らせるものが無いときは、せっていにも出さない。
   ・対象は、いちばん新しく見たAIの文1つ(自由な会話の返事・直した文か、開いた手紙)。この中(メモリ)だけに置き、端末には残さない。ページを変えると消える。
   ・送るもの: その文・えらんだ理由・町と場面の名前だけ。声・自分が話したこと・端末の番号は送らない。文を書く欄は作らない(名前や住所が入らないように)。
   ・送り先: 中継(relay/worker.js)の POST /report。60日で消える。送れないときは「いまは 送れません」と出すだけで、ゲームは止めない。
   ・せっていを開いているあいだは、自由な会話の時計とマイクを止める(FT.hold)。 */
var AIRP=(function(){
 var cur=null,self={waitMs:10000};
 var WHY=[['bad','いやな ことば'],['wrong','まちがい'],['other','そのほか']];
 var T={tag:'おはなし',talk:'さっきの へんじを 知らせる',letter:'さっきの 手紙を 知らせる',
  what:'送るもの：上の文、えらんだもの、町と 場面の名前、送った時刻。あなたの声や 話したことは 送りません。上の文に 入っている言葉は、そのまま 送ります。60日で 消します。',
  go:'知らせる',no:'やめる',busy:'送っています…',ok:'知らせました。ありがとう。',ng:'いまは 送れません。あとで もう一度 おしてね。'};
 self.words=T;self.why=WHY;
 function url(){return (typeof RELAY_URL==='string'&&/^https:\/\//.test(RELAY_URL))?RELAY_URL.replace(/\/+$/,'')+'/report':''}
 /* AIの文を画面に出したときに呼ぶ。place = cafe / school / street / letter */
 self.note=function(text,place,city){text=String(text||'').trim();if(text)cur={text:text.slice(0,700),place:place,city:city||''}};
 self.talk=function(S,text){var v=String(S&&S.vid||''),c='';try{c=CAF242.ctx(S).city||''}catch(e){}
  self.note(text,(S&&S.d&&S.d.stalk)?'street':/_sch_/.test(v)?'school':'cafe',c)};
 self.last=function(){return cur?{text:cur.text,place:cur.place,city:cur.city}:null};
 /* せってい(openSettings)の最後に呼ばれる */
 self.section=function(b){
  if(!cur||!url())return;var it=cur,why='',busy=false,s=sSec(T.tag);s.id='airp1225';
  var op=el('button','btn sub',it.place==='letter'?T.letter:T.talk),bx=el('div','airp'),msg=el('div','dd2','');op.type='button';op.setAttribute('aria-expanded','false');bx.hidden=true;msg.setAttribute('role','status');msg.hidden=true;
  bx.appendChild(el('div','airt',it.text));
  var sg=el('div','sseg col'),bs=[];WHY.forEach(function(w){var x=el('button',null,w[1]);x.type='button';x.setAttribute('aria-pressed','false');x.addEventListener('click',function(){if(busy)return;why=w[0];bs.forEach(function(y){y.setAttribute('aria-pressed',y===x?'true':'false')});go.disabled=false});bs.push(x);sg.appendChild(x)});
  bx.appendChild(sg);bx.appendChild(el('div','dd2',T.what));
  var row=el('div','airr'),go=el('button','btn sub',T.go),no=el('button','btn sub',T.no);go.type=no.type='button';go.disabled=true;row.appendChild(go);row.appendChild(no);bx.appendChild(row);
  function say1(t){msg.textContent=t;msg.hidden=!t}
  function fold(){bx.hidden=true;op.hidden=false;op.setAttribute('aria-expanded','false')}
  op.addEventListener('click',function(){say1('');bx.hidden=false;op.hidden=true;op.setAttribute('aria-expanded','true');try{s.scrollIntoView({block:'nearest'})}catch(e){}});
  no.addEventListener('click',function(){if(busy)return;say1('');fold();op.focus()});
  go.addEventListener('click',function(){if(busy||!why)return;busy=true;go.disabled=true;say1(T.busy);
   send(it,why,function(ok){busy=false;
    if(ok){if(cur===it)cur=null;try{FT.drop(it.text)}catch(e){}bx.hidden=true;op.hidden=true;say1(T.ok)}else{go.disabled=false;say1(T.ng)}
    try{msg.scrollIntoView({block:'nearest'})}catch(e){}})});
  s.appendChild(op);s.appendChild(bx);s.appendChild(msg);b.appendChild(s)};
 function send(it,why,cb){
  var done=false,ac=window.AbortController?new AbortController():null;function end(ok){if(done)return;done=true;clearTimeout(to);cb(ok)}
  var to=setTimeout(function(){try{if(ac)ac.abort()}catch(e){}end(false)},self.waitMs);
  if(navigator.onLine===false){end(false);return}
  try{fetch(url(),{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({text:it.text,why:why,place:it.place,city:it.city}),cache:'no-store',signal:ac?ac.signal:undefined})
   .then(function(r){end(!!r.ok)}).catch(function(){end(false)})}catch(e){end(false)}}
 return self})();
