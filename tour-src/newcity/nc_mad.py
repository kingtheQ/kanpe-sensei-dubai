# -*- coding: utf-8 -*-
"""マドリード(新しい町 1)の設定。会話は nc_mad.txt。事実の出典と確認日は docs の報告書と research/madrid.md。"""
CITY = dict(code='mad', page='madrid', iata='MAD', ja='マドリード', en='Madrid', nat='スペイン', land='Spain', tz='Europe/Madrid', lat=40.49, lon=-3.57,
            T=[6, 7.5, 10.5, 12.5, 16.5, 22, 25.5, 25, 20.5, 15, 9.5, 6.5], H=[74, 67, 58, 57, 52, 43, 35, 37, 47, 62, 71, 76],
            ico='💃', hotel=(220, 'EUR'), map=['#e8d3a8'])

PLACES = {
 'simmig1': dict(name='入国審査', ico='🛂', tip=['入国審査', '顔の写真と、指4本の読み取り'], amb='lounge'),
 'simmig2': dict(name='地下の電車', ico='🚈', tip=['地下の電車', '荷物は、もうひとつの建物にある'], amb='metro'),
 'squar': dict(name='荷物と税関', ico='🧳', tip=['荷物と税関', '外からの肉・乳製品の質問'], amb='lounge'),
 'strain': dict(name='空港急行バス', ico='🚌', tip=['空港急行バス', '運転手に、その場で払う'], amb='doh-street'),
 'slounge': dict(name='竹の波の天井', ico='🎋', tip=['到着ロビー', '竹の天井と、色のちがう柱'], amb='lounge'),
 'apt1': dict(name='到着階の店と窓口', ico='🥪', tip=['到着階の店と窓口', 'サンドイッチ・地下鉄の改札・荷物の窓口'], amb='lounge'),
 'scafe': dict(name='サン・ヒネス', ico='☕', tip=['サン・ヒネス', 'チュロスとホットチョコレート'], amb='cafe'),
 'sshop': dict(name='アントン・マルティン市場', ico='🍎', tip=['アントン・マルティン市場', '果物・チーズ・和菓子の店'], amb='cafe'),
 'shotel': dict(name='ホテル・エンペラドール', ico='🏨', tip=['ホテル・エンペラドール', '9階のテラス付きの部屋'], amb='room'),
 'sharbour': dict(name='美術館通り', ico='🖼️', tip=['美術館通り', 'プラド・レイナ・ソフィア・夕方の無料の列'], amb='lounge'),
 'sbridge': dict(name='レティーロと神殿', ico='🚣', tip=['公園と神殿', '池のボート・ガラスの宮殿・夕日の神殿'], amb='ath-street'),
 'sbondi': dict(name='旧市街と球場', ico='💃', tip=['旧市街とスタジアム', '蚤の市・すみれのあめ・イカのサンド・サッカー・フラメンコ'], amb='fra-street'),
 'scheck': dict(name='チェックイン', ico='🎫', tip=['チェックイン', '荷物と席・リマ行き'], amb='lounge'),
 'sexit': dict(name='保安検査', ico='🛃', tip=['保安検査', 'トレー・液体・このあと電車と出国審査'], amb='lounge'),
 'sgate': dict(name='搭乗口', ico='🛫', tip=['放送のない搭乗口', '変わったかどうかは、画面で見る'], amb='lounge'),
 'strs': dict(name='食べものの店', ico='🫒', tip=['出発階の食べものの店', 'オリーブ・サフラン・生ハム'], amb='lounge'),
}
MODE_TITLES = dict(arr='入国・地下の電車・荷物・バス', city='カフェ・市場・ホテル', dep='チェックインから搭乗口まで', opt='美術館・公園・旧市街・空港の寄り道')
GATE_MENU = ('Go through security', 'Ask about the line', 'This is the security line. What will you do?')

# zone・tags は、道で会う人の話題の決まり(enc1227_data)と同じ
BGS = {
 'immig': dict(ja='入国審査', wall='#d9c79a', floor='#a9a59a', out=False, tr=True, zone='booth', tags='LG', look='バラハス空港T4Sの入国審査。竹の細い板が波のように続く天井、木の形の柱、コンクリートと自然石の床。顔写真と指紋の機械のある窓口が横に並び、列の仕切り'),
 'apm': dict(ja='地下の電車の乗り場', wall='#c3c7cb', floor='#8f9296', out=False, tr=True, zone='station', tags='SG', look='T4SとT4の間の、運転士のいない地下の電車の乗り場。コンクリートのかべ、ガラスのホームドア、エスカレーターの下'),
 'bags': dict(ja='荷物の受け取り', wall='#cfc9bd', floor='#a49e92', out=False, tr=True, zone='hall', tags='G', look='T4の荷物受け取り(Hall 10)。重いコンクリートのかべ、石の床、荷物の回転台、税関の低い台'),
 'busstop': dict(ja='空港急行バスの乗り場', wall='#a9d0ea', floor='#b9b4aa', out=True, tr=True, zone='stop', tags='GC', look='T4の出口の前、空港急行バスの乗り場。バスの前のドアと運転席、波の形の屋根のひさし'),
 'hall': dict(ja='到着ロビー', wall='#e0cb98', floor='#aaa59a', out=False, tr=True, zone='hall', tags='XG', look='T4の到着ロビー。竹の波の天井、木の形の柱(北は青・中央は黄・南は赤)、天窓の光'),
 'rodilla': dict(ja='ロディージャ（到着階）', wall='#efe3cf', floor='#b7a98f', out=False, tr=True, zone='airfood', tags='FXG', look='到着ロビーのサンドイッチの店 Rodilla。四角い小さなサンドイッチのケースとカウンター'),
 'metro': dict(ja='地下鉄の空港の駅', wall='#d5d9dc', floor='#94979a', out=False, tr=True, zone='station', tags='SG', look='空港の地下鉄の駅の改札。切符の機械、開くのを待つ門、すみの窓口'),
 'lost': dict(ja='荷物の窓口', wall='#d8dde0', floor='#a7a7a2', out=False, tr=True, zone='hall', tags='XG', look='荷物の紛失の窓口。カウンター、青い布をかぶせたギターケース、荷物の棚'),
 'gines': dict(ja='チョコラテリア・サン・ヒネス', wall='#4f8a68', floor='#a98960', out=False, zone='cafe', tags='FMSX', look='1894年からの店 Chocolatería San Ginés。緑のかべ、白い大理石のカウンター、木の長いす、揚げたチュロスの皿とチョコレートのカップ'),
 'gineswall': dict(ja='サン・ヒネス 写真のかべ', wall='#44795b', floor='#9a7a54', out=False, zone='cafe', tags='FMSX', look='サン・ヒネスの、来た人の写真がいっぱいのかべ。写真は顔が分からない大きさで。木のいすと小さな大理石のテーブル'),
 'market': dict(ja='アントン・マルティン市場', wall='#e79a4b', floor='#b59f84', out=False, zone='foodmarket', tags='FX', look='1941年の市場 Mercado de Antón Martín。正面はオレンジ色。中は果物・チーズの売り場、上の階のフラメンコ学校へ続く階段'),
 'mochi': dict(ja='和菓子の店 ハナブサ', wall='#efe7d8', floor='#a58d6a', out=False, zone='foodmarket', tags='FX', look='同じ市場の中の和菓子の店 Hanabusa。もちとどら焼きのガラスケース、木の棚'),
 'lobby': dict(ja='ホテル・エンペラドール ロビー', wall='#d9b46a', floor='#9a2f2f', out=False, zone='lobby', tags='XS', look='Hotel Emperador のロビー。赤いじゅうたん、金色のカーテン、茶色い革のソファ、階段、展示の絵(実在の作品は写さない)、フロント'),
 'room': dict(ja='ホテル・エンペラドール テラス付きの部屋', wall='#e9dfcb', floor='#9b6b41', out=False, zone='private', look='Hotel Emperador の Habitación con Terraza(9階)。木の床、ダブルベッド1台、机、湯わかしとカプセルのコーヒー機、大理石の浴室、グラン・ビア通りが見えるテラス'),
 'prado': dict(ja='プラド美術館', wall='#8d5a4b', floor='#8a6a48', out=False, zone='museum', look='Museo del Prado の大きな部屋。かべの大きな絵(実在の絵は写さず、わくと色だけ)、すみの監視のいす、丸い天井の光'),
 'reina': dict(ja='レイナ・ソフィア美術館', wall='#eceae6', floor='#b5b2ac', out=False, zone='museum', look='Museo Reina Sofía の白い広い部屋。横に長い白黒の大きな絵(実在の絵は写さず、大きさだけ)と、床の線'),
 'pradoline': dict(ja='プラド美術館の外の列', wall='#f0c79a', floor='#b7a78c', out=True, zone='street', tags='PCT', look='夕方のプラド美術館の外。れんがと石の建物、並木の歩道、長い列'),
 'pond': dict(ja='レティーロ公園の池', wall='#a6d3ec', floor='#c4a878', out=True, zone='park', tags='PWCT', look='レティーロ公園の大きな池。小さな手こぎボート、切符売り場、階段、岸の記念の柱の列'),
 'crystal': dict(ja='ガラスの宮殿の前', wall='#bcd8d0', floor='#b08a55', out=True, zone='park', tags='PWC', look='工事中の Palacio de Cristal。ガラスと鉄の建物と工事の囲い、前の池の中から立つ木、落ち葉の道'),
 'debod': dict(ja='デボー神殿', wall='#f2a56e', floor='#a8957c', out=True, zone='sight', tags='PWC', look='夕日の Templo de Debod。石の門が2つと小さな神殿、姿がうつる浅い池'),
 'rastro': dict(ja='蚤の市 エル・ラストロ', wall='#a9cfe6', floor='#b9a78c', out=True, zone='market', tags='HCP', look='日曜の蚤の市 El Rastro。下り坂の通りの両側に台、古いガラスびん・鏡・本・レコード'),
 'violeta': dict(ja='ラ・ビオレタ', wall='#b9a0c9', floor='#8b6a4a', out=False, zone='shop', tags='H', look='1915年からの店 La Violeta。木の正面、曲がったガラスの窓、昔の棚、シャンデリア、すみれのあめ'),
 'campana': dict(ja='ラ・カンパナ', wall='#e5dcc4', floor='#8f7b62', out=False, zone='eatshop', tags='FG', look='マヨール広場のそばの立ち食いの店 La Campana。長いカウンター、イカのサンド、いすなし'),
 'bernabeu': dict(ja='スタジアム ベルナベウ', wall='#cfd8de', floor='#6aa65a', out=False, zone='sight', tags='P', look='Tour Bernabéu の、いちばん上の席からの眺め。緑の芝生、何段もの席、屋根(チームのマークは描かない)'),
 'tablao': dict(ja='コラル・デ・ラ・モレリア', wall='#5a2f2a', floor='#6e4a30', out=False, zone='bar', tags='FXS', look='1956年からのフラメンコの店 Corral de la Morería。小さな木のぶたい、暗い客席、ぶたいの明かり、ギターのいす'),
 'checkin': dict(ja='チェックイン（出発階）', wall='#e6d29f', floor='#aaa69c', out=False, tr=True, zone='hall', tags='LXG', look='T4の出発階(2階)。竹の波の天井がいちばん近い。カウンターの列、大きなガラス窓'),
 'security': dict(ja='保安検査', wall='#d6d8da', floor='#9c9c98', out=False, tr=True, zone='booth', tags='LG', look='保安検査。灰色のトレーの流れる台、金属をさがす門、待ち時間の画面'),
 'foodies': dict(ja='フーディーズ・グルメ', wall='#c9a06a', floor='#a5a097', out=False, tr=True, zone='airshop', tags='HXG', look='出発階の食べものの店 Foodies Gourmet。つるした生ハム、オリーブ油とびんづめの棚'),
 'gate': dict(ja='搭乗口', wall='#dfca98', floor='#a5a39c', out=False, tr=True, zone='hall', tags='SXLG', look='T4Sの搭乗口の待合。竹の天井、いすの列、大きな画面、窓の外の飛行機(会社のマークなし)'),
 'park': dict(ja='レティーロ公園の芝生', wall='#b5dbe8', floor='#7fae5e', out=True, zone='park', tags='PC', look='朝のレティーロ公園の芝生と、背の高い木(友達のイベント用)'),
}

def P(ja, en, g, art, mood, look): return dict(ja=ja, en=en, g=g, art=art, mood=mood, look=look)

PEOPLE = {
 'linehelp': P('入国の列の係員', 'Line staff', 'f', 'n1218h154-n_gateag', '長い列をまとめる陽気な人。待つ人と友だちになる', '入国の列の案内の人(女・制服)'),
 'officer': P('入国審査官', 'Passport officer', 'm', 'n262h118-hnd_immig', 'つかれているが、親切にされると弱い。機械と自分を重ねる', '国家警察の入国審査官(男・紺の制服・めがね)'),
 'greenjacket': P('緑の上着の案内係', 'Airport guide', 'm', 'n153h114-guide', '迷った人をさがすのが生きがい。先に言い当てる', '空港の案内係(男・緑の上着)'),
 'customs': P('税関の係官', 'Customs officer', 'm', 'n139h114-sec_n1', 'まじめな顔で家族の話をする。かばんを閉めるのは苦手', '税関の係官(男・緑の制服)'),
 'busdriver': P('空港バスの運転手', 'Bus driver', 'm', 'n1218h201-l_cab', '空がじまん。急がない。街を友だちのように話す', '空港急行バスの運転手(男・シャツとベスト)'),
 'sketcher': P('絵をかく学生', 'Student', 'f', 'n1217h154-m_forum', '建物が好きで、飛行機には乗らない。人を絵に入れてしまう', '建物をかく学生(女・スケッチブックとえんぴつ)'),
 'sandwich': P('サンドイッチの店員', 'Sandwich shop staff', 'f', 'n1218h154-n_brk', '手が止まらない。おばあちゃんの言葉を引く', 'サンドイッチの店員(女・エプロンとぼうし)'),
 'metroman': P('地下鉄の駅の係', 'Metro staff', 'm', 'n1217h154-m_metro', '同じこまりごとを毎日助ける。のんびりした冗談', '地下鉄の駅の係(男・鍵の束)'),
 'lostdesk': P('荷物の窓口の係', 'Lost bag desk', 'f', 'n147h114-cust', '心配を先回りして笑いに変える。かばんを人のように話す', '荷物の窓口の係(女・制服・受話器)'),
 'churrero': P('チュロスの店員', 'Churros shop staff', 'm', 'n1217h185-f_tbill', 'カップ洗いから上がった職人。早口で無愛想、でも自分の味に誇り', 'サン・ヒネスの店員(男・白い上着・うでに皿を何枚も)'),
 'nightwaiter': P('夜の給仕', 'Night waiter', 'm', 'n1217h118-f_checkout', '空いたいすを見つけるのが喜び。夜の客みんなの味方', '夜の給仕(男・白いシャツと黒いベスト)'),
 'oldregular': P('年配の常連さん', 'Old regular', 'm', 'n254h154-a_flea', '40年同じいす。写真にのるのが夢。おだやかで茶目っ気', '年配の常連(男・ぼうしと新聞)'),
 'fruitman': P('果物屋の主人', 'Fruit shop owner', 'm', 'n1217h118-f_fruit', '果物を選ぶのは芸術。さわると怒る。おまけが好き', '果物屋の主人(男・エプロン・リンゴと布)'),
 'cheeselady': P('チーズ屋のおかみさん', 'Cheese shop owner', 'f', 'n1218h118-l_belem', '天井の足音に合わせて切る。上の生徒たちが心配', 'チーズ屋のおかみさん(女・白い前かけ・大きな包丁)'),
 'mochibuyer': P('もちを見ていた人', 'Local shopper', 'f', 'n1218h154-l_card', '娘の誕生日でてんてこまい。何でも人やまくらにたとえる', '買い物中の人(女・買い物かご)'),
 'front': P('ホテルのフロント', 'Hotel front desk', 'm', 'n1217h107-z_checkout', '3代続くホテルの人。古い格と、かくれたユーモア', 'エンペラドールのフロント(男・黒の上着・鍵)'),
 'roomservice': P('ルームサービスの係', 'Room service', 'f', 'n1219h154-s_bfast', '風とナプキンのたたかいを楽しむ。朝から笑わせる', 'ルームサービスの係(女・朝食のワゴン)'),
 'nightman': P('フロントの若い人', 'Front desk clerk', 'm', 'n1218h118-l_out', 'フロントと絵の係のかけもち。いつも走っている', 'フロントの若い人(男・腕まくり・脚立)'),
 'pradoguard': P('プラドの監視の人', 'Museum guard', 'm', 'n1218h154-n_church', 'しずかな声。同じ絵を何年も見ている。腰が痛い', 'プラドの監視の人(男・紺の上着・すみのいす)'),
 'reinaguard': P('レイナの監視の人', 'Museum guard', 'f', 'n1218h118-l_fmuseum', '妹がプラドにいる。悲しい絵の前の人を見守る', 'レイナ・ソフィアの監視の人(女・黒い上着)'),
 'lineneighbor': P('列の前の人', 'Woman in line', 'f', 'n1218h116-l_hill', '毎週1枚だけ絵を見る。自分のいすを持ってくる', '列の前の年配の人(女・折りたたみのいすと水筒)'),
 'boatman': P('ボートの切符売り場の人', 'Boat ticket staff', 'm', 'n1217h123-z_boat', '池から目がはなせない。あやまって笑え、が口ぐせ', 'ボートの切符売り場の人(男・ポロシャツ・笛)'),
 'parkguide': P('公園の人', 'Park staff', 'f', 'n1218h185-l_park', 'がっかりした顔を見つける名人。静かな日が好き', '公園の人(女・作業着・ほうきと落ち葉)'),
 'sunsetman': P('夕日を待つ人', 'Man with a camera', 'm', 'n1217h201-m_keyhole', '毎晩同じ写真。でも毎晩ちがう、と信じている', '夕日を待つ人(男・カメラ)'),
 'antiques': P('古道具屋の主人', 'Antique seller', 'm', 'n1217h170-m_mouth', '売るより話したい。物を「この子」とよぶ', '古道具屋の主人(男・ベスト・青いガラスびん)'),
 'violetlady': P('すみれのあめの店の人', 'Violet candy shop staff', 'f', 'n1217h154-f_goethe', 'うわさは小声で。最後に「だれにも言ってない」', 'ラ・ビオレタの店の人(女・紫のスカーフ)'),
 'counterman': P('イカのサンドの店員', 'Squid sandwich staff', 'm', 'n1217h116-m_trat', 'ことばは短いほどいい。ソースはぜったいなし', '立ち食いの店の人(男・白い前かけ・細長いパン)'),
 'stadiumfan': P('スタジアムの案内係', 'Stadium guide', 'm', 'n1217h116-m_guide', '声をなくすほどの応援好き。芝生の前では黙る', 'スタジアムの案内係(男・首から名札・マークなし)'),
 'tablaohost': P('フラメンコの店の案内係', 'Flamenco host', 'f', 'n1217h185-f_night', 'ささやき声。ぶたいを神聖な場所のように話す', 'フラメンコの店の案内係(女・黒いドレス)'),
 'checkin': P('チェックインの係員', 'Check-in staff', 'f', 'n1218h154-l_front', '行き先を聞くたびに、自分も旅した気分になる', 'チェックインの係員(女・制服・会社のマークなし)'),
 'security': P('保安検査の係員', 'Security staff', 'm', 'n1221h177-b_gchange', 'ひと言ずつ話す。あめをもらおうとする', '保安検査の係員(男・手ぶくろ)'),
 'linestaff': P('保安検査の列の係', 'Security line staff', 'f', 'n262h133-hnd_security', 'みんなが長い列に並ぶのが、ふしぎでならない', '列の係(女・制服・画面を指さす)'),
 'gourmet': P('食べものの店の主人', 'Food shop owner', 'm', 'n1218h118-l_market', '生ハムを敬う。持ち出せない決まりに胸を痛める', '食べものの店の人(男・黒い前かけ・細いナイフ)'),
 'gatelady': P('編み物をする旅行者', 'Traveler', 'f', 'n1218h154-n_lib', '孫に会いに行く。編み目を数えて画面を見のがす', '搭乗口の旅行者(女・青い編み物)'),
}

FRIEND = dict(name='Lucia', g='f', art='n1218h118-l_nata', head=118, look='友達ルシア(女・まとめ髪・前かけ・足もとはおどりのくつ)',
 sig=("Clap first, think later. That's my rule!", "まず手をたたいて、考えるのはあと。それがわたしの決まり！"),
 ask=("Do you have a phone? I will send you my best clap.", "スマホある？いちばんいい手拍子を送るね。"),
 bye_jp='チョコレートを、あつくしておくね。', nice=("Thank you. I will remember your chocolate.", "ありがとう。あなたのチョコレート、忘れません。"),
 react=[("Yes! You are number one in my phone now.", "やった！スマホの1番に入れたよ。"), ("Of course! My feet are dancing already.", "もちろん！もう足がおどってる。"), ("Oh, that is the best tip ever! Here is my number.", "わあ、最高のごほうび！これが番号ね。")],
 persona="Lively and honest. Dances flamenco in the morning and makes hot chocolate at night. Says 'Hola' and laughs at her own mistakes.",
 chat=dict(msgs=["Hola! It is Lucia from Madrid. I am in Lima now!", "Tonight I dance in a small square. Come and clap with me!", "Oh, and take a coat. The evening here is gray and damp. If someone says Are you cold, say: A little, thank you!"],
   cands=["I will come and clap!", "Thank you! I have a coat.", "A little, thank you!"],
   react=[(['clap', 'dance', 'fun'], "Yes! Loud hands, please!"), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Great! See you at the square!"), (['coat', 'cold', 'thank', 'thanks'], "Good. Dancers need warm friends!")],
   dflt="Ha ha! See you tonight!", bye="I'll keep the chocolate hot.", afterT="You took a coat, right? Smart!", afterE="Thank you for clapping! My feet were so happy."),
 reunion=dict(
  hi=[("Hola! It's me, %s! Look, no chocolate on my shoes today!", [("Lucia! I know that voice!", "And I know those shoes!"), ("You look great!", "It's the new shoes!"), ("Clap, clap!", "Ha! You remembered my rule!")]),
      ("I heard your voice, and my feet stopped. It's %s!", [("Your feet know me?", "They know everybody nice!"), ("Hola, Lucia!", "Hola! Give me a big hello!"), ("Are you dancing today?", "Always. Even in line!")]),
      ("King! %s from Madrid! Do I still smell like churros?", [("A little, and I like it!", "Ha ha! It never washes out."), ("No, like flowers!", "Liar! But thank you."), ("Now I am hungry!", "Me too! Always!")])],
  ask=[("Did you dance anywhere on your trip?", [("Only in my room.", "That counts! Best stage in the world."), ("Not yet.", "Then tap one foot. There, you started!")]),
       ("What was the loudest place today?", [("The market!", "Markets are music, right?"), ("Lulu!", "Ha! She has a big voice for a small robot.")]),
       ("Are your feet tired?", [("Yes, very tired.", "Put them up on a wall. Dancer's secret."), ("No, I am fine.", "Then you can carry my bag!")])],
  bye=[("Clap first, think later. That's my rule! See you!", "I will! Bye, Lucia!"), ("I have to run. My teacher hates late feet!", "Run! Good luck!"), ("Hasta luego! Keep your hands loud!", "Hasta luego!")]),
)
# マドリードに遊びに来ている友達(本編のホノルルの友達)。次の町からは、前の町の友達が来る
VISITOR = dict(name='Leilani', city='Honolulu', trouble_at='train1', trouble_who='Bus driver', trouble_art='n1218h201-l_cab', event_at='x_boat',
 chat=dict(msgs=["Aloha! It is Leilani from Honolulu. I am in Madrid now!", "Today we breathe on the grass in the big park. Easy and slow. Come and join us!", "Please keep your bag closed on the way. If someone says it is open, say: Thank you for telling me!"],
   cands=["I would love to join!", "Thank you! I will come.", "Thank you for telling me!"],
   react=[(['easy', 'slow', 'relax', 'grass'], "Yes. Just breathe and move a little."), (['love', 'join', 'come', 'sure', 'yes', 'ok', 'okay', 'great'], "Wonderful! See you on the grass!"), (['thank', 'thanks', 'bag'], "You are welcome!")],
   dflt="Ha ha, nice! See you in the park!", bye="Remember to breathe deeply!", afterT="Your bag is closed now. Safe and smart!", afterE="Thank you for breathing with me. Even trees rest here!"))
FRONT_LETTER = ("One more thing, sir. A letter came for you. By real post.", "もうひとつ、キングさま。お手紙が届いております。本物の郵便で。", "It is my pleasure. Paper is always welcome here.", "どういたしまして。紙のお手紙は、いつでも大歓迎でございます。")

LOCAL_FIN = {'bye': ["Hasta luego!", "Adiós!"]}
BREAK = [('shop1', 'nokanpe', [1]), ('hotel1', 'nokanpe', [0]), ('dep_checkin1', 'nokanpe', [0]), ('dep_gate1', 'nokanpe', [4])]
NAMES = dict(person='Lucia', place='Spain / Peru / Gran Vía / Andes / Europe / Egypt', brand='Rodilla', people='Spanish', local='hola / gracias / adiós / hasta luego / churros / churro / porras / mochi / dorayaki / calamares / olé / café con leche / cortado / flamenco')
DREAM_TIP = ('In Spain, people often start with one word: "Hola!" You can say it in the morning and at night.', 'スペインでは、ひとこと「オラ！」から始まることが多いよ。朝でも夜でも使えるんだ。')
FACTS = ["At Madrid Airport, gate changes are not announced. You look at the screens.",
         "In the Prado Museum, photos are not allowed in the rooms. In the Reina Sofia, photos without flash are okay.",
         "At a churros shop called San Gines, the doors stay open all night on weekends."]
FACT_SRC = ['https://www.aena.es/es/adolfo-suarez-madrid-barajas/servicios-del-aeropuerto/categorias-y-terminales/zona-de-salidas.html', 'https://museodelprado.es/en/visit/regulations', 'https://www.esmadrid.com/en/node/68013']
STAYREF = dict(t24='Twenty-four hours here first, please. Come back after {T}. Madrid is better slowly.', arr='You have just landed! Your ticket needs one full day here. Go and eat something.',
               tom='Not today. Your flight is tomorrow. Tonight, the city is yours.', later='Not yet. It is too early for your flight. Have a chocolate first!', again='Still not today. You really like airports!')

TEACHERS = dict(
 f=dict(name='Abbi', voice='en-GB-AbbiNeural', trait='早起きで、街歩きが大好き', **{'from': 'England'}, line=[
   "Hello! I'm Abbi. Mind the chalk, it gets everywhere.", "I'm from England, but I stayed here for the sun. And you?", "Japan! Then you know how to stand in a line. So do I!",
   "Around the world? Then tell me everything you ate.", "Lovely. Pick a doing word first, then the rest will follow.", "Off you go. Tell the city I said hello!"]),
 m=dict(name='Ethan', voice='en-GB-EthanNeural', trait='物静かな本好き。短い文をほめる', **{'from': 'England'}, line=[
   "Ah, hello. I'm Ethan. Sorry about the books on the chair.", "I'm from a small town in England. Where did you start?", "Japan. I'd like to sit in a quiet garden there one day.",
   "The whole world? I only got as far as this chair.", "Good. Short sentences are my favourite kind.", "Come back when you have a new story. Even a tiny one."]))

# (語, 絵が無いときの絵文字, 形, 組, 日本語の意味=報告用)
WORDS = [
 ('chin', '🧔', 'a', 'A', 'あご'), ('sleeve', '👕', 'a', 'A', 'そで'), ('wool', '🧶', 'mass', 'A', '羊毛・毛糸'), ('pillow', '🛏️', 'a', 'A', 'まくら'), ('slice', '🍰', 'a', 'A', 'ひと切れ'), ('nail', '🔨', 'a', 'A', 'くぎ'), ('wind', '🌬️', 'mass', 'A', '風'),
 ('violets', '🪻', 'pl', 'B', 'すみれ'), ('goosebumps', '🐔', 'pl', 'B', '鳥はだ'), ('hammer', '🔨', 'a', 'B', 'かなづち'), ('medicine', '💊', 'mass', 'B', '薬'), ('storm', '🌩️', 'a', 'B', 'あらし'), ('crowd', '👥', 'a', 'B', '人ごみ'), ('skin', '✋', 'mass', 'B', 'ひふ・はだ'),
 ('saffron', '🌺', 'mass', 'C', 'サフラン'), ('oars', '🚣', 'pl', 'C', 'オール(こぐ道具)'), ('column', '🏛️', 'a', 'C', '柱'), ('marble', '⬜', 'mass', 'C', '大理石'), ('rumor', '🗣️', 'a', 'C', 'うわさ'), ('strips', '🍖', 'pl', 'C', '細長い切れ'), ('wheels', '🛞', 'pl', 'C', '車輪'),
 ('kettle', '🫖', 'a', 'D', 'やかん'), ('knitting', '🧣', 'mass', 'D', '編み物'), ('scream', '😱', 'a', 'D', 'さけび声'), ('bite', '😋', 'a', 'D', 'ひと口'), ('drawing', '✏️', 'a', 'D', 'えんぴつの絵'), ('neighbor', '🏘️', 'a', 'D', 'おとなりさん'), ('circles', '⭕', 'pl', 'D', '輪・まる'),
]
DRINKS = [('a cafe con leche', 'cafe con leche', '☕'), ('a cortado', 'cortado', '☕'), ('a hot chocolate', 'hot chocolate', '🍫')]
CAFE_SAY = [("Hola! Tell me, what will it be?", "Here. One {d}. Careful, it is hot.", "And the {d}? Good, no?", "Of course it is. Until next time."),
            ("You again! That is good. What today?", "One {d}. I made this one myself.", "Better than last time? Be honest.", "Ha. I like honest people."),
            ("I saw you from the door. The same as always?", "One {d}, for my two regulars.", "Quiet today, yes? I put it extra full.", "Go, go. The street is waiting for you.")]
MENU_Q = "So, what comes next?"
ACK = ["Oh, lovely!", "Really? Go on.", "How funny!", "I would do the same.", "That sounds like Madrid!", "Well said.", "Ah, I see it now.", "Good for you!"]
TOPICS = ["How many churros did you eat today?", "Did you eat dinner very late here?", "Which painting did you look at the longest?", "Did you row a boat in the park?", "What did you hear from your window?",
          "Do you sleep in the afternoon?", "What did you find at the old market street?", "Did you clap at a show?", "Which door in this city would you open?", "What did the sky look like today?"]

STALK = dict(
 sets={2: [('hello', "Is it always this full?", "Always. Except when I need a chair.", "Ha ha! You can share this table."), ('seat', "Can I sit here?", "Sit, sit. The chair is lonely.", "Thank you. Hello, chair!")],
       3: [('tips', "How do you eat this?", "Dip it, count to two, and eat.", "One, two... mmm!"), ('local', "Where do you go on Sundays?", "Nowhere. I sit in the sun.", "That sounds perfect."), ('weather', "Is it cold for you today?", "Cold? I have three sweaters on!", "I can only see one!")],
       4: [('wait', "Did you wait long?", "Long enough to make a new friend.", "Where is your friend now?"), ('praise', "I like your scarf.", "My aunt made it. It is as long as she talks.", "She must talk a lot!"), ('hello', "Good day so far?", "I lost my keys and found a coin.", "So you are even!"), ('place', "What is that song?", "My neighbor. He practices here.", "He is getting better!")],
       5: [('place', "What are they shouting about?", "Football. Or lunch. It sounds the same.", "Who is winning?", "The one with the bread.", "Then I want his team!"),
           ('weather', "How can you wear a coat in the sun?", "The sun lies in winter. My grandmother said so.", "My grandmother said the same!", "All grandmothers have one big book.", "And they never let us read it!"),
           ('tips', "What should I not miss here?", "Doing nothing on a bench.", "Is that famous?", "It should be. Bring some bread.", "For me, or for the birds?"),
           ('local', "Do you live near here?", "Upstairs. I hear every cup.", "Doesn't it wake you up?", "Silence wakes me up.", "I will talk louder, then!")],
       6: [('hello', "You look happy today.", "My son called. He never calls.", "What did he say?", "He asked how to cook rice.", "That is love!"),
           ('tips', "What are you reading?", "A map of old street names.", "Did the names change?", "Yes, but my feet use the old ones.", "Can you teach me one?"),
           ('weather', "Do you like the rain?", "Only from a cafe, like this.", "With hot chocolate?", "Now you talk like a local!", "I learned it here!"),
           ('local', "What is the best time of day?", "Now. The light turns to honey.", "I want to take a photo.", "Don't. Just look for a minute.", "You are right. It is beautiful.")]},
 close="Good talking to you. Hasta luego!",
 bye=["Enjoy my city. Slowly!", "You ask good questions. Bye!", "Say hello to the big park for me!", "Next time, the chocolate is on you!", "Well, my bench is calling me!"],
 first_ft=("Ah, the traveler! Sit, sit.", "Thank you! Just for a while."),
 talk={2: [(["So, first time in Madrid?", "So we share a table now. Is it your first time in Madrid?"], "Yes. I came yesterday."), ("Yesterday! And did you sleep, or did you walk all night?", "I walked. The streets were full of people."), ("Of course. We go home when the bread is ready. What will you do today?", "I want to see a painting and then sit in the park.")],
       3: [(["You dip like a local now! Did you go to the park?", "In the sun, with my eyes closed. Did you go to the park?", "They are all under this one! Did you go to the park?"], "Yes. We rowed a boat in circles."), ("Circles! Everybody makes circles. And the painting?", "It was so big. I forgot to breathe."), ("That happens. Did you take a photo?", "No photos there. I kept it in my head.")],
       4: [(["She went home. But look, now you are here! What did you buy?", "Every Sunday, for three hours! So, what did you buy here?", "Ha! Yes, a good day. And you, what did you buy?", "Slowly! He learned one new note this month. What did you buy here?"], "An old blue bottle from the street market."), ("With a story, I hope.", "Yes, a long one. The bottle was free, almost."), ("Ha! That man sells stories. Where do you go next?", "To Peru. It is a very long flight."), ("Then eat well today. Planes have no churros.", "I will. I will put some in my pocket!")]})
TROUBLE = []
CITY_ASK = [("Did you see the big painting in the museum?", [("Yes, I stood there a long time.", "Me too! My feet still hurt."), ("Not yet.", "Go in the evening. It can be free.")]),
            ("Did you eat dinner very late here?", [("Yes, so late!", "I fell asleep in my soup!"), ("No, I was too hungry.", "Same here. I eat twice!")])]
TRIP = dict(air_in='', air_out='Iberia', day_in='Madrid. Chocolate, a market, and a long night.', day_out='Madrid. A long flight to Lima today.', line='Madrid. Slowly, slowly.',
            night=['We walked under a wave of bamboo. Hello, Madrid!', 'The street sang us to sleep.'], album=['We came to Madrid.', 'We had a whole day under a very big sky.'])
STAMP = ['#f2c36a', '................', '.....rrr........', '....rrkrr.......', '....rkkkr.......', '.....TTT........', '.....TTT...o....', '....rrrrr.o.....', '...rrrrrrr......', '..rrwrrrwrr.....', '..rrrrrrrrrr....', '.rrwrrrrwrrrr...', 'tttttttttttttttt']
NEXT_LETTER = dict(c='Lima', f='the sandwich shop by the sea cliff', t="Hello, King and Lulu!\nI hear you are flying to Lima.\nThe sky here is gray, but the food is full of color.\nLeave some room in your stomach. I will save you a warm sandwich!",
                   j="キング、ルル、こんにちは！\nリマへ飛んでくるって聞いたよ。\nこっちの空は灰色だけど、食べものは色とりどり。\nおなかをすかせておいで。あたたかいサンドイッチをとっておくね！", jf='海の崖のそばのサンドイッチ屋より')
PRAISE = ("You speak without fear now. That is how we do it here!", "もう、こわがらずに話しているね。それがここのやり方だよ！")
CARL = dict(genre='思い出', item='letter', look=['💌', 'A LOVE LETTER'], ja='奥さんとの思い出（マドリードの広場）', have='My wife wrote this one in Madrid. Will you read it?',
            paper=['My dear, we got lost again today.', 'You asked five people. They pointed five ways.', 'So we sat down and shared one cup of chocolate.', 'It was the best wrong street of my life.', 'Let us get lost again tomorrow.'],
            thanks=[['smile', 'Five people, five ways! Yes... I remember that street.'], ['smile', 'The best wrong street of my life. Thank you for reading it.']])
MUSIC = ('nylon', 'pluck', 'clapsticks', 'ナイロン弦のギターと、手拍子のような乾いた音')
VOICE_INTRO = '専用ロケールなし → 代替：en-GB＋en-IE'
VOICE_ROWS = [('入国審査官', 'en-GB-NoahNeural', '男・落ち着いた'), ('空港係員', 'en-GB-OliviaNeural', '女・中堅'), ('ホテル受付', 'en-GB-OliverNeural', '男・中堅'), ('カフェ店員', 'en-IE-ConnorNeural', '男・中堅'), ('タクシー運転手', 'en-GB-ElliotNeural', '男・中堅'), ('店員', 'en-GB-HollieNeural', '女・中堅')]
VOICE_STD, VOICE_LOCAL = ('en-GB', 'en-US', 'en-AU', 'en-CA'), ('en-GB', 'en-IE', 'en-NZ')

# ---- 先生とのフリートーク(試作2の形: talkq1228_data.py の行の書き方) ----
TALKQ = dict(f='''You found your way back! I was just wiping the board.|There you are. I walked past your hotel this morning.|Oh, lovely.|Now I want to go, too.|That made my morning.
I walked the big street before the sun came up. ;; Which street *did* you *walk* down first? ;; I walked down a small street./I walked down the big street./I walked down a sunny street. ;; You walked down {a nice street} last time. *Did* you *go* further today? ;; Yes, I went further today. ;; and I got lost
Someone was frying churros under my window! ;; What *did* you *dip* in your chocolate? ;; I dipped a churro./I dipped some bread./I dipped my finger. ;; You dipped {something} in your chocolate. *Did* you *order* it again? ;; Yes, I ordered it again. ;; because it was so good
I sat under a tree in the park and drew a duck. ;; What *did* you *draw* when you were small? ;; I drew animals./I drew my house./I drew trains. ;; You drew {things} when you were small. *Did* you *draw* anything here? ;; Yes, I drew a tree. ;; but it was not very good
The market street was so full that I walked sideways! ;; What old thing *did* you *pick* up at a market? ;; I picked up an old cup./I picked up an old key./I picked up an old book. ;; You picked up {something old} at a market. *Did* you *bring* it with you? ;; Yes, I brought it with me. ;; so my bag is full
Dinner here starts when I want my bed! ;; When *do* you *eat* dinner at home? ;; I eat dinner early./I eat dinner late./I eat dinner at seven. ;; You told me about dinner at home. *Did* you *eat* late last night? ;; Yes, I ate late last night. ;; and I was very hungry
A dancer's shoes were still in my ears this morning. ;; What sound *did* you *love* in this city? ;; I loved the guitar./I loved the dancer's shoes./I loved the bells. ;; You loved {a sound} in this city. *Did* you *hear* it again? ;; Yes, I heard it again. ;; and I clapped
My neighbour kissed both my cheeks. I nearly dropped my bread! ;; How *do* you *greet* your friends at home? ;; I greet them with a bow./I greet them with a wave./I greet them with a smile. ;; You showed me how you greet your friends. *Did* you *greet* someone here? ;; Yes, I greeted a waiter. ;; but I was shy
One small rule in this building. We speak softly on the stairs after lunch. ;; Where *do* you *rest* after lunch? ;; I rest in my hotel./I rest in the park./I rest in a cafe. ;; It was quiet on the stairs last time. *Did* you *rest* after lunch today? ;; Yes, I rested after lunch. ;; so I feel fresh''',
 m='''Ah, good. The quiet chair is still yours.|Hello again. I kept the page.|That is a good short sentence.|I will think about that tonight.|Well put.
A man read his newspaper to his dog this morning. ;; What *did* you *watch* from a bench? ;; I watched the people./I watched a dog./I watched the birds. ;; You watched {someone} from a bench. *Did* you *sit* there again? ;; Yes, I sat there again. ;; and it was peaceful
I have a book that smells of rain. ;; What book *do* you *keep* by your bed? ;; I keep a comic book./I keep a story book./I keep a cook book. ;; You keep {a book} by your bed. *Did* you *open* it this week? ;; Yes, I opened it this week. ;; because it helps me sleep
I got lost behind the big square. It was the best part of my week. ;; Where *did* you *get* lost this week? ;; I got lost in the station./I got lost in a museum./I got lost near the square. ;; You got lost last time. *Did* you *find* the way today? ;; Yes, I found the way today. ;; but it was fun
There is a painting here that looks back at you. ;; What painting *do* you *remember*? ;; I remember a girl with a dog./I remember a dark painting./I remember a big blue painting. ;; You remembered {a painting}. *Did* you *visit* it again? ;; Yes, I visited it again. ;; because it was beautiful
I wrote a postcard to my sister, and forgot to send it. ;; Who *do* you *write* letters to? ;; I write to my mother./I write to my friend./I write to nobody. ;; You told me who you write to. *Did* you *send* a card from here? ;; Yes, I sent a card. ;; and I wrote about you
The chestnut man gave me one more than I asked for. ;; What *did* someone *give* you here? ;; Someone gave me a map./Someone gave me a smile./Someone gave me a chair. ;; Someone gave you {something} here. *Did* you *say* thank you? ;; Yes, I said thank you. ;; so I was happy
I only learned to cook one thing in this city. An egg and potato dish. ;; What *can* you *make* with eggs? ;; I can make an omelette./I can make fried rice./I can make a cake. ;; You can make {something} with eggs. *Did* you *cook* it for someone? ;; Yes, I cooked it for my family. ;; but it was too salty
Please, the books here have one rule. We put them back with the title facing out. ;; What book *did* you *choose* at a shop? ;; I chose a travel book./I chose a small book./I chose a picture book. ;; I told you the rule about the books. *Did* you *put* one back today? ;; Yes, I put one back. ;; so the shelf is tidy''')
TALK_KEEP = 'churro churros painting guitar omelette comic newspaper bench key plate tortilla duck drum squid'
TALK_PAST = 'dip:dipped draw:drew pick:picked greet:greeted rest:rested love:loved'
TALK_NOD = dict(f='uk', m='soft')

# ---- 前の町・次の町(名前だけ)。prev2=2つ前 prev=1つ前(乗り継ぎ) next=次 ----
NEIGHBORS = dict(prev2=('ロヴァニエミ', 'Rovaniemi', 25.83, 66.56), prev=('ヘルシンキ', 'Helsinki', 24.96, 60.32), next=('リマ', 'Lima', -77.11, -12.02), air='Finnair')
THIS_LETTER = dict(c='Madrid', f='the chocolate shop in the little lane', t="Hello from Madrid!\nPeople here eat dinner very late.\nSo please sleep on the plane!\nI will keep the chocolate warm for you.",
                   j="マドリードから、こんにちは！\nこの町の人は、夜ごはんがとてもおそいよ。\nだから、飛行機で寝ておいてね！\nチョコレートは、あたたかくしておくよ。", jf='小さな路地のチョコレート屋より')

# ルルのおっちょこちょい(後半の町は2つ。寄り道の場面の、選択のない番のあと)
CLUMSY = [('x_prado', 3, 'I stood very still. Somebody tried to read my label.'), ('x_boat', 3, 'I said sorry to a duck. Just to be ready.')]
