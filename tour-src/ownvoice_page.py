# -*- coding: utf-8 -*-
"""自分の声のお手本(試作): 声パック(.kvp)を端末に取り込むページ(ownvoice/index.html。サイトの根の直下)を作る。
   ・ページは通信しない(fetch・送信なし)。選んだファイルは端末の中で読み、IndexedDB(kanpe-ownvoice-v1)に入れるだけ。
   ・文字はすべて textContent で入れる(パックの中の文をHTMLとして扱わない)。
   ・iPhone の「ファイル」で .kvp が選べなくならないよう、input に accept は付けない(中身の先頭 'KVP1' で確かめる)。"""

PAGE = """<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>自分の声のお手本（試作）</title>
<style>
body{margin:0;background:#fff;color:#222;font-family:system-ui,-apple-system,"Hiragino Sans",sans-serif;line-height:1.6}
main{max-width:560px;margin:0 auto;padding:20px 16px 40px}
h1{font-size:20px;margin:0 0 12px}
#st{font-size:16px;margin:0 0 16px}
.btn{display:inline-block;font-size:16px;padding:10px 16px;border:2px solid #444;border-radius:10px;background:#f4f1e8;color:#222;margin:0 8px 8px 0;cursor:pointer}
.btn.del{border-color:#a33;color:#a33;background:#fff}
#msg{min-height:1.6em;font-size:15px;color:#185;margin:4px 0 12px}
#msg.err{color:#a33}
ol{padding-left:1.4em;margin:8px 0 16px}
li{margin:4px 0}
li button{font-size:14px;margin-right:8px;padding:2px 10px;border:1px solid #666;border-radius:8px;background:#fff;cursor:pointer}
.note{font-size:13px;color:#555}
input[type=file]{display:none}
</style></head><body><main>
<h1>自分の声のお手本（試作）</h1>
<p id="st"></p>
<label class="btn" for="f">声パックを選ぶ</label><input id="f" type="file">
<button class="btn del" id="del" type="button">この端末から消す</button>
<p id="msg"></p>
<ol id="ls"></ol>
<p class="note">声はこの端末の中だけに保存し、外へは送りません。</p>
<p class="note"><a href="../tour/">ゲームにもどる</a></p>
</main>
<script>
/*OWNVJS*/
(function(){
 var st=document.getElementById('st'),msg=document.getElementById('msg'),ls=document.getElementById('ls'),f=document.getElementById('f'),del=document.getElementById('del'),au=new Audio(),cur=null;
 function say(t,bad){msg.textContent=t;msg.className=bad?'err':''}
 function draw(){
  var n=OWNV.keys?OWNV.keys.size:0,m=OWNV.meta;
  st.textContent=n?('この端末に入っている声：'+n+'文'+(m&&m.made?'（'+m.made+' 作成）':'')):'この端末には、まだ入っていません。';
  del.style.display=n?'':'none';
  ls.textContent='';
  OWNV.list().sort().forEach(function(t){
   var li=document.createElement('li'),b=document.createElement('button');b.type='button';b.textContent='▶';
   b.onclick=function(){OWNV.get(t).then(function(bl){if(cur)URL.revokeObjectURL(cur);cur=URL.createObjectURL(bl);au.src=cur;au.play().catch(function(){say('再生できませんでした。',1)})},function(){say('この文の声が見つかりません。',1)})};
   li.appendChild(b);li.appendChild(document.createTextNode(t));ls.appendChild(li)})}
 f.onchange=function(){
  var file=f.files&&f.files[0];f.value='';if(!file)return;
  if(file.size>OWNV.LIM.total){say('ファイルが大きすぎます。',1);return}
  say('読みこみ中…');
  file.arrayBuffer().then(function(buf){var p=OWNV.parse(buf);return OWNV.save(p).then(function(){return p})})
   .then(function(p){say(p.items.length+'文を取り込みました。');draw()},function(e){say('声パックとして読めませんでした。（'+String(e).slice(0,40)+'）',1)})};
 del.onclick=function(){if(!confirm('この端末から自分の声を消しますか。'))return;OWNV.clear().then(function(){say('消しました。');draw()},function(){say('消せませんでした。',1)})};
 OWNV.load().then(draw);
})();
</script></body></html>
"""


def html(ownvoice_js):
    return PAGE.replace('/*OWNVJS*/', ownvoice_js)
