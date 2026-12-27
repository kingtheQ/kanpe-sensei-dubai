/* ===== せってい「クレジット」(2026-12-26): 使わせてもらっているもの(天気・字・絵の土台・発音記号・声・部品)の権利表示 =====
   ・ふだんは「クレジットを 見る」の1つだけ。押すと開く。場面の画面には何も足さない。地図の天気の下の小さな「Open-Meteo」は onemap.js(Open-Meteo の条件: 天気を出す所のそばにリンク)。
   ・ライセンスの全文は、サイトの根の licenses.txt の1か所。部品を足したら、ここと licenses.txt の両方に足す(恒常テスト test_storefix1226.py) */
var CRED1226_LIST=[
 ['いまの 天気','Open-Meteo（CC BY 4.0）。気温と しつどは 四捨五入して 出しています','https://open-meteo.com/'],
 ['もじの かたち','M PLUS Rounded 1c・Zen Kurenaido・DotGothic16（SIL OFL 1.1）'],
 ['単語カードの 絵の もと','Noto Emoji（Apache License 2.0）。小さな ドット絵に かえています'],
 ['発音記号の もと','CMU Pronouncing Dictionary（© Carnegie Mellon University）'],
 ['人の 声と 聞き取り','Microsoft Azure AI Speech、Speech SDK（MIT）'],
 ['水晶の 声の しくみ','Pocket TTS（Kyutai、CC BY 4.0）、pocket-tts-js（MIT）、ONNX Runtime（MIT）']];
function CRED1226(b){
 var s=sSec('クレジット');s.id='cred1226';
 var op=el('button','btn sub','クレジットを 見る'),bx=el('div','airp');op.type='button';op.setAttribute('aria-expanded','false');bx.hidden=true;
 function link(t,u){var a=el('a','crln',t);a.href=u;a.target='_blank';a.rel='noopener noreferrer';return a}
 CRED1226_LIST.forEach(function(x){var r=el('div','crrow');r.appendChild(el('div','tt',x[0]));r.appendChild(el('div','dd2',x[1]));if(x[2])r.appendChild(link('Open-Meteo.com をひらく',x[2]));bx.appendChild(r)});
 bx.appendChild(link('ライセンスの 全文（英語）',(/\/tour\/[^\/]+\/(index\.html)?$/.test(location.pathname)?'../../':'../')+'licenses.txt'));
 var cl=el('button','btn sub','とじる');cl.type='button';bx.appendChild(cl);
 op.addEventListener('click',function(){bx.hidden=false;op.hidden=true;op.setAttribute('aria-expanded','true')});
 cl.addEventListener('click',function(){bx.hidden=true;op.hidden=false;op.setAttribute('aria-expanded','false');op.focus()});
 s.appendChild(op);s.appendChild(bx);b.appendChild(s)}
