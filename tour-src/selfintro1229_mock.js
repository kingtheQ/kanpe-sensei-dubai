/* ===== 自己紹介の「英語にする役」の作り物(試作とテストだけ。本編のページには入れない) =====
   本物はAIに頼む予定の所(SELFI.tr)を、決まった言い方をさがす表で置きかえたもの。AIではない。外へは何も送らない。
   受けとる物 = 話した日本語(名前は、スマホの中で NAME に置きかえたあと) / 返す物 = {l:[{e:英文,j:もとの日本語}], left:[英語にできなかった所]}
   本物との違い: 表に無い言い方は英語にできない(left に出す)。本物のAIは表が要らないかわりに、まちがえることがある。 */
(function(){
 if(!window.SELFI)return;
 function tab(s){var o={};s.split(',').forEach(function(x){var a=x.split('=');a[0].split('|').forEach(function(k){o[k.trim()]=a[1].trim()})});return o}
 var N=tab('音楽=music,映画=movies,アニメ=anime,漫画|マンガ|まんが=manga,本|読書=books,小説=novels,ゲーム=games,写真=photos,絵=pictures,旅行|旅=traveling,料理|お料理=cooking,散歩|お散歩|さんぽ=walking,温泉=hot springs,サウナ=saunas,海=the sea,山=the mountains,自然=nature,花|お花=flowers,植物=plants,犬|いぬ|イヌ|ワンちゃん=dogs,猫|ねこ|ネコ=cats,動物=animals,鳥=birds,'
  +'コーヒー|珈琲=coffee,お茶|紅茶|緑茶=tea,ラーメン=ramen,お寿司|寿司|すし=sushi,カレー=curry,お肉|肉|焼肉=meat,魚|お魚=fish,野菜=vegetables,果物|フルーツ=fruit,甘いもの|甘い物|スイーツ|お菓子=sweets,チョコレート|チョコ=chocolate,ケーキ=cake,パン=bread,うどん=udon,そば|蕎麦=soba,ごはん|ご飯=rice,納豆=natto,'
  +'スポーツ=sports,サッカー=soccer,野球=baseball,テニス=tennis,バスケットボール|バスケ=basketball,ゴルフ=golf,水泳=swimming,ランニング|ジョギング|マラソン=running,筋トレ=working out,ヨガ=yoga,釣り=fishing,キャンプ=camping,登山|山登り|ハイキング=hiking,サイクリング=cycling,スキー=skiing,ドライブ=driving,バイク=motorcycles,車=cars,電車|鉄道=trains,飛行機=airplanes,空港=airports,'
  +'ダンス|踊り=dancing,歌=songs,カラオケ=karaoke,ピアノ=the piano,ギター=the guitar,ドラム=the drums,買い物|ショッピング=shopping,ガーデニング|庭いじり=gardening,編み物=knitting,手芸=crafts,ものづくり|物作り=making things,プログラミング=coding,アプリ作り|アプリ開発=making apps,アプリ=apps,歴史=history,科学=science,宇宙=space,星|星空=the stars,お祭り|祭り=festivals,美術館=museums,カフェ巡り|カフェめぐり|カフェ=cafes,お笑い=comedy,投資|株=investing,動画=videos,ドラマ=TV dramas,洋服|服|ファッション=fashion,'
  +'空=the sky,雪=snow,夏=summer,冬=winter,春=spring,秋=fall,朝=mornings,夜=nights,日本=Japan,人=people,家族=my family,友達=my friends,ひとり|一人の時間=quiet time,昼寝=naps,お風呂=long baths,脳=the brain,健康=healthy living,サプリ|サプリメント=supplements,世界=the world');
 var P=tab('日本=Japan,アメリカ=America,イギリス=England,フランス=France,イタリア=Italy,スペイン=Spain,ドイツ=Germany,スイス=Switzerland,ギリシャ=Greece,ポルトガル=Portugal,フィンランド=Finland,オーストラリア=Australia,カナダ=Canada,ブラジル=Brazil,ペルー=Peru,韓国=Korea,中国=China,台湾=Taiwan,タイ=Thailand,ベトナム=Vietnam,インド=India,エジプト=Egypt,トルコ=Turkey,ケニア=Kenya,ハワイ=Hawaii,グアム=Guam,ドバイ=Dubai,ドーハ=Doha,ロンドン=London,パリ=Paris,ローマ=Rome,ニューヨーク=New York,シンガポール=Singapore,バンコク=Bangkok,シドニー=Sydney,アフリカ=Africa,ヨーロッパ=Europe,海外|外国=another country');
 var JP={};SELFI.D().places.forEach(function(p){if(p.nm)p.w.split('|').concat(p.j).forEach(function(k){JP[k]=p.nm})});
 '横浜=Yokohama,名古屋=Nagoya,札幌=Sapporo,神戸=Kobe,仙台=Sendai,金沢=Kanazawa,博多=Hakata'.split(',').forEach(function(x){x=x.split('=');JP[x[0]]=x[1]});
 var V=tab('見る|観る|みる=watching,聴く|聞く|きく=listening to,読む|よむ=reading,食べる|たべる=eating,飲む|のむ=drinking,作る|つくる=making,撮る|とる=taking,弾く|ひく=playing,やる|する=playing,描く|かく=drawing,歌う|うたう=singing,育てる=growing,集める=collecting,書く=writing'),
  G=tab('歌う|うたう|歌=singing,走る=running,歩く=walking,泳ぐ=swimming,食べる=eating,寝る=sleeping,話す|しゃべる|おしゃべりする=talking,作る=making things,旅する|旅をする|旅行する|旅行に行く=traveling,料理する|料理をする=cooking,踊る=dancing,笑う=laughing,考える=thinking,勉強する=studying,出かける=going out'),
  H=tab('飲=drink,食べ=eat,見=watch,観=watch,聴=listen to,聞=listen to,読=read,作=make,撮=take,弾=play'),
  T=tab('毎日=every day,毎朝=every morning,朝は|朝に=every morning,毎晩=every night,夜は=at night,週末は|週末に|週末=on weekends,休みの日は|休みの日に|休日は=on my days off,よく=a lot'),
  J=tab('会社員|サラリーマン|会社で働|会社に勤め=I work for a company.,お店で働|店で働|店員=I work in a shop.,先生|教師=I\'m a teacher.,看護師=I\'m a nurse.,介護=I take care of people.,エンジニア|プログラマー=I\'m an engineer.,大学生=I\'m a college student.,高校生=I\'m a high school student.,学生=I\'m a student.,主婦|主夫|家事=I take care of my home.,自営業|自分の会社|フリーランス=I have my own business.,農家=I\'m a farmer.,料理人|シェフ=I\'m a cook.,運転手|ドライバー=I\'m a driver.,デザイナー=I\'m a designer.,美容師=I\'m a hairdresser.,公務員=I work for the city.,営業=I work in sales.,事務=I work in an office.,パート|アルバイト|バイト=I work part-time.,退職|定年=I\'m retired.'),
  C=tab('明るい=I\'m cheerful.,優しい|やさしい=I\'m kind.,おしゃべり=I\'m talkative.,元気=I\'m full of energy.,人見知り|恥ずかしがり=I\'m a little shy.,のんびり|マイペース=I\'m easygoing.,負けず嫌い=I hate to lose.,好奇心=I\'m very curious.');
 function A(o){return '('+Object.keys(o).sort(function(a,b){return b.length-a.length}).join('|')+')'}
 var W='one,two,three,four,five,six,seven,eight,nine,ten,eleven,twelve,thirteen,fourteen,fifteen,sixteen,seventeen,eighteen,nineteen'.split(','),TEN=',,twenty,thirty,forty,fifty,sixty,seventy,eighty,ninety'.split(','),KN='一二三四五六七八九';
 function num(s){var n;if(/^\d+$/.test(s))n=+s;else{var m=s.match(/^([一二三四五六七八九])?(十)?([一二三四五六七八九])?$/);if(!m)return '';n=m[2]?((m[1]?KN.indexOf(m[1])+1:1)*10+(m[3]?KN.indexOf(m[3])+1:0)):KN.indexOf(m[1])+1}return n<1||n>99?'':n<20?W[n-1]:TEN[Math.floor(n/10)]+(n%10?'-'+W[n%10-1]:'')}
 var X='(?:が|は|も|って)?(とても|とっても|すごく|すごい|本当に|ほんとに|めっちゃ|めちゃくちゃ|一番|大)?',END='(?:なん|な)?(?:です|でした|だ|だよ|よ(?!ろ)|ね|から|ので|けど|し|で|と)*',NN='([0-9]+|[一二三四五六七八九十]+)',IS='(?:います|いるよ|いる|いて|ます|る|て|おり)?'+END;
 function lv(x){return x?'love':'like'}
 function obj(v,n){var e=N[n];return v==='making'&&e==='cooking'||(v==='playing'||v==='making'||v==='reading')&&/ing( |$)/.test(e)?(e==='traveling'?'traveling':e):v==='listening to'&&e==='songs'?'listening to songs':v==='singing'?'singing':v==='taking'&&e!=='photos'?'taking photos':v+' '+e}
 var L=[
  ['(犬|猫|ワンちゃん|わんちゃん)の?(?:名前|なまえ)は([ぁ-んァ-ヶー]{2,8}?)(?=です|だよ|で|と|って|。|、|$)'+END,function(m){var r=SELFI.roma(m[2]);return r?'My '+(m[1]==='猫'?'cat':'dog')+"'s name is "+r.charAt(0).toUpperCase()+r.slice(1)+'.':''}],
  ['(?:私|わたし|僕|ぼく|俺)?(?:の)?(?:名前|なまえ)?は?、?NAME(?:と?(?:言|い)います|と申します|って(?:言|い)います|(?:と|って)呼んで(?:ください|ね)?)?'+END,function(){return "Hello, I'm NAME."}],
  [NN+'(?:歳|才|さい)'+END,function(m){var n=num(m[1]);return n?"I'm "+n+' years old.':''}],
  ['英語(?:は|が)?(?:まだ|あまり|あんまり|少し)?(?:苦手|下手|へた|得意じゃない|得意ではない|話せない|話せません|できない|できません)'+END,function(){return 'My English is not so good.'}],
  ['英語(?:を|が|で)?(?:もっと|自由に|うまく|上手に)?(?:話せる|しゃべれる|喋れる|話す|できる)?(?:ように)?(?:なりたい|話したい|しゃべりたい|喋りたい)'+END,function(){return 'I want to speak English.'}],
  ['英語(?:を|の)?(?:勉強|練習|学|習)(?:中|んで|を?して|って)?'+IS,function(){return "I'm learning English."}],
  ['ゆっくり(?:と)?(?:話して|しゃべって|喋って)(?:ください|ね|くれる|もらえると)?(?:うれしい|嬉しい)?'+END,function(){return 'Please speak slowly.'}],
  ['(?:夢|目標)は、?(?:いつか)?世界(?:を)?(?:一周|旅行)(?:する)?(?:こと)?'+END,function(){return 'My dream is to travel around the world.'}],
  ['世界(?:を)?(?:一周|旅行)(?:する)?(?:の|こと)が(?:夢|目標)'+END,function(){return 'My dream is to travel around the world.'}],
  ['世界(?:を)?一周(?:が|を)?(?:し)?(?:たい)'+END,function(){return 'I want to travel around the world.'}],
  ['世界(?:を)?(?:一周|旅行)(?:の(?:途中|旅))?(?:中|を?して)?'+IS,function(){return "I'm traveling around the world."}],
  ['(?:今回が)?(?:はじめて|初めて)の?(海外旅行|海外|一人旅|ひとり旅|旅行|旅)'+END,function(m){return /一人|ひとり/.test(m[1])?'This is my first trip alone.':/海外/.test(m[1])?'This is my first trip overseas.':'This is my first trip.'}],
  [A(P)+'に(?:は)?(?:行|住|い)ったことがあ(?:ります|る)'+END,function(m){return "I've been to "+P[m[1]]+'.'}],
  ['(?:いつか|将来は?|次は?)?'+A(P)+'(?:に|へ|を)(?:も)?(?:行って?み?|行き|旅し|旅行し|住み|住んでみ)たい'+END,function(m){return 'I want to '+(/住/.test(m[0])?'live in ':'go to ')+P[m[1]]+'.'}],
  ['(?:今は?|いまは?|ずっと)?'+A(JP)+'(?:都|府|県|市)?(?:の(?:田舎|いなか|町|街|ほう|方))?(?:に|で)?(?:住んで|住み|住んどる|暮らして)'+IS,function(m){return 'I live in '+JP[m[1]]+'.'}],
  ['(海|山|川|駅|空港)の(?:近く|そば)に(?:住んで|暮らして)'+IS,function(m){return 'I live near the '+{'海':'sea','山':'mountains','川':'river','駅':'station','空港':'airport'}[m[1]]+'.'}],
  ['(?:田舎|いなか)に(?:住んで|暮らして)'+IS,function(){return 'I live in the countryside.'}],
  ['(?:日本人|日本(?:の)?出身|日本から(?:来|き)(?:ました|た))'+END,function(){return "I'm from Japan."}],
  ['(?:出身は|生まれは|地元は|実家は)?'+A(JP)+'(?:都|府|県|市)?(?:の)?(?:出身|生まれ|から(?:来|き)(?:ました|た))'+END,function(m){return "I'm from "+JP[m[1]]+', Japan.'}],
  ['(?:出身は|生まれは|地元は|実家は)'+A(JP)+'(?:都|府|県|市)?'+END,function(m){return "I'm from "+JP[m[1]]+', Japan.'}],
  ['(?:一人|ひとり|1人)(?:暮らし|で(?:住んで|暮らして))'+IS,function(){return 'I live alone.'}],
  ['(妻|奥さん|嫁|夫|旦那|主人|彼女|彼氏|パートナー|両親|家族|娘|息子)(?:さん)?と?(?:二人|2人|ふたり|一緒に|いっしょに)?(?:で)?(?:暮らし|住んで)(?:て)?'+IS,function(m){return 'I live with my '+({'妻':'wife','奥さん':'wife','嫁':'wife','夫':'husband','旦那':'husband','主人':'husband','彼女':'girlfriend','彼氏':'boyfriend','パートナー':'partner','両親':'parents','家族':'family','娘':'daughter','息子':'son'})[m[1]]+'.'}],
  ['(娘|息子|子ども|子供|こども|孫|兄|姉|弟|妹|兄弟)が'+NN+'?(?:人)?(?:います|いる|いて)'+END,function(m){var n=m[2]&&num(m[2]),e={'娘':'daughter','息子':'son','孫':'grandchild','兄':'big brother','姉':'big sister','弟':'little brother','妹':'little sister','兄弟':'brother'}[m[1]]||'child',s=e==='child'?'children':e==='grandchild'?'grandchildren':e+'s';return 'I have '+(n&&n!=='one'?n+' '+s:e==='child'&&!n?'children':'a '+e)+'.'}],
  ['結婚して'+IS,function(){return "I'm married."}],
  ['(?:(犬|いぬ|イヌ|ワンちゃん|わんちゃん|猫|ねこ|ネコ)(?:を|が|は|と)?)?(?:家に)?'+NN+'(?:匹|頭|ひき)(?:の(犬|猫|ワンちゃん))?(?:を|が|と)?(?:飼って|います|いる|いて|一緒に|暮らし|住んで)'+IS,function(m){var c=m[1]||m[3],n=num(m[2]),e=/猫|ねこ|ネコ/.test(c||'')?'cat':'dog';return !c?'':n==='one'?'I have a '+e+'.':'I have '+n+' '+e+'s.'}],
  ['(犬|いぬ|イヌ|ワンちゃん|わんちゃん|猫|ねこ|ネコ)(?:と一緒に|と)(?:住んで|暮らして)'+IS,function(m){return 'I live with my '+(/猫|ねこ|ネコ/.test(m[1])?'cat':'dog')+'.'}],
  ['(犬|いぬ|イヌ|ワンちゃん|わんちゃん|猫|ねこ|ネコ|鳥|うさぎ|ハムスター)(?:を|が|も)?(?:一匹|1匹)?(?:飼って|います|いるよ|いる|いて)'+IS,function(m){return 'I have a '+(/猫|ねこ|ネコ/.test(m[1])?'cat':m[1]==='鳥'?'bird':m[1]==='うさぎ'?'rabbit':m[1]==='ハムスター'?'hamster':'dog')+'.'}],
  ['(?:'+A(T).slice(1,-1)+')?、?犬の散歩(?:を|に)?(?:して|します|する|行きます|行って|行く)'+IS,function(m){var t=Object.keys(T).filter(function(k){return m[0].indexOf(k)===0})[0];return 'I walk my dog '+(t?T[t]:'every day')+'.'}],
  ['(?:SNS|動画|インスタグラム|インスタ|YouTube|ユーチューブ)(?:の|を)?(?:制作|投稿|作成|発信|運用)?(?:の|を)?(?:仕事|作る仕事|お仕事)(?:を)?(?:して|する)?'+IS,function(){return 'I make videos for work.'}],
  ['(?:YouTube|ユーチューブ|インスタグラム|インスタ|TikTok)(?:を|も)(?:やって|して|始め)(?:ました)?'+IS,function(m){return 'I share videos online.'}],
  ['(?:仕事|職業)?は?'+A(J)+'(?:の(?:仕事|お仕事))?(?:を|に)?(?:して|やって|いて|い)?(?:しました)?'+IS,function(m){return J[m[1]]}],
  [NN+'年(?:間|ぐらい|くらい|ほど)?(?:働いて|勤めて|続けて)'+IS,function(m){var n=num(m[1]);return n?"I've worked there for "+n+' year'+(n==='one'?'':'s')+'.':''}],
  [A(N)+'(?:関係|関連)?の(?:仕事|お仕事)(?:を)?(?:して)?'+IS,function(m){return 'I work with '+N[m[1]]+'.'}],
  ['(?:自分で|自分の)?'+A(N)+'を(?:作って|つくって)'+IS,function(m){return 'I make '+N[m[1]]+'.'}],
  ['(?:趣味は|好きなことは)?'+A(N)+'を'+A(V)+'(?:の|こと)(?:が|も|は)'+'(とても|すごく|本当に|めっちゃ|一番|大)?(?:好き)'+END,function(m){return 'I '+lv(m[3])+' '+obj(V[m[2]],m[1])+'.'}],
  ['(?:趣味は|好きなことは|特技は)'+A(N)+'を'+A(V)+'こと'+END,function(m){return 'I like '+obj(V[m[2]],m[1])+'.'}],
  ['(?:いろんな|世界の|世界中の|知らない|新しい|色んな)?人と(?:話す|しゃべる|会う|出会う)(?:の|こと)(?:が|も)(とても|すごく|本当に|大)?好き'+END,function(m){return 'I '+lv(m[1])+' talking with people.'}],
  ['(?:趣味は|好きなことは)?'+A(G)+'(?:の|こと)(?:が|も)?(とても|すごく|本当に|めっちゃ|一番|大)?(?:好き)?'+END,function(m){return 'I '+lv(m[2])+' '+G[m[1]]+'.'}],
  ['(?:趣味は|好きなことは|好きなものは|好きな食べ物は)、?'+A(N)+'(?:と|や|、)'+A(N)+END,function(m){return 'I love '+N[m[1]]+' and '+N[m[2]]+'.'}],
  ['(?:趣味は|趣味が|好きなことは|好きなものは|好きな食べ物は)、?'+A(N)+(''+END),function(m){return 'I love '+N[m[1]]+'.'}],
  [A(N)+'(?:と|や)'+A(N)+X+'好き'+END,function(m){return 'I '+lv(m[3])+' '+N[m[1]]+' and '+N[m[2]]+'.'}],
  [A(N)+'(?:が|は)?(?:あまり)?(?:好きじゃない|好きではない|好きではありません|苦手|嫌い)'+END,function(m){return "I don't like "+N[m[1]]+'.'}],
  [A(N)+X+'好き'+END,function(m){return 'I '+lv(m[2])+' '+N[m[1]]+'.'}],
  [A(N)+'(?:が|は)?(?:とても|けっこう)?(?:得意|上手|できます|できる)'+END,function(m){return "I'm good at "+(/^(piano|the (piano|guitar|drums)|soccer|baseball|tennis|basketball|golf|games|sports)$/.test(N[m[1]])?'playing ':'')+N[m[1]]+'.'}],
  ['(?:'+A(T).slice(1,-1)+')、?'+A(N)+'(?:を|に|も)?'+A(H)+'(?:んで|んだり|ます|べて|て|って|いて|る|べる|む|く|ります|みます|きます)'+IS,function(m){var t=Object.keys(T).filter(function(k){return m[0].indexOf(k)===0})[0];return 'I '+H[m[2]]+' '+N[m[1]]+' '+T[t]+'.'}],
  ['(?:'+A(T).slice(1,-1)+')、?(カフェ|海|山|温泉|美術館|サウナ|キャンプ|釣り|買い物)(?:に|へ)(?:行きます|行く|行って)'+IS,function(m){var t=Object.keys(T).filter(function(k){return m[0].indexOf(k)===0})[0],n=N[m[1]];return 'I go '+(/ing$/.test(n)?'':'to ')+n+' '+T[t]+'.'}],
  ['(?:'+A(T).slice(1,-1)+')、?(?:散歩|お散歩)(?:を)?(?:して|します|する|に行)'+IS,function(m){var t=Object.keys(T).filter(function(k){return m[0].indexOf(k)===0})[0];return 'I take a walk '+T[t]+'.'}],
  ['(?:いつか|おいしい|本場の)?'+A(N)+'(?:を|が)(食べ|飲み|見|作り|弾き|撮り)(?:て?み)?たい'+END,function(m){return 'I want to '+{'食べ':'eat','飲み':'drink','見':'see','作り':'make','弾き':'play','撮り':'take'}[m[2]]+' '+N[m[1]]+'.'}],
  ['(?:世界(?:中|の人)?(?:と|に|の)?|たくさん|いろんな国の)*(?:友達|友だち|ともだち)(?:を|が)?(?:たくさん|いっぱい)?(?:作りたい|つくりたい|ほしい|欲しい|増やしたい)'+END,function(){return 'I want to make new friends.'}],
  ['(?:いろんな|世界中の|世界の|いろいろな|新しい|たくさんの)人(?:と|に)(?:話し|会い|出会い|知り合い)たい'+END,function(){return 'I want to meet many people.'}],
  ['(?:今|いま)?(?:は)?(?:旅行中|旅の途中|旅をして|旅行して)'+IS,function(){return "I'm on a long trip."}],
  [A(C)+'(?:な)?(?:が強い)?(?:性格|人|タイプ)?'+END,function(m){return C[m[1]]}],
  ['(?:ぜひ)?(?:友達|友だち|ともだち)に(?:なろう|なりましょう|なってください|なってね|なりたい)'+END+'|仲良くして(?:ください|ね)?',function(){return "Let's be friends."}],
  ['(?:どうぞ|これから)?(?:よろしく|宜しく)(?:お願い|おねがい)?(?:します|いたします|ね)?|(?:はじめまして|初めまして)|会えて(?:とても)?(?:嬉しい|うれしい)'+END,function(){return 'Nice to meet you.'}]
 ].map(function(p){return {re:new RegExp(p[0],'g'),f:p[1]}});
 var SKIP=/こんにちは|こんばんは|おはようございます|ハロー|自己紹介(?:を)?(?:します|する)?|えっと|えーと|ええと|えー|あのー?|うーん|まあ|それから|それと|そして|あとは?|ちなみに|特に|なんか|みたいな|今は|実は|趣味は|仕事は|私は|僕は|俺は|わたしは|ぼくは/g;
 function tr(t0){var t=String(t0).replace(/\s+/g,'').replace(/[０-９]/g,function(c){return String.fromCharCode(c.charCodeAt(0)-65248)}).replace(/えっと|えーっと|えーと|ええと|うーんと|うーん/g,''),used=[],S=[];
  L.forEach(function(p){var m;p.re.lastIndex=0;while(m=p.re.exec(t)){if(!m[0].length){p.re.lastIndex++;continue}var a=m.index,b=a+m[0].length;if(used.some(function(u){return a<u[1]&&b>u[0]})){p.re.lastIndex=a+1;continue}
    var e=p.f(m);if(!e){p.re.lastIndex=a+1;continue}used.push([a,b]);S.push({a:a,e:e,j:m[0].replace(/^(?!はじめ)[、。はがをも]+|[、。]+$/g,'')})}});
  S.sort(function(x,y){return x.a-y.a});used.sort(function(x,y){return x[0]-y[0]});
  var left='',i=0;used.forEach(function(u){left+=t.slice(i,u[0])+'。';i=u[1]});left+=t.slice(i);
  left=left.replace(SKIP,'。').split(/[。、.!?！？]+/).map(function(s){return s.replace(/^(?:です|ます|が|は|を|に|で|と|も|の|ね|よ|し|から|ので|けど|って|て|な)+|(?:です|ます|が|は|を|に|と|も|の|ね|よ)+$/g,'')}).filter(function(s){return s.length>2});
  return {l:S.map(function(x){return {e:x.e,j:x.j}}),left:left}}
 window.SFMOCK=tr;
 SELFI.tr=function(t,cb){window.__trn=(window.__trn||0)+1;window.__trt=t;setTimeout(function(){cb(tr(t))},window.__trms==null?1100:window.__trms)};
})();
