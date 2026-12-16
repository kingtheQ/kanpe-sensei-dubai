/* ============================================================
   場所×時間帯 と 台詞の時間帯バリエーション(タスク117)。全ハブ・全場面共通。trip.js と同じ場所(全 tour ページ)に入る。
   時間帯は4つ: m=朝(5〜10時) / d=昼(11〜16時) / e=夕(17〜20時) / n=夜(21〜4時)。「いまの現地の時」は既存の TRIP.hourNow(tz) で判定する(時刻の進み方は変えない)。
   背景は昼版・夜版の2版: 朝・昼=昼版、夕・夜=夜版(isDay)。
   チェックモード(?check=1)では、CHECK パネルから時間帯を選べる(force)。選んだ時間帯は専用の記録(chk1:)にだけ置く。通常のセーブには何も書かない。
   データ(場所×時間帯の表・台詞の差しかえ)は tod_data.py から build.py が入れる(place の tbl / hubEnBy、台詞の tod)。表にない場所・台詞は現行のまま。
   ============================================================ */
var TOD=(function(){
 var TZ='__TZ__',SL=['m','d','e','n'],force=null,KEY='kanpe-tod-v1';
 function ok(s){return SL.indexOf(s)>=0}
 try{if(window.__CHK){var f=localStorage.getItem(KEY);if(ok(f))force=f}}catch(e){}
 try{if(window.__CHK&&ok(window.__TODFORCE))force=window.__TODFORCE}catch(e){}
 function slotOf(h){h=+h;if(h>=5&&h<=10)return'm';if(h>=11&&h<=16)return'd';if(h>=17&&h<=20)return'e';return'n'}
 /* いまの現地の時。チェックモードは旅の骨組みを動かさないので、場所に物語の時刻(TRIP.HOUR)があればそれ、なければ現地の本当の時計(hourNow) */
 function hour(){
  try{if(window.__CHK&&TRIP.hourAt){var id=null;try{id=G.at}catch(e){}var h=id?TRIP.hourAt(null,id):null;if(h!=null)return h}}catch(e){}
  return TRIP.hourNow(TZ)}
 var C={at:null,t:0,s:null};   /* 絵は毎フレーム isDay() を聞く: 同じ場所なら1秒だけ前の答えを使う(時刻計算を毎フレームしない) */
 function now(){if(force)return force;var at=null;try{at=G.at}catch(e){}var t=Date.now();if(C.s&&C.at===at&&t-C.t<1000)return C.s;C.s=slotOf(hour());C.at=at;C.t=t;return C.s}
 /* 夜の色づけ(夕・夜)。場面(崖のミニゲーム cliff.js)と都市の地図(onemap.js・地図の夜と天気(2026-12-13))で同じ色を使う。朝・昼はなし */
 var TINT={e:'rgba(60,30,70,.22)',n:'rgba(8,18,56,.45)'};
 return {
  SL:SL,TZ:TZ,slotOf:slotOf,hour:hour,now:now,TINT:TINT,
  isDay:function(){var s=now();return s==='m'||s==='d'},
  forced:function(){return force},
  /* チェックモード用: 時間帯を選ぶ(null=自動) */
  set:function(s){if(!window.__CHK)return;force=ok(s)?s:null;try{if(force)localStorage.setItem(KEY,force);else localStorage.removeItem(KEY)}catch(e){}},
  /* ハブの選択肢(key)を、いまの時間帯の行き先の場面 id にする。表がない場所・時間帯は key のまま(現行どおり) */
  res:function(pl,key){var t=pl&&pl.tbl&&pl.tbl[key],v=t&&t[now()];
   /* 2026-12-16(アテネ増量): 表の値が配列なら、その中でいちばん見ていない場面(同数なら先頭)。1回目は今までの場面のまま。値が文字列の場所は何も変わらない */
   if(v&&typeof v==='object'&&v.length){var sn={};try{sn=(typeof save!=='undefined'&&save&&save.seen)||{}}catch(e){}var b=v[0],bn=sn[b]||0;for(var i=1;i<v.length;i++){var c=sn[v[i]]||0;if(c<bn){b=v[i];bn=c}}return b}
   return v||key},
  /* ハブの案内の英文(時間帯の言い替えがあれば) */
  hubEn:function(pl){var b=pl&&pl.hubEnBy,v=b&&b[now()];return v||(pl&&pl.hubEn)},
  /* 会話の1番(T)に、いまの時間帯の台詞を当てる。tod がない番は何もしない */
  turn:function(T){var s=now(),a=T.todN&&T.todN[s],b=T.todY&&T.todY[s];
   if(a){T.npc=a.n;T.npcJp=a.jp}
   if(b){T.cue=b.y;T.cueJp=b.jp}},
  /* 聞くだけの場面(hearScene)の台詞・入りの1行: o.tod[時間帯] の項目で上書きした写しを返す */
  line:function(o){var t=o&&o.tod&&o.tod[now()];if(!t)return o;var r={},k;for(k in o)r[k]=o[k];for(k in t)r[k]=t[k];return r}
 }
})();
