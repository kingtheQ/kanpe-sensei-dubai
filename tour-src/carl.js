/* ===== カールおじさんの突然登場(タスク167・2026-12-10 キング決定) =====
   ・2026-12-16(キング決定): 流れの組み替え。「先生の声と自分の声を重ねて聞く」(重ね聞き)は、うまく聞こえず効果がなさそうなのでやめた。新しい流れ:
     ① 登場のセリフは1吹き出しだけ(挨拶＋お願い。CARL.meet1 / greetNamed＋ask) → ② ▶選択肢 → ③ 手紙の文を発音する(先生の一言→お手本→録音。重ね聞き・もう一度のボタンはなし。MTH.rec209.noOv)
     → ④ カールの小話(お礼＋会話)。小話が始まるとき、読んだ声(ビフォー・CARL_RUN.take)と手紙の文を CRYS.letterBegin へ渡し、裏で自分の声のネイティブ発音(アフター)を作る(crystal.js の「(6) 手紙の声の水晶玉」)
     → ⑤ カールと別れたあと、できたらどの場面でもルルが光る(SPK.lit)→ ⑥ 場面が切りかわって地図に落ち着いたら、ルル「水晶玉、光ってる！」→ ⑦ ▶声の水晶玉をきく／▶水晶玉をしまう → ⑧「きく」でビフォー→アフターを続けて鳴らす。
     水晶玉のない人(もらっていない・作れていない・16さい未満)は、③のあと小話で終わる(声づくりは何も起きない)。作れなかったときは何も言わず捨てて、次のカールのときにまた作る。
   ・タスク183: 「場面を進めた数」(carl_count.js の sc)でも現れる(失敗が少ない人にも。どちらか一方が目安に届けば次の移動で)。無声モードは従来どおり来ない。
   ・旧「ルル5回で合宿」(ヘルプを使い切ると強化合宿)の代わり。裏で数えた「ルルに発音させた回数」(carl_count.js)が目安(1回目5・以後4〜6)に届くと、
     次の「場所の移動」(地図で別の場所へ歩いたとき。onNode の歩きのあと)で、ドラクエの敵のように画面が切り替わってカールが現れる。
   ・登場のたびに同じテーマ(carl_theme.js の1か所)。老眼で読めないものを「読んでくれんか」と差し出す。
     ▶ 読む → タスク161の練習(文→単語→文＋ビフォーアフター・先生ルル・口の形)をそのまま使い、読む文だけ差しかえる(MTH.sent / MTH.words)。新しい練習の仕組みは作らない。
     ▶ あとで → 罰なし。行こうとしていた場所へそのまま入る。数えた回数はそのままなので、後の移動でまた来る。
   ・名前: はじめは「おじいさん」。読んであげた3回目の会話で本人が名乗り、以後「カール」。手紙はタスク246から都市ごとに1通(全17通・下の CARL.letters)。
   ・この画面に出す言葉: カールの台詞と選択肢は英語(場面の台詞・選択肢を英語だけにする決まり)。話し手の札だけ日本語(既存の場面の札と同じ)。数・点数は出さない。
   ・タスク206: カールの声は voice_data.py の CARL(年配男性の Azure の声)。以前は表に行が無く端末の読み上げに落ちていた。
   ・タスク206: 背景は黒でなく、練習の画面と同じ場所(黒板の教室の絵)。「読む」を選ぶと、カールが手紙を渡し、先生ルルがその場に出てきて「一緒に読もう」と言う → 同じ背景のまま練習へ。
   ・この画面は tour/(161の練習の部品があるページ)だけで起きる。チェックモードの点検パネルから直接呼べる(carlTest)。 */
var CARL={
 dir:'assets/art/carl/',
 img:{base:'carl-base.png',offer:'carl-offer.png',smile:'carl-smile.png',surprise:'carl-surprise.png',dazed:'carl-dazed.png'},
 who:{anon:'おじいさん',named:'カール'},
 rate:.85,pitch:.7,          /* カールの声: 声そのものは voice_data.py の CARL(Azure)。rate=速さ。pitch は Azure が使えず端末の読み上げに落ちたときだけ効く */
 gapMs:700,                  /* 台詞を言い終えてから次の台詞までの間(タップで早送り) */
 choice:{read:"Sure! I'll read it.",later:'Sorry, maybe later.'},
 later:[['base','Oh, all right. Maybe next time.']],
 /* タスク206: 橋渡し(「読む」のあと)。カールが手紙を渡す → ルルがその場に出てきて「一緒に読もう」。{sp:'lulu'}=ルルの台詞(札は「ルル」・ルルの声) */
 bridge:[['offer','Thank you! Here you are.'],['offer','Let\'s read it together!',{sp:'lulu'}]],   /* タスク209: {sp:'lulu'}=「今の先生」の台詞(札・声・絵は mthTeacher()。未選択=ルル・先生チェンジ後=その先生) */
 luWho:'ルル',
 /* 台詞 = [顔, 英語, {name:1 = この台詞から名前の札にかわる}] */
 /* ===== タスク246(キング 2026-12-15「カールの手紙を全文違うものに」): 手紙は都市ごとに1通ずつ・全16通・全文ちがう =====
    ・カールが1つの都市で出るのは1回まで(タスク210 の CARLC.city=1。都市が変わると数え直す)。都市は旅でいまいる空港(TRIP.here)。
      旅で2回いる都市: 羽田(行きの出発の日と帰りの28日目)・ドーハ(oneworld 券だけ。羽田→ドーハ→ナイロビ→ドーハ)
      → 手紙は 14都市＋羽田の帰り＋ドーハの2回目 = 17通(CARL.letters のキー。HND=羽田の行き・HND_RET=羽田の帰り・DOH_2=ドーハの2回目)。1周目に同じ手紙は二度出ない。
    ・手紙の種類を変える: 孫の手紙(毎回お話に起承転結)・この国の豆知識・持ち物リスト・穴場のメモ・奥さんとの旅の思い出のノート・レシピ・旅のコツ・昔助けた旅人からのはがき・やることリスト。
      買い物リストの品を変えただけの紙はもう無い(旧の9枚＝孫の手紙・航空券・ホテルのメモ・買い物リスト…は全部やめた)。
    ・難しさは今と同じ: 4〜5文・1文12語まで・短い文・発音しやすい日常の言葉。難しい固有名詞・珍しい単語は使わない(都市の名前も紙には書かない)。
      豆知識・コツは確かめられる一般的なことだけ(数字・店の名前・個人名は書かない。公開物)。
    ・カールの人物像は「読んでくれてありがとう」のあとの短い会話(CARL.chat。読んであげた回数ごと)で少しずつ分かる:
      旅好き → 若いころ船で世界中の港を回った → 奥さんと40年旅した → 奥さんの手帳を持って思い出の場所をめぐっている → 若い人に旅のコツを渡す人生の先輩。
    ・名前: はじめは「おじいさん」。読んであげた3回目(CARL.nameAt=2)の会話で本人が名乗り、以後「カール」(会うときの挨拶も「It's me, Carl.」に)。紙の中にも名前は書かない。
    ・look = 紙の左上の札 [絵, 英語の見出し](実物の紙に印刷してある見出し。読む文ではない)。item = 紙の見た目(carl.css の lt-*)。ja = 点検パネルと報告の題名(画面には出さない) */
 /* ===== 2026-12-23(キング「手紙の種類自体を国ごとに変える(お願い、近況、相談、礼状など)」): 17通の種類(genre)をぜんぶ別にした =====
    前は孫の手紙が4通・奥さんの手帳が3通・豆知識が2通で、種類の回し使いがあった。文は前からぜんぶ違う(タスク246)。
    いまの種類: 贈り物の知らせ・持ち物リスト・豆知識カード・思い出の手帳・近況報告・レシピ・お願い(娘)・旅のコツ・招待状(船の仲間)・穴場メモ・やることリスト・
    ラブレター(奥さん)・相談(孫)・礼状・作法の案内・ちらし・おかえりの手紙。紙の見出し(look)も17通ぜんぶ別。恒常テスト tests/test_task246.py の K・G */
 nameAt:2,
 order:['HND','NBO','DOH','RVN','ATH','FCO','ZRH','FRA','LON','LIS','JFK','HNL','SYD','SIN','BKK','HND_RET','DOH_2'],   /* スター券の旅の順＋最後に DOH_2(oneworld 券はドーハに2回いる: 羽田→ドーハ→ナイロビ→ドーハ) */
 visits:{HND:['HND','HND_RET'],DOH:['DOH','DOH_2']},   /* 1つの旅で2回いる都市: その都市に着いた回数で手紙を変える(羽田は出発の都市なので1回目=行き) */
 pages:{doha:'DOH',rovaniemi:'RVN',athens:'ATH',rome:'FCO',zurich:'ZRH',frankfurt:'FRA',london:'LON',lisbon:'LIS',newyork:'JFK',honolulu:'HNL',sydney:'SYD',singapore:'SIN',bangkok:'BKK'},   /* 旅の外・点検モードはページの都市(tour/ は羽田の行き・帰り・ナイロビを MODE で分ける) */
 letters:{
  HND:{genre:'贈り物の知らせ',item:'letter',look:['🎁','A LITTLE GIFT'],ja:'孫からの贈り物の知らせ　紙ひこうき',
   have:'A letter from my grandson came today.',
   paper:['Dear Grandpa, are you in Japan now?','I put a little gift in your bag.','It is a paper plane I made.','Now it can fly around the world with you!','Love, your grandson.'],
   thanks:[['surprise','A paper plane in my bag? Let me look...'],['smile','Here it is! Now it can fly around the world with me. Thank you!']]},
  NBO:{genre:'持ち物リスト',item:'list',look:['🎒','PACKING LIST'],ja:'サファリの持ち物リスト',
   have:'This is my bag list for the safari.',
   paper:['My safari bag list.','A hat and a pair of sunglasses.','A big bottle of water.','A warm jacket for the early morning.','And do not forget the camera!'],
   thanks:[['dazed','A warm jacket? But it is so hot here!'],['smile','Ah, the early morning is cold on a safari. Hat, water, jacket, and camera. Thank you!']]},
  DOH:{genre:'豆知識カード',item:'card',look:['💡','FUN FACTS'],ja:'この国の豆知識（砂漠と三方の海）',
   have:'A man at the hotel gave me this card.',
   paper:['Fun facts about this country.','It is very hot here in summer.','Most of the land is desert.','But the sea is on three sides.','Visit the old market at night. It is busy and fun.'],
   thanks:[['smile','Desert on the land, and the sea on three sides. How interesting!'],['smile','Then I will visit the old market tonight. Thank you!']]},
  RVN:{genre:'思い出の手帳',item:'note',look:['📔','MY OLD NOTEBOOK'],ja:'奥さんとの思い出の手帳　雪の夜の緑の光',
   have:'This is my old notebook. The writing is so small.',
   paper:['A winter trip, long ago.','We waited in the snow for hours.','Then green lights danced in the sky.','My wife cried. It was so beautiful.','I never want to forget this night.'],
   thanks:[['smile','Green lights in the sky... Yes, I remember now.'],['smile','That night in the snow with my wife. Thank you for bringing it back to me.']]},
  ATH:{genre:'近況報告',item:'letter',look:['📰','NEWS FROM HOME'],ja:'孫の近況報告　学芸会の木の役',
   have:'My grandson sent me a letter here.',
   paper:['Dear Grandpa, I was in the school play.','I was a tree, with no words to say.','But my leaves fell off on the stage!','Everyone laughed, and then they clapped for me.','Your little tree, your grandson.'],
   thanks:[['dazed','His leaves fell off on the stage? Oh no!'],['smile','But everyone clapped for him. What a brave little tree! Thank you!']]},
  FCO:{genre:'レシピ',item:'resv',look:['🍝','RECIPE'],ja:'友だちのレシピ（トマトのパスタ）',
   have:'An old friend here gave me a recipe.',
   paper:['Easy tomato pasta.','Boil water with a little salt.','Cook the pasta for ten minutes.','Add tomato, oil, and some cheese.','Eat it slowly, with good friends.'],
   thanks:[['smile','Tomato, oil, and cheese. So easy!'],['smile','Ten minutes for the pasta. I will cook it tonight. Thank you!']]},
  ZRH:{genre:'お願い',item:'letter',look:['🙏','A SMALL FAVOR'],ja:'娘からのお願い（子どもたちにチョコレート）',
   have:'My daughter wrote to me. She wants something.',
   paper:['Dear Dad, can you do me a small favor?','Please buy some chocolate for the kids.','They love the kind with nuts.','And please call me when you can.','Your loving daughter.'],
   thanks:[['smile','Chocolate with nuts for the kids. I will buy a big box!'],['smile','And I will call my daughter tonight. Thank you!']]},
  FRA:{genre:'旅のコツ',item:'rx',look:['🧭','TRAVEL TIPS'],ja:'買い物のコツ（日曜日はお休み）',
   have:'This paper is about shopping here.',
   paper:['Shopping tips for this country.','Most shops are closed on Sunday.','So buy your food on Saturday.','Bring your own shopping bag.','Return empty bottles to get some money back.'],
   thanks:[['dazed','Closed on Sunday? I did not know that!'],['smile','Then I will buy my food on Saturday, and keep my bottles. Thank you!']]},
  LON:{genre:'招待状',item:'post',look:['💌','INVITATION'],ja:'船の仲間からの招待状（川べりのお茶）',
   have:'An old friend from my ship days sent me this card.',
   paper:['Dear old friend, please come to tea at my house.','We can sit by the river and talk.','Bring your old ship photos with you.','My cat will be happy to see you, too.','Your friend from the sea.'],
   thanks:[['surprise','Tea by the river with my old ship friend!'],['smile','I will bring my ship photos, and say hello to the cat. Thank you!']]},
  LIS:{genre:'穴場メモ',item:'memo',look:['📍','SECRET SPOTS'],ja:'穴場メモ（丘の上と黄色い電車）',
   have:'A friend wrote me some secret places.',
   paper:['Secret spots in this city.','Walk up the hill early in the morning.','The view from the top is free.','Ride the old yellow tram before noon.','At night, listen to old songs in a small restaurant.'],
   thanks:[['smile','A free view from the top of the hill!'],['smile','The yellow tram in the morning, and old songs at night. What a plan! Thank you!']]},
  JFK:{genre:'やることリスト',item:'list',look:['✅','TO DO LIST'],ja:'この街でやることリスト（奥さんが書いた）',
   have:'My wife wrote this list a long time ago.',
   paper:['Things to do in this big city.','Walk in the large park in the middle.','Cross the old bridge on foot.','Eat a hot dog from a street cart.','Look up! The buildings touch the sky.'],
   thanks:[['smile','The park, the bridge, and a hot dog!'],['smile','We did all of these together, long ago. I will do them again today. Thank you!']]},
  HNL:{genre:'ラブレター',item:'note',look:['💗','LOVE LETTER'],ja:'奥さんからのラブレター（新婚旅行の浜辺）',
   have:'I keep this old letter in my notebook.',
   paper:['My dear, I am writing this on the beach.','We have very little, but I am so happy.','Rice and fish every day is the best food.','Let us come back here when we are old.','With all my love.'],
   thanks:[['smile','She wrote this on the beach... And now I am old, and I came back.'],['smile','Rice and fish every day, with all her love. Thank you for reading it.']]},
  SYD:{genre:'相談',item:'letter',look:['❓','A QUESTION'],ja:'孫からの相談（子犬の名前）',
   have:'My grandson needs my help with something!',
   paper:['Dear Grandpa, I need your help.','Our dog came home with a little puppy!','Mom says we can keep it.','But what name should we give it?','Please think of a good one!'],
   thanks:[['surprise','A little puppy! And they can keep it!'],['smile','A good name for the puppy... I will think about it all day. Thank you!']]},
  SIN:{genre:'礼状',item:'post',look:['🙇','THANK YOU CARD'],ja:'昔助けた旅人からの礼状（はがき）',
   have:'A postcard came for me. The words are so small.',
   paper:['Dear sir, do you remember me?','Years ago, I was lost at a train station.','You showed me the way, with a big smile.','Now I am a tour guide, and I help people, too.','Thank you for that day!'],
   thanks:[['dazed','Lost at a train station... Oh! That young man!'],['smile','Now he is a tour guide, and he helps people. That makes me so happy. Thank you!']]},
  BKK:{genre:'作法の案内',item:'rx',look:['🛕','TEMPLE VISIT'],ja:'お寺の作法',
   have:'Here is a paper about the temple.',
   paper:['How to visit a temple.','Take off your shoes before you go in.','Cover your shoulders and knees.','Speak in a soft, quiet voice.','Do not touch anyone on the head.'],
   thanks:[['dazed','Cover my knees? But I am in short pants!'],['smile','I will change, take off my shoes, and speak in a quiet voice. Thank you!']]},
  DOH_2:{genre:'ちらし',item:'card',look:['🐪','DESERT TOUR'],ja:'砂漠ツアーのちらし（oneworld券の2回目のドーハ）',
   have:'Someone gave me this paper about the desert.',
   paper:['A desert tour for everyone.','Ride over the big sand hills.','See the place where the sea meets the desert.','Watch the sun go down over the sand.','Bring a hat and lots of water.'],
   thanks:[['surprise','Big sand hills, and the sea meets the desert!'],['smile','I will watch the sun go down over the sand. Thank you!']]},
  HND_RET:{genre:'おかえりの手紙',item:'letter',look:['🏠','WELCOME HOME'],ja:'孫の「おかえり」の手紙　壁の世界地図',
   have:'A letter from my grandson! It came this morning.',
   paper:['Dear Grandpa, your trip ends soon!','I put a big map on my wall.','There is a red dot on every place you went.','Now please tell me all your stories.','See you very soon!'],
   thanks:[['smile','A red dot on every place! He made a map of my trip.'],['smile','I have so many stories for him now. And you are in them, too! Thank you!']]}},
 /* 会うときの挨拶(読んであげた回数ごと)。名乗る前は名前を言わない。名乗ったあとは毎回「It's me, Carl.」を入れて順に */
 greet:['Oh! Hello there!',"Oh! It's you again!",'Oh! There you are!'],
 meet1:['Oh! Hello there! My eyes are too old. Could you read this for me?',"Oh! It's you again! Could you read it for me?",'Oh! There you are! Could you help me again?'],   /* 名乗る前の登場の1吹き出し(n回目) */
 greetNamed:["Oh! Hello again! It's me, Carl.","Well, well! It's me, Carl. Remember me?","Ah, my reading friend! It's me, Carl.","What luck! It's me, Carl, again.","Hello, hello! It's me, Carl.","Oh! Look who it is! It's me, Carl."],
 eyes:"Hmm... I can't read it. My eyes are too old.",
 ask:['Could you read it for me?','Would you read it for me?','Could you help me again?','Can you read it for me, please?'],
 /* 読んでくれてありがとうのあとの短い会話(読んであげた回数 n ごと。1周で最大16回)。少しずつカールが分かる: 旅好き→船乗り→奥さん→思い出の旅→人生の先輩のコツ */
 chat:[
  [['base',"I am on a long trip, too. Have a good one!"]],
  [['smile',"You know, I traveled a lot when I was young."]],
  [['smile','Ha ha! By the way, my name is Carl. Nice to meet you!',{name:1}]],
  [['base','When I was young, I worked on big ships.'],['smile','I saw ports all over the world.']],
  [['smile','My wife and I traveled together for forty years.']],
  [['smile','She always read the maps. I always carried the bags. Ha ha!']],
  [['base','She is not with me now.'],['smile','So I visit our old places with her notebook.']],
  [['smile','Here is a tip from an old traveler.'],['smile','Smile first, and people smile back.']],
  [['smile',"Another tip. Learn 'hello' and 'thank you' in every country."]],
  [['smile','When you get lost, just ask someone. Getting lost makes the best stories!']],
  [['smile','Young people read for me, and I give them travel tips.'],['smile','A good trade, right?']],
  [['smile','My grandson wants to travel like me one day.'],['smile','I will give him my old notebooks.']],
  [['smile','Old eyes, but a young heart. That is me!']],
  [['smile','One more tip. Take photos, but look with your own eyes, too.']],
  [['smile','Thank you for being my eyes on this trip.']],
  [['smile','This is my last big trip. You made it a happy one, my friend.']]],
 tips:[[['smile','Smile first, and people smile back. Remember that!']],[['smile','Getting lost makes the best stories. Enjoy it!']],[['smile','Good to see you again, my friend!']]]};   /* 2周目など、16回を超えたら順に */
/* 読む文(sent)は、紙の文を続けた1本(お手本・重ね聞き・旧の部品が使う) */
Object.keys(CARL.letters).forEach(function(k){var c=CARL.letters[k];c.key=k;c.sent=c.paper.join(' ')});
var CE=null,CARL_RUN=null,CARL_MTH0=null;
/* 読む文 → 1語ずつの語(小文字・記号なし・同じ語は1回) */
function carlWords(s){var o=[];String(s).toLowerCase().replace(/[^a-z' ]+/g,' ').split(/\s+/).forEach(function(w){if(w&&o.indexOf(w)<0)o.push(w)});return o}
/* タスク246: いまの手紙のキー。旅の中=いまいる空港(羽田は着いた区間があれば帰りの HND_RET)。点検パネルで選んだ手紙(CARL_FORCE)が先。
   旅の外・点検モード=このページの都市(tour/ は MODE: hdep=羽田の行き・hret=羽田の帰り・ほか=ナイロビ) */
var CARL_FORCE='';
function carlKey(){
 if(CARL_FORCE&&CARL.letters[CARL_FORCE])return CARL_FORCE;
 var k=carlCity();
 if(k&&CARL.visits[k]){var v=CARL.visits[k];return v[Math.min(carlVisit(k),v.length)-1]}
 if(k&&CARL.letters[k])return k;
 try{var m=String(location.pathname).match(/\/tour\/([a-z]+)\//),pg=m?m[1]:'';if(pg&&CARL.pages[pg])return CARL.pages[pg];
  var md=typeof MODE!=='undefined'?MODE:'';if(md==='hret')return 'HND_RET';if(md==='hdep')return 'HND'}catch(e){}
 return 'NBO'}
/* この旅でその都市に着いた回数(着いた区間の数。羽田は出発の都市なので1から) */
function carlVisit(k){try{var s=TRIP.state(),n=k==='HND'?1:0;(s.legs||[]).forEach(function(l){if(l&&l.l&&l.to===k)n++});return Math.max(1,n)}catch(e){return 1}}
/* n回目の遭遇(=読んであげた回数 n)の台本: 都市の手紙(紙・お礼)＋回数ごとの挨拶と会話。名乗る前後は save.carl.named で決める */
function carlScript(n,key){
 var k=key&&CARL.letters[key]?key:carlKey(),L=CARL.letters[k],named=false;try{named=!!carlSv().named}catch(e){}
 var g=named?CARL.greetNamed[Math.max(0,n-CARL.nameAt-1)%CARL.greetNamed.length]:CARL.greet[Math.min(n,CARL.greet.length-1)];
 /* 2026-12-16(KING「吹き出しが3回くらい出てまどろっこしい」): 登場のセリフは1吹き出しだけ(挨拶＋お願いを1つに。手紙の説明の一言・目の話の一言は出さない) */
 var meet=[['offer',(named?g:CARL.meet1[Math.min(n,CARL.meet1.length-1)])+(named?' '+CARL.ask[n%CARL.ask.length]:'')]];
 var ch=n<CARL.chat.length?CARL.chat[n]:CARL.tips[(n-CARL.chat.length)%CARL.tips.length];
 return {key:k,ja:L.ja,genre:L.genre||'',item:L.item,look:L.look||null,paper:L.paper,sent:L.sent,meet:meet,thanks:L.thanks.concat(ch)}}
/* 遭遇できるページ・状態か(161の部品・合宿の場面があり、旅が始まっていて、賢者の広間でも合宿のタブでもない。声を出さないモードでは来ない) */
function carlReady(){
 try{return typeof mthEnter==='function'&&typeof gsReady==='function'&&!!PBY.camp&&!!DLG.camp_demo1&&(!!save.ticket||!!window.__CHK)&&MODE!=='sage'&&MODE!=='camp'&&!PREF.silent&&!G.camp&&!CE}catch(e){return false}}
/* onNode の歩きのあと(build.py の差しこみ)。現れたら true(行き先には、カールのあとで入る) */
/* 2026-12-20(キング): 出来事の振り分け。その国の出来事の何回目か(ek)がカールの番(slot)に届いたらカール(1つの国で1回まで)。それ以外は友達の再登場か知らない人(enc1220.js の ENC.meet)。
   1つの国の出来事は CARLC.cmax 回まで。点検モードと点検パネルの「次の移動で出す」(arm)は今までどおりカール。友達も知らない人も出せないときはカール(その国でまだなら) */
/* 2026-12-21夜(キング実機): 英会話カフェ(英語スクール。地図の school の場所)に入るときは、出来事(カール・友達・知らない人)を出さない。
   前は入る直前に知らない人が出て、絵はスクールを飛ばした別の場所(羽田のチケットセンターなど)になり、そのあと先生選びになっていた。
   資格(数え)はそのまま次の移動へ持ち越す(街の場所へ歩いたときに出る)。恒常テスト tour-src/tests/test_cafe1221.py */
function carlNoEv(id){try{var p=id&&typeof PBY!=='undefined'?PBY[id]:null;return !!(p&&p.school)}catch(e){return false}}
function carlMove(id){
 if(carlNoEv(id))return false;
 if(!carlReady()||!carlDue())return false;
 if(carlOld()){if(!carlCityOk())return false;carlCityMark();carlMeet(carlSv().n,id);return true}   /* 点検モード・?ev=off: 今までどおり */
 var c=encCity(),nth=c.ek+1,arm=!!c.arm;
 function carl(){if(!carlCityOk())return false;c.ek=nth;c.arm=0;carlCityMark();carlMeet(c.n,id);return true}
 if(arm)return carl();
 if(c.ek>=CARLC.cmax)return false;
 if(nth>=c.slot&&carl())return true;
 if(typeof ENC!=='undefined'&&ENC.meet&&ENC.meet(id)){c=carlSv();c.ek=nth;storeSave();encDone();return true}
 return carl()}
/* ---- 画面 ---- */
function carlImg(f){var i=new Image();i.alt='';i.draggable=false;i.src=CARL.dir+CARL.img[f];return i}
/* タスク206: 背景。練習の画面(mouth.js の mthTeach)と同じ黒板の教室の絵を、カールの画面にも敷く(黒い背景から明るい教室へ瞬間移動しないように)。
   複製元(強化合宿のフォニックス画面の絵)が無いときは何も敷かない(従来の暗い背景) */
function carlBackdrop(){
 try{var src=document.querySelector('#phoView .phostage > svg:not(#phoLips)');if(!src)return null;
  var bg=src.cloneNode(true);bg.removeAttribute('id');bg.setAttribute('class','ceBg');bg.setAttribute('aria-hidden','true');
  var bl=bg.querySelector('.lulu');if(bl&&bl.parentNode&&bl.parentNode.parentNode)bl.parentNode.parentNode.removeChild(bl.parentNode);
  return bg}catch(e){return null}}
/* ===== タスク232(BRIEF-222 14・キング 2026-12-14): 先生とカールを「頭の大きさ」でそろえる(全身の高さではそろえない)。白く空いた背景は元の場面の背景に ======
   頭 = 髪(帽子)の上端〜あご(先生の HEAD と同じ決め方。teacher_data.py)。カール 100粒(帽子の上 y=28〜あご y=128。足もと y=220・左右 52〜212・絵は256四方)。
   先生ルル(teacher-lulu-v1.png 84×87)は 40粒。先生チェンジ後の先生は TEACHER_NOW().hd。2人とも同じ床(窓の下から5%)に立つ */
var CARL232={head:100,top:28,foot:220,l:52,r:212,px:256,luHead:40,luW:84,luH:87,luR:.64};
/* タスク243(キング 2026-12-15「カールの場面でルルが大きすぎる」): 先生がルルのときだけ、ルルの頭 = カールの頭 × luR。
   カールは大人(キングと同じ大きさの人)として扱い、ルルは全場面の前向きのルルと同じ「キングの頭の0.64倍」(頭=上端〜あご。
   部屋・広い場面の前向きのルル room-lulu-idle / wide-lulu-idle の測り値 0.643)。以前は先生と同じ 1.00倍で、ルルがカールと同じ大きさだった。
   先生30人(大人)は今までどおり 1.00倍 */
function carlFitCalc(W,H,t,lu){   /* 窓の大きさ(W,H)・先生の絵 t={w,h,hd}・lu=先生が出ているか → 置き場(px)。ブラウザ不要の計算だけ(恒常テストが全都市・全先生で使う) */
 var C=CARL232,rl=t.lulu?C.luR:1,tw=t.w/t.hd*rl,th=t.h/t.hd*rl,fl=Math.round(H*.05);
 var hh=Math.min(W*.21,(H*.9-fl)/Math.max((C.foot-C.top)/C.head,th),W*.89/(tw+(C.r-C.l)/C.head));
 var k=hh/C.head,fs=C.px*k,o={hh:hh,floor:fl,fig:{w:fs,h:fs,bottom:fl-(C.px-C.foot)*k},lu:{w:t.w*hh*rl/t.hd,h:t.h*hh*rl/t.hd,left:W*.04,bottom:fl}};
 o.fig.left=lu?W-W*.04-C.r*k:(W-fs)/2-((C.l+C.r)/2-C.px/2)*k;o.teachHead=t.hd*o.lu.h/t.h;o.carlHead=C.head*k;return o}
function carlTeachArt(){var T=mthTeacher(),hd=0;try{var t=typeof window.TEACHER_NOW==='function'?window.TEACHER_NOW():null;if(t&&+t.hd>0)hd=+t.hd}catch(e){}
 return {img:T.img,hd:hd||(T.lulu?CARL232.luHead:0),lulu:!hd&&!!T.lulu}}
/* 2026-12-24(キング「直して」): 選択肢(.ceOpts)は窓の下の部分に重なって出る。390×844 ではカールの顔から下が選択肢の枠に隠れ、帽子だけが見えていた。
   選択肢が重なる高さ(lift)を最初に一度だけ測り、背景の絵・カール・先生の立つ床をそのぶん上げる(はじめから同じ所に立つので、選択肢が出ても動かない)。
   頭の大きさの決まり(carlFitCalc)はそのまま。窓の高さだけ lift を引いた残りで計算する */
function carlLift(){
 if(!CE||!CE.ui)return 0;if(CE.lift!=null)return CE.lift;var ui=CE.ui,box=ui.opts,win=ui.win,was=box.hidden,empty=!box.children.length;
 try{if(empty)[CARL.choice.read,CARL.choice.later].forEach(function(t){var b=el('button','ceOpt');b.type='button';b.appendChild(el('span','cur','▶'));b.appendChild(el('span','nm',t));box.appendChild(b)});
  box.style.visibility='hidden';box.hidden=false;var wr=win.getBoundingClientRect(),br=box.getBoundingClientRect(),bw=parseFloat(getComputedStyle(win).borderBottomWidth)||0;
  var L=Math.max(0,Math.round(wr.bottom-bw-br.top+6));if(br.height>0)CE.lift=L}catch(e){L=0}
 box.hidden=was;box.style.visibility='';if(empty)box.textContent='';return CE.lift!=null?CE.lift:0}
function carlFit(){
 if(!CE||!CE.ui||!CE.ui.win)return;var ui=CE.ui,win=ui.win,W=win.clientWidth,H0=win.clientHeight,im=ui.lim;if(!W||!H0)return;
 var lift=carlLift();if(H0-lift<160)lift=0;var H=H0-lift;   /* 残りが低すぎる窓(横持ちの電話など)は上げない(今までどおり) */
 var t={w:(im&&im.naturalWidth)||CARL232.luW,h:(im&&im.naturalHeight)||CARL232.luH};t.hd=ui.thd||t.h*.49;t.lulu=!!ui.tlu;   /* 頭の高さが表に無い先生(今は無い)は、絵の高さの0.49(30人の平均) */
 var o=carlFitCalc(W,H,t,win.classList.contains('lu'));win.classList.add('fit232');o.lift=lift;
 var bg=win.querySelector('.ceBg');if(bg)bg.style.height=lift?'calc(100% - '+lift+'px)':'';
 var f=ui.fig.style;f.width=o.fig.w+'px';f.height=o.fig.h+'px';f.left=o.fig.left+'px';f.bottom=(o.fig.bottom+lift)+'px';
 var l=ui.lu.style;l.width=o.lu.w+'px';l.height=o.lu.h+'px';l.left=o.lu.left+'px';l.bottom=(o.lu.bottom+lift)+'px';CE.fit=o;return o}
/* 元の場面の背景: 行こうとしていた場所(dest)の場面の絵(ART の bg)。場所が学校・絵の無い場面・行き先なし(チェックモード)なら、その都市の学校の絵(208)。
   どちらも無いページは、今までの教室の絵(タスク206) */
function carlBgFor(dest){
 try{var pl=dest&&typeof PBY!=='undefined'?PBY[dest]:null;
  if(pl&&typeof artIdFor==='function'&&typeof ART!=='undefined'){
   var cand=[];if(pl.hub)cand.push({id:pl.id,vid:null,pl:pl,d:{who:''},hub:true,ctx:{bg:pl.hubBg||'room'}});
   (pl.v||[]).forEach(function(v){var d=typeof DLG!=='undefined'?DLG[v]:null;if(!d)return;cand.push({id:pl.id,vid:v,pl:pl,d:d});
    if(d.story&&typeof ctxAt==='function'){try{var x=ctxAt(d,0),d2={};for(var k in d)d2[k]=d[k];if(x&&x.bg)d2.bg=x.bg;cand.push({id:pl.id,vid:v,pl:pl,d:d2,ctx:x})}catch(e){}}});   /* 物語の場面は1行目の背景 */
   for(var i=0;i<cand.length;i++){var a=null;try{a=artIdFor(cand[i])}catch(e){a=null}if(a&&ART[a]&&ART[a].bg)return {src:ARTBASE+ART[a].bg,kind:'scene',art:a}}}
  if(typeof SCH208!=='undefined'&&SCH208.bg){var b=SCH208.bg();if(b)return {src:b,kind:'school'}}}catch(e){}
 return null}
function carlBuild(dest){
 var o=document.getElementById('carlEnc');if(o&&o.parentNode)o.parentNode.removeChild(o);
 var r=el('div','');r.id='carlEnc';r.setAttribute('role','dialog');r.setAttribute('aria-label','encounter');
 var inn=el('div','ceIn'),win=el('div','ceWin'),fig=el('div','ceFig'),say=el('div','ceSay'),who=el('span','who',''),p=el('p','en',''),nx=el('span','nx','▼'),opts=el('div','ceOpts');
 Object.keys(CARL.img).forEach(function(k){var im=carlImg(k);im.setAttribute('data-f',k);fig.appendChild(im)});
 var bg2=carlBgFor(dest),bd=null;
 if(bg2){bd=el('div','ceBg ceBg232');bd.setAttribute('aria-hidden','true');bd.setAttribute('data-kind',bg2.kind);bd.style.backgroundImage='url("'+bg2.src+'")';win.appendChild(bd)}   /* タスク232: 元の場面の背景 */
 else{bd=carlBackdrop();if(bd)win.appendChild(bd)}
 var TA=carlTeachArt(),lu=el('div','ceLu');lu.setAttribute('aria-hidden','true');var lim=new Image();lim.alt='';lim.draggable=false;lim.onload=function(){if(CE&&CE.ui&&CE.ui.lim===lim)carlFit()};lim.src=TA.img;lu.appendChild(lim);   /* 先生ルル(練習の画面と同じ絵)。橋渡しで出てくる */
 win.appendChild(lu);win.appendChild(fig);say.appendChild(who);say.appendChild(p);say.appendChild(nx);opts.hidden=true;
 var bot=el('div','ceBot');bot.appendChild(say);bot.appendChild(opts);   /* タスク200: 会話枠(say)は下の固定位置。選択肢(opts)はその上に重ねて出す(枠は動かさない) */
 inn.appendChild(win);inn.appendChild(bot);r.appendChild(inn);
 var bars=el('div','ceBars');for(var i=0;i<8;i++){var b=el('i','');b.style.animationDelay=(i*40)+'ms';b.style.transformOrigin=i%2?'right':'left';bars.appendChild(b)}r.appendChild(bars);document.body.appendChild(r);
 return {root:r,fig:fig,say:say,who:who,p:p,nx:nx,opts:opts,lu:lu,bd:!!bd,win:win,lim:lim,thd:TA.hd,tlu:TA.lulu,bgk:bg2?bg2.kind:(bd?'class':'')}}
function carlFace(f){if(!CE)return;CE.face=f;[].forEach.call(CE.ui.fig.children,function(im){im.classList.toggle('on',im.getAttribute('data-f')===f)});
 CE.ui.fig.classList.remove('pop');void CE.ui.fig.offsetWidth;CE.ui.fig.classList.add('pop')}
function carlWho(){var c=carlSv();return c.named?CARL.who.named:CARL.who.anon}
/* 台詞を順に。各台詞は文字を出してカールの声で読み、言い終えて少し待つかタップで次へ */
function carlLines(list,done){
 var tok=CE.tok=(CE.tok||0)+1;
 (function step(i){
  if(!CE||CE.tok!==tok)return;
  if(i>=list.length){CE.ui.nx.classList.remove('on');CE.tap=null;done();return}
  var L=list[i],moved=false;
  if(L[2]&&L[2].name){var c=carlSv();c.named=1;storeSave()}
  var lulu=!!(L[2]&&L[2].sp==='lulu');
  carlFace(L[0]);var T=mthTeacher();CE.ui.who.textContent=lulu?T.name:carlWho();CE.ui.p.textContent=L[1];if(window.VCOMP)VCOMP.mark(CE.ui.p,lulu?'Lulu':CE.ui.who.textContent);CE.ui.nx.classList.remove('on');CE.log.push({f:L[0],t:L[1],who:CE.ui.who.textContent,sp:lulu?'lulu':'carl'});
  if(lulu)carlLuShow();
  function go(){if(moved||!CE||CE.tok!==tok)return;moved=true;clearTimeout(CE.tm);CE.tap=null;stopSay();step(i+1)}
  CE.tap=go;   /* 読み上げ中でもタップで次へ */
  say(L[1],lulu?T.rate:CARL.rate,lulu?1.35:CARL.pitch,function(){if(!CE||CE.tok!==tok||moved)return;CE.ui.nx.classList.add('on');CE.tm=setTimeout(go,CARL.gapMs)},lulu?T.sp:'carl')})(0)}
/* 先生ルルがその場に出てくる(合図のチャイムは1回だけ。そのあとの練習の画面では鳴らさない) */
function carlLuShow(){
 if(!CE||CE.ui.lu.classList.contains('on'))return;
 CE.ui.lu.classList.add('on');CE.ui.lu.parentNode.classList.add('lu');CE.lulu=1;carlFit();
 if(!CE.after&&typeof carlTeachChime==='function'){carlTeachChime();CE.chimed=1}}
/* ▶ の選択(世界マップの搭乗ゲートと同じ: 1つの二重枠・選んでいる行だけ ▶ が点滅・最初は先頭)。英文だけを出す(読み上げない・タスク240) */
function carlChoose(){
 var box=CE.ui.opts;box.textContent='';box.hidden=false;var btns=[],cur=0;
 function sel(i){cur=i;btns.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 [['read',CARL.choice.read],['later',CARL.choice.later]].forEach(function(q,i){
  var b=el('button','ceOpt');b.type='button';b.setAttribute('data-k',q[0]);b.appendChild(el('span','cur','▶'));b.appendChild(el('span','nm',q[1]));
  ['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})});
  b.addEventListener('click',function(){if(CE.picked)return;CE.picked=q[0];stopSay();btns.forEach(function(x){x.disabled=true});carlSaid(q[0],function(){if(q[0]==='read')carlRead();else carlLater()})});
  btns.push(b);box.appendChild(b)});
 box.onkeydown=function(e){if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();var n=(cur+1)%btns.length;sel(n);btns[n].focus({preventScroll:true})}};
 sel(0);
 /* タスク240: 選択肢は文字だけ(読み上げない)。選んだあと、選んだ文だけをキングの声で言う(carlSaid) */}
function carlSaid(k,cb){var t=k==='read'?CARL.choice.read:CARL.choice.later,done=false;function go(){if(done)return;done=true;cb()}say(t,1,1,go,'king');setTimeout(go,t.length*85+2200)}
/* 遭遇の始まり: 地図の音を止め、テーマを鳴らし、黒い帯が閉じて(約0.5秒)、驚いた顔で現れる */
function carlMeet(n,dest){
 var sc=carlScript(n);
 G.sid++;clearTimers();stopSay();try{Snd.go(null)}catch(e){}
 CE={n:n,sc:sc,dest:dest||null,ui:carlBuild(dest),log:[],tok:0,picked:null,t0:Date.now()};carlFit();
 G.view='carl';
 var ui=CE.ui;ui.root.classList.add('flash');ui.say.hidden=true;
 ui.say.addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 ui.root.querySelector('.ceWin').addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 CE.theme=carlTheme();
 setTimeout(function(){if(!CE||CE.sc!==sc)return;ui.root.classList.remove('flash');ui.root.classList.add('on');ui.say.hidden=false;
  carlLines(sc.meet,carlChoose)},560)}
/* fade=true(練習へ進むとき): 下に練習の画面ができるあいだ、カールの画面をゆっくり消す(背景が同じなので、場面が切りかわった感じが出ない) */
function carlClose(fade){var c=CE;CE=null;if(c&&c.tm)clearTimeout(c.tm);stopSay();var r=document.getElementById('carlEnc');
 if(r&&r.parentNode){if(fade){r.classList.add('out');setTimeout(function(){if(r.parentNode)r.parentNode.removeChild(r)},450)}else r.parentNode.removeChild(r)}
 if(G.view==='carl')G.view='map';return c}
/* 行こうとしていた場所へ(チェックモードから直接呼んだときは地図へ) */
function carlGo(dest){if(dest&&PBY[dest]){G.view='map';enterPlace(dest)}else showMap()}
/* ▶ あとで: 罰なし。数えた回数はそのまま(後の移動でまた来る) */
function carlLater(){CE.ui.opts.hidden=true;carlLines(CARL.later,function(){var c=carlClose();carlGo(c&&c.dest)})}
/* ▶ 読む: 161の練習へ。読む文だけ差しかえる(GO の画面の黒板の文も、この文になる) */
function carlRead(){
 CE.ui.opts.hidden=true;
 carlLines(CARL.bridge,function(){
  var chimed=CE.chimed,c=carlClose(true),sc=c.sc;
  CARL_RUN={n:c.n,sc:sc,dest:c.dest,chimed:chimed?1:0,take:null};carlMth(sc);MTH.rec209.noOv=1;   /* 2026-12-16: 重ね聞きはしない。読んだ声(ビフォー)は take に控える */
  mthEnter(function(){G.view='map';startVid(PBY.camp,'camp_demo1',null)})})}
function carlMth(sc){carlFont();if(!CARL_MTH0)CARL_MTH0={sent:MTH.sent,words:MTH.words.slice(),paper:MTH.paper};
 if(sc){MTH.paper=sc.paper.slice();MTH.sent=sc.sent;MTH.words=carlWords(sc.sent)}else{MTH.paper=CARL_MTH0.paper;MTH.sent=CARL_MTH0.sent;MTH.words=CARL_MTH0.words.slice()}}
/* 読み終わり(161 の聞き比べの OK): クリア音 → 地図 → カールが喜ぶ → 行き先へ */
function carlDone(){
 var r=CARL_RUN;CARL_RUN=null;if(!r){showMap();return}
 var c=carlSv();c.n=Math.max(c.n,r.n+1);c.lu=0;c.th=carlTh(c.n);c.sc=0;c.sth=carlSth(c.n);storeSave();
 /* 2026-12-16(KING): カールが小話をしているあいだに、裏で水晶玉の声(自分の声のネイティブ発音)を作りはじめる。作れない・水晶がない人は何も起きない */
 try{if(r.take&&typeof CRYS!=='undefined'&&CRYS.letterBegin)CRYS.letterBegin(r.sc.sent,r.take)}catch(e){}
 showMap();try{Snd.go(null)}catch(e){}
 CE={n:r.n,sc:r.sc,dest:r.dest,ui:carlBuild(r.dest),log:[],tok:0,picked:'read',t0:Date.now(),after:1};G.view='carl';
 var ui=CE.ui;ui.root.classList.add('on');ui.lu.classList.add('on');ui.lu.parentNode.classList.add('lu');carlFit();   /* ルルは練習のあともその場にいる */
 ui.say.addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 ui.root.querySelector('.ceWin').addEventListener('click',function(){if(CE&&CE.tap)CE.tap()});
 carlLines(r.sc.thanks,function(){var e=carlClose();carlGo(e&&e.dest)})}
/* 161 の部品への差しこみ(161 のファイルは変えない。ここで包む) */
/* ---- タスク200: 先生ルルの登場の音・手紙の見た目(161の部品は変えず、ここで包む) ---- */
var CARL_FONT_ON=0;
/* 手紙の書体(手書き風。Google Fonts は他の書体と同じ読み込み方。読めなければ明朝系のセリフ体になる) */
function carlFont(){if(CARL_FONT_ON)return;CARL_FONT_ON=1;try{var l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=Zen+Kurenaido&display=swap';document.head.appendChild(l)}catch(e){}}
/* 手紙の枠: カンペ(発音する文)の縦長の白いカードではなく、横長の便箋(手紙・チケット・メモで紙の色がかわる) */
function carlLetterCard(){
 var c=GS&&GS.mtCard;if(!c||!CARL_RUN)return;
 var it=(CARL_RUN.sc&&CARL_RUN.sc.item)||'letter',L=(MTH.paper&&MTH.paper.length)?MTH.paper:[c.textContent],n=L.join(' ').length;
 c.className='sent letter lt-'+it;c.textContent='';
 /* タスク209: 紙は3〜5文。1文ずつ行をかえて、長さに合わせて字の大きさを下げる(いちばん長い紙でも画面に収まり、大きく読める) */
 /* タスク217: 字はくっきりした丸ゴシックの太字で、前より大きく(前は手書き風の細い字 30/25/23/21px) */
 var pa=el('div','lp'),tx=el('div','lt ms');tx.style.fontSize=(n<=75?34:n<=105?30:n<=135?27:25)+'px';
 L.forEach(function(t){tx.appendChild(el('div','ls',t))});pa.appendChild(tx);
 pa.appendChild(el('i','lstamp'));pa.appendChild(el('i','lseal'));
 /* タスク217: 紙の種類がひと目で分かる印(左上の札=絵＋実物の紙に印刷してある英語の見出し。読む文ではない)。チケット・バスは切り取り線の半券 */
 var lk=(CARL_RUN.sc&&CARL_RUN.sc.look)||CARL_LOOK[it]||CARL_LOOK.letter,tg=el('div','ltag');tg.setAttribute('aria-hidden','true');tg.appendChild(el('span','lic',lk[0]));if(lk[1])tg.appendChild(el('span','lnm',lk[1]));pa.appendChild(tg);
 if(lk[2]){var sb=el('div','lstub');sb.setAttribute('aria-hidden','true');sb.appendChild(el('span','lic',lk[2]));pa.appendChild(sb)}
 c.appendChild(pa);var sv=document.getElementById('sceneView');if(sv)sv.classList.add('mtLetter');
 carlFitCard(pa,tx)}
/* タスク209: 小さい画面(360×640 など)でも、紙が先生の頭に重ならないよう、収まるまで字を1pxずつ下げる(最小17px。紙の高さは文の数と画面の高さで変わる)。217: 最小18px */
function carlFitCard(pa,tx){
 try{var t=document.getElementById('mtTch')||document.getElementById('gsLulu');if(!t)return;
  var fs=parseFloat(tx.style.fontSize)||21;
  for(var i=0;i<18&&fs>18;i++){var top=t.getBoundingClientRect().top,bt=pa.getBoundingClientRect().bottom;if(!top||bt<=top-4)break;fs--;tx.style.fontSize=fs+'px'}
  CARL_FIT=fs}catch(e){}}
var CARL_FIT=0;
/* タスク217(キング 2026-12-14「紙が何なのか分かりづらい」): 紙の種類ごとの印 [絵, 見出し(実物の紙に印刷してある英語。空=見出しなし), 半券の絵(空=半券なし)]。見た目は carl.css の lt-* */
/* タスク235(キング 2026-12-14「全種類に種類の見出しを」): 見出しのなかった手紙・メモ・買い物リストにも英語の見出しを付けた(9種類すべてに絵＋見出し) */
var CARL_LOOK={letter:['✉️','LETTER'],ticket:['✈️','BOARDING PASS','✈️'],memo:['📌','MEMO'],list:['🛒','SHOPPING LIST'],card:['🏨','HOTEL'],rx:['💊','PHARMACY'],bus:['🚌','BUS','🚌'],post:['📮','POST CARD'],resv:['🍽️','RESERVATION'],note:['📔','NOTEBOOK']};   /* 246: 手紙ごとの見出し(sc.look)があればそちらが先。note=古い手帳のページ */
(function(){
 if(typeof gsEnd!=='function'||typeof mthOff!=='function'||typeof mthEnter!=='function')return;
 var end0=gsEnd,off0=mthOff,ent0=mthEnter;
 /* 2026-12-16: 読んだ声(ビフォー)を控える。練習の録音が通ったとき(mthStore('after',録音))だけ。空のまま終わったときは控えない */
 if(typeof mthStore==='function'){var ms0=mthStore;mthStore=function(k,r){if(CARL_RUN&&k==='after')CARL_RUN.take=(r&&r.blob)?{blob:r.blob,ms:r.ms}:null;return ms0.apply(this,arguments)}}
 gsEnd=function(){if(!CARL_RUN||!GS||!GS.mth)return end0.apply(this,arguments);
  gsHi(null);G.phase='clear';Snd.jingle('clear');later(1600,carlDone)};
 /* 練習の画面を閉じたら(読み終わり・途中で ✕): 文を161の元に戻す。途中でやめたときは読んだことにならない(数えた回数はそのまま=後の移動でまた来る) */
 mthOff=function(){var r=off0.apply(this,arguments);CARL_RUN=null;carlMth(null);var sv=document.getElementById('sceneView');if(sv)sv.classList.remove('mtLetter');return r};
 mthEnter=function(go){if(!CARL_RUN)carlMth(null);return ent0.apply(this,arguments)};
 /* 手紙の読み(カールの練習)のときだけ: 文のカードを便箋に・単語のカードでは元に戻す */
 if(typeof mthCardSent==='function'&&typeof mthCardWord==='function'){
  var cs0=mthCardSent,cw0=mthCardWord;
  mthCardSent=function(){var r=cs0.apply(this,arguments);carlLetterCard();return r};
  mthCardWord=function(){var sv=document.getElementById('sceneView');if(sv)sv.classList.remove('mtLetter');return cw0.apply(this,arguments)}}
 /* 先生ルルが現れたとき、練習の画面ごとに1回だけ短い合図の音を鳴らす */
 if(typeof mthTeach==='function'){var te0=mthTeach;mthTeach=function(){var r=te0.apply(this,arguments);if(r&&CARL_RUN&&!CARL_RUN.chimed){CARL_RUN.chimed=1;carlTeachChime()}return r}}
})();
/* チェックモードの確認(点検パネル): k回目の遭遇をすぐ出す(k=0,1,2…)。名前の札は k に合わせる(3回目=名前不明から始まって名乗る) */
function carlTest(k,key){var c=carlSv();c.n=k;c.named=k>CARL.nameAt?1:0;storeSave();CARL_FORCE=key&&CARL.letters[key]?key:'';if(G.view!=='map')showMap();carlMeet(k,null)}   /* 246: key=点検パネルで選んだ手紙(空=このページの都市) */
/* チェックモード: 次の移動で出るようにする(回数を目安まで進める) */
function carlArm(){var c=carlSv();c.lu=Math.max(c.lu,c.th);c.arm=1;storeSave()}

try{window.addEventListener('resize',function(){if(CE)carlFit()})}catch(e){}   /* タスク232: 画面の向き・大きさが変わったら置き直す */
