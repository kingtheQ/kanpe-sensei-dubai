# -*- coding: utf-8 -*-
"""リマ(新しい町 2)の設定。会話は nc_lim.txt。事実の出典と確認日は research/lima.md(末尾の追記も)。"""
CITY = dict(code='lim', page='lima', iata='LIM', ja='リマ', en='Lima', nat='ペルー', land='Peru', tz='America/Lima', lat=-12.02, lon=-77.11,
            T=[23, 24, 23.5, 21.5, 19.5, 18, 17, 16.5, 17, 18, 19.5, 21.5], H=[80, 79, 80, 82, 84, 84, 84, 84, 84, 82, 81, 80],
            ico='🌊', hotel=(260, 'USD'), map=['#d5d6cf'])

PLACES = {
 'simmig1': dict(name='入国審査', ico='🛂', tip=['入国審査', '判子はない。記録はネットで見る'], amb='lounge'),
 'simmig2': dict(name='荷物の回転台', ico='🧳', tip=['荷物の回転台', 'なかなか出てこない荷物と、実況の人'], amb='lounge'),
 'squar': dict(name='食べ物の検査', ico='🥭', tip=['食べ物の検査', 'くだもの・種・花は、かならず申告'], amb='lounge'),
 'strain': dict(name='空港のバス', ico='🚌', tip=['空港のバス アエロディレクト', '料金は、降りる所で決まる'], amb='doh-street'),
 'slounge': dict(name='到着の出口', ico='🎈', tip=['到着の出口', '風船と看板で待つ、大家族'], amb='lounge'),
 'apt1': dict(name='2階の広場とタクシー', ico='🛺', tip=['2階の広場ペルスーヨとタクシー', 'ため息のお菓子・動かないタクシーのカフェ・認可タクシー'], amb='lounge'),
 'scafe': dict(name='アルテサノ・カフェ', ico='☕', tip=['アルテサノ・カフェ', 'クスコの豆・パンのかま・夕方のロンチェ'], amb='cafe'),
 'sshop': dict(name='メルカド・インディオ', ico='🧶', tip=['メルカド・インディオ', 'アルパカのセーター・鳴く焼き物・かばん'], amb='cafe'),
 'shotel': dict(name='カントリー・クラブ・リマ・ホテル', ico='🏨', tip=['カントリー・クラブ・リマ・ホテル', '部屋ごとの古い絵と、ゴルフ場の窓'], amb='room'),
 'sharbour': dict(name='遺跡と博物館', ico='🧱', tip=['遺跡と博物館', 'ラルコ博物館・本だなのピラミッド・毛のない犬'], amb='ath-street'),
 'sbridge': dict(name='崖と橋', ico='🌉', tip=['崖と橋', 'ため息橋・崖のサンドイッチ屋・パラグライダー'], amb='hnl-sea'),
 'sbondi': dict(name='食べものと広場', ico='🍩', tip=['食べものと広場', 'セビーチェ・ピカロネス・猫の公園・中華街・夜の噴水'], amb='fra-street'),
 'scheck': dict(name='チェックイン', ico='🎫', tip=['チェックイン', 'クスコ行き・山の見える席'], amb='lounge'),
 'sexit': dict(name='保安検査', ico='🛃', tip=['保安検査', 'パソコンも飲み物も、入れたまま'], amb='lounge'),
 'sgate': dict(name='搭乗口', ico='🔌', tip=['搭乗口', 'ひとつだけのコンセントと、スマホのホテル'], amb='lounge'),
 'strs': dict(name='食べもの広場', ico='🥔', tip=['国内線の食べもの広場 リマ・ムンディアル', '黄色いじゃがいものカウサ'], amb='lounge'),
}
MODE_TITLES = dict(arr='入国・荷物・検査・バス', city='カフェ・市場・ホテル', dep='チェックインから搭乗口まで', opt='遺跡・崖と橋・食べもの・空港の寄り道')
GATE_MENU = ('Go through security', 'Ask about the big wall', 'The gates are just ahead. What will you do?')

# zone・tags は、道で会う人の話題の決まり(enc1227_data)と同じ
BGS = {
 'immig': dict(ja='入国審査', wall='#cfd6da', floor='#a9adaf', out=False, tr=True, zone='booth', tags='LG', look='ホルヘ・チャベス空港の新しいターミナル1階、入国審査。係官のいる窓口の列と、横に顔で開く自動ゲート。骨組みの見える高い天井、白い光。係官の机に、判子のない判子台'),
 'belt': dict(ja='荷物の回転台', wall='#c9d0d3', floor='#9fa3a4', out=False, tr=True, zone='hall', tags='XG', look='1階の荷物受け取り。長い黒いベルトの回転台(からっぽ)、荷物の出てくる小さな扉、カートの列、骨組みの見える天井'),
 'customs': dict(ja='食べ物の検査', wall='#d8dbd3', floor='#a8aaa4', out=False, tr=True, zone='booth', tags='G', look='荷物のあとの検査の台。銀色の長い台、荷物を見る機械、うしろの机にマンゴーがひとつ。くだものと種に×のついた絵の案内(文字は大きく描かない)'),
 'busstop': dict(ja='空港のバス乗り場', wall='#c3cbd0', floor='#a7a59f', out=True, tr=True, zone='stop', tags='GC', look='ターミナルの外、公式バス AeroDirecto の乗り場。灰色の空、大きなバスの前のドアと運転席、つかまり棒、遠くに車の列。バスの色とロゴは描かない(色は未確認)'),
 'arrhall': dict(ja='到着の出口', wall='#d3d8da', floor='#abaeae', out=False, tr=True, zone='hall', tags='XG', look='1階の到着の出口。すりガラスの自動ドア、柵のむこうに風船と花束と厚紙の看板を持った大家族、骨組みの見える高い天井'),
 'zoila': dict(ja='ソイラ・ドゥルセ（2階の広場）', wall='#efdcd6', floor='#b9a79e', out=False, tr=True, zone='airfood', tags='FXG', look='2階の広場ペルスーヨの、昔ながらのあまい物の店 Zoila Dulce。ガラスケースに、キャラメル色のクリームに白いメレンゲの小さなカップ、白い粉のクッキー、マーブルケーキ'),
 'jaguar': dict(ja='カフェ・ハグアル（2階の広場）', wall='#d9d2bf', floor='#aaa394', out=False, tr=True, zone='airfood', tags='FXG', look='同じ広場の Café Jaguar。三輪のモトタクシーを、そのままカウンターにしたカフェ。運転席とハンドル、荷台にコーヒーの機械、湯気の立つ鍋と薬草、レモン'),
 'taxilane': dict(ja='認可タクシーの乗り場', wall='#bfc8cd', floor='#9d9c97', out=True, tr=True, zone='stop', tags='GC', look='1階の出口の外、認可タクシーの専用の道。灰色の空、屋根の下の小さな受付台と無線機、順番を待つ人、道の角。車の会社のマークは描かない'),
 'cafe': dict(ja='アルテサノ・カフェ', wall='#e5cfae', floor='#a07a55', out=False, zone='cafe', tags='FMSX', look='ミラフローレスの Artesano Café。あたたかい広い部屋、木のカウンターに、紙でいれる道具・ガラスのサイフォン・茶色い焼き物の道具(Mupeco)、豆の麻ぶくろ'),
 'oven': dict(ja='アルテサノ・カフェ パンのかま', wall='#d9a878', floor='#946b48', out=False, zone='cafe', tags='FMSX', look='同じ店の、客席から見えるパンのかま。赤い火、木のへら、布の下で休ませた生地、棚に平たいパンと、うす紫がかった丸いパン'),
 'crafts': dict(ja='アルテサノ・カフェ 2階', wall='#e9d8bd', floor='#9d7750', out=False, zone='cafe', tags='FMSX', look='同じ店の2階の部屋。棚に各地の職人の人形・織った布・小さな焼き物(どれも実在の作品は写さない)、木の丸いテーブルにお茶とパンが3人分'),
 'market': dict(ja='メルカド・インディオ', wall='#d98f5c', floor='#a99478', out=False, zone='shop', tags='HX', look='ミラフローレスの Mercado Indio。小さな店が迷路みたいにつづく。色とりどりのセーターの山、織ったかばんがつるしてある、細い通路、はだか電球のあたたかい光'),
 'pots': dict(ja='焼き物の店', wall='#c9a27c', floor='#9c8465', out=False, zone='shop', tags='HX', look='同じ市場の焼き物の店。赤茶色のびんの棚。鳥・人の顔・カエルの形で、2つの胴が橋でつながった形(昔の物に似せた新しい品。実在の作品は写さない)。水さし'),
 'lobby': dict(ja='カントリー・クラブ・リマ・ホテル ロビー', wall='#e6d6b8', floor='#a5784f', out=False, zone='lobby', tags='XS', look='Country Club Lima Hotel のロビー。手描きのスペインのタイルのかべ、真ちゅうのシャンデリア、金の額の大きな古い絵(実在の作品は写さない)、濃い木のフロント、クリーム色の高い天井'),
 'rotunda': dict(ja='カントリー・クラブ・リマ・ホテル 丸い広間', wall='#e2cfa8', floor='#8f6a49', out=False, zone='lobby', tags='XS', look='ロビーのとなりの丸い広間。天井いっぱいのステンドグラス(2000枚以上)、黒いグランドピアノ、お茶とケーキの小さなテーブル、床に落ちる青・緑・黄色の光'),
 'room': dict(ja='カントリー・クラブ・リマ・ホテル Legacy Suite Golf View', wall='#e7dcc6', floor='#8a5f3f', out=False, zone='private', look='公式の部屋 Legacy Suite Golf View(50㎡)。高い天井、濃い色の木のキングベッドと机、あたたかい色の布と羽毛の寝具、居間と朝食の小さなテーブル、金の額の古い絵が1枚、窓の外は緑のゴルフ場と灰色の空、おくに大理石の浴室とジャグジー。※木とかべの色味は公式の写真で確認'),
 'larco': dict(ja='ラルコ博物館の入口', wall='#f0ece2', floor='#b49a78', out=False, zone='museum', look='Museo Larco の入口。白い古い屋敷、花のさく庭が見えるアーチ、リュックを預ける木の窓口と番号札の棚。おくの部屋に、天井まで棚にならんだつぼ(形だけ、実在の作品は写さない)'),
 'huaca': dict(ja='ワカ・プクヤーナ', wall='#c8ced0', floor='#c9a676', out=True, zone='sight', tags='PC', look='街の中の土のピラミッド Huaca Pucllana。日干しれんがを、棚の本のように立ててならべたかべ、7段の形、細い見学の道、すぐうしろにマンション、灰色の空'),
 'huacadog': dict(ja='ワカ・プクヤーナ 犬の広場', wall='#c5cccd', floor='#c2a47c', out=True, zone='park', tags='PC', look='遺跡のわきの小さな広場。低い土のかべ、木のベンチ、毛のない灰色の犬が毛糸のセーターを着てすわっている、うしろにピラミッドとマンション'),
 'bridge': dict(ja='ため息橋（バランコ）', wall='#c1cbd2', floor='#a98a63', out=True, zone='bridge', tags='VPCWT', look='バランコの Puente de los Suspiros。新しくなった木の床と手すりの細い歩道橋、昔の形の街灯、橋のたもとの小さな広場、色のちがう古い家、緑の谷'),
 'cliffshop': dict(ja='ラルコマルのサンドイッチ屋', wall='#cfdbe0', floor='#a59b8c', out=False, zone='eatshop', tags='FXG', look='崖に作られた商店街 Larcomar の中のサンドイッチ屋。カウンター、つるしたハム、玉ねぎの山、太いフライドポテト、大きなガラスのむこうに灰色の海と雲(店の名前・ロゴは描かない)'),
 'cliffpark': dict(ja='崖の上の公園', wall='#c4ced4', floor='#86a565', out=True, zone='park', tags='PWC', look='ミラフローレスの崖の上、パラグライダーの飛び立つ芝生。広げた色あざやかな布、だらりと下がった旗、海と灰色の空、遠くに崖ぞいの街'),
 'lamar': dict(ja='ラ・マル', wall='#cfe0dc', floor='#b89a72', out=False, zone='eat', tags='FXV', look='昼だけのセビーチェの店 La Mar。竹の天井のすきまから日がもれる、半分外のような広い席。青い皿に白身魚・紫玉ねぎ・ライム、にぎやかな相席'),
 'kennedy': dict(ja='ケネディ公園の屋台', wall='#c6ccc9', floor='#a99f8f', out=True, zone='foodstall', tags='FX', look='ケネディ公園のピカロネスの屋台。大きな油のなべ、細い輪の揚げ菓子、みつのつぼ、小さないす、うしろに花だんと木'),
 'catpark': dict(ja='ケネディ公園の花だん', wall='#bfcfc4', floor='#9c9a86', out=True, zone='park', tags='PC', look='ケネディ公園の花だんと木かげ。花のあいだに、オレンジ色・黒・白の猫たち、水の皿、低い柵、ベンチ'),
 'capon': dict(ja='中華街 カポン通り', wall='#cdbfae', floor='#a8513f', out=True, zone='street', tags='HGCT', look='中華街 Calle Capón。名前を彫った赤れんがの歩行者の道(名前は読めない形で)、赤と金の大きな門、干支の動物の絵、食堂の赤い提灯、灰色の空'),
 'fountain': dict(ja='夜の噴水の公園', wall='#2c3b63', floor='#4b5268', out=True, zone='park', tags='PCT', night=True, look='夜の Circuito Mágico del Agua。光る水のかべが丸い輪になった迷路の噴水、青・紫・金の光、水のアーチの道、ぬれた石の床'),
 'checkin': dict(ja='チェックイン（3階）', wall='#d6dbdc', floor='#aeb1b0', out=False, tr=True, zone='hall', tags='LXG', look='3階の出発階。長いチェックインのカウンター、荷物をのせる台、骨組みの見える高い天井、大きな窓と灰色の空(会社のマークなし)'),
 'security': dict(ja='保安検査', wall='#d3d8da', floor='#a3a6a7', out=False, tr=True, zone='booth', tags='LG', look='新しい保安検査。大きな白い立体の検査機がずらり、長い台、トレーの中に閉じたままのかばん'),
 'wall': dict(ja='国内線と国際線のかべ', wall='#dcdfda', floor='#a8aaa5', out=False, tr=True, zone='hall', tags='LXG', look='検査のあとの通路のまん中に立つ大きな白いかべ。右と左に分かれる通路、動く歩道、大きな案内の画面(文字は読めない形で)'),
 'foodhall': dict(ja='リマ・ムンディアル（国内線）', wall='#dcc79f', floor='#a99c88', out=False, tr=True, zone='airfood', tags='FXG', look='国内線の側の食べもの広場 Lima Mundial。ガラスケースに、黄色いじゃがいもを重ねた小さなカウサ、ライム、アボカド、にぎやかなカウンターの列(店のロゴなし)'),
 'gate': dict(ja='搭乗口', wall='#d2d8d9', floor='#a6a9a8', out=False, tr=True, zone='hall', tags='SXLG', look='国内線の搭乗口の待合。いすの列、太い柱の足もとにひとつだけのコンセントとタコ足の線、床に一列にならんだスマホ、窓の外の飛行機(会社のマークなし)と灰色の空'),
}

def P(ja, en, g, art, mood, look): return dict(ja=ja, en=en, g=g, art=art, mood=mood, look=look)

PEOPLE = {
 'linehelp': P('入国の列の係員', 'Line staff', 'f', 'n1218h154-n_gateag', '速いゲートにまちがえて並ぶ人を、毎日助ける。機械より人のほうがいい、と本気で思っている', '入国の列の案内の人(女・制服・片手を上げている)'),
 'officer': P('入国審査官', 'Passport officer', 'm', 'n262h118-hnd_immig', '短くて事務的。でも昼ごはんにはうるさい。もうない判子を、右手がまだおぼえている', '入国審査官(男・紺の制服・空の判子台の前)'),
 'bagwaiter': P('荷物を待つ人', 'Man waiting for a bag', 'm', 'n1218h154-n_bridge', '待ち時間を、何でもサッカーの中継にしてしまう。自分の荷物はいつも最後', '荷物を待つ人(男・上着・手をマイクみたいににぎる)'),
 'fruitofficer': P('食べ物の検査の係', 'Food check officer', 'f', 'n147h114-cust', 'くだものが大好きなのに、一日じゅう「だめ」と言う仕事。マンゴーに弱い', '検査の係官(女・制服・手ぶくろ)'),
 'busdriver': P('空港バスの運転手', 'Bus driver', 'f', 'n1218h201-l_bus', 'クラクションを、言葉として聞き分ける。渋滞に文句を言いながら、街がじまん', '空港バスの運転手(女・シャツ・片ひじを窓に)'),
 'grandpa': P('看板を持ったおじいさん', 'Grandfather with a sign', 'm', 'n254h154-a_flea', '孫に会いたくて、だれにでも「おかえり」と言ってしまう。めがねは車の中', '出むかえのおじいさん(男・ぼうし・厚紙の看板)'),
 'sweetlady': P('あまい物の店の人', 'Sweets shop staff', 'f', 'n1218h193-l_bfast', '大げさなため息が商売道具。お客のため息に点をつける', 'あまい物の店の人(女・前かけ・胸に手)'),
 'jaguarman': P('動かないタクシーの店員', 'Mototaxi cafe staff', 'm', 'n1217h185-f_tbill', '動かない運転席で、毎日世界を旅している。家で待つ小さな娘への土産話を集める', 'カフェの店員(男・運転手のぼうし・ハンドルをにぎる)'),
 'taxidesk': P('タクシー乗り場の係', 'Taxi stand staff', 'm', 'n153h114-guide', '「すぐ来ます」を一日百回言う。本人も、来るとは思っていない。明るい心配性', 'タクシー乗り場の係(男・上着・無線機)'),
 'barista': P('コーヒーをいれる人', 'Barista', 'f', 'n1217h116-m_barista', 'クスコ生まれ。豆にだけは、ふるさとの話をする。見られると緊張する', 'アルテサノ・カフェの店員(女・前かけ・細い注ぎ口のやかん)'),
 'baker': P('パンを焼く人', 'Baker', 'm', 'n1217h116-m_trat', '人間には3語まで。パンには子守歌。笑ったことを認めない', 'パン職人(男・うでを組む・粉だらけの前かけ)'),
 'lonchelady': P('ロンチェのご婦人', 'Lady at tea', 'f', 'n1219h154-s_hat', 'ひとりで食べる人をほうっておけない。うわさ話はパンと同じくらい大事', '年配のご婦人(女・カーディガン・ティーカップ)'),
 'alpacalady': P('アルパカの店の人', 'Sweater shop owner', 'f', 'n1217h107-z_choc', 'セーターを1枚ずつ人として扱う。似合わない人には売らない。照れると早口', 'セーターの店の人(女・三つ編み・編み棒)'),
 'potter': P('焼き物の店の人', 'Potter', 'm', 'n1217h170-m_mouth', '口べた。自分の代わりに、びんに鳴いてもらう。静かで、ときどきおかしい', '焼き物の人(男・どろのついた前かけ・鳥のびん)'),
 'shopboy': P('かばんの店の若い人', 'Bag shop seller', 'm', 'n1217h123-z_boat', '人を信じすぎる。「すぐもどる」はサンドイッチ1個分。店番がすぐ見つかる特技', 'かばんの店の若い人(男・Tシャツ・スマホ)'),
 'shopper': P('買い物のご婦人', 'Shopper', 'f', 'n1218h116-l_hill', '遠慮なし、でも見る目はたしか。気がつくと、店の人より店の人らしい', '買い物の人(女・日がさ・きびしい目)'),
 'hotelfront': P('ホテルのフロント', 'Hotel front desk', 'm', 'n1217h107-z_checkout', '決して急がない。まじめな顔のまま冗談を言う。灰色の空のことだけ、少し申しわけない', 'フロントの人(男・黒の上着・白いスカーフ)'),
 'framelady': P('絵の世話をする人', 'Painting keeper', 'f', 'n1218h118-n_out', '古い絵を、泊まり客より大事な客だと思っている。小声、几帳面', '絵の世話の人(女・灰色の制服・はけと布)'),
 'pianist': P('ピアノの人', 'Pianist', 'm', 'n1218h154-l_fado', 'だれも聴いていないのに慣れて、聴かれると急にはりきる。色で場所を言う', 'ピアノ弾き(男・黒い上着・ピアノの前)'),
 'bagkeeper': P('荷物を預かる人', 'Bag room staff', 'f', 'n1218h154-l_card', '顔はおぼえず、かばんはぜったい忘れない。ひまだと、つい直してしまう', '博物館の荷物係(女・紺の上着・番号札)'),
 'huacaguide': P('遺跡の案内人', 'Pyramid guide', 'm', 'n1219h154-s_guide', '職場じまん。変わった答えが大好物。れんがのことになると早口', '遺跡の案内人(男・つばの広いぼうし・棒)'),
 'dogkeeper': P('犬の世話の人', 'Dog keeper', 'f', 'n1218h185-l_park', '犬の秘書のような人。犬の気持ちを、まじめに通訳する', '犬の世話の人(女・作業着・毛糸のセーターを持つ)'),
 'breathlady': P('橋で息を止める人', 'Woman on the bridge', 'f', 'n1218h116-l_bridge', 'すぐ笑う。負けずぎらい。願いより、渡りきることに夢中', '橋の人(女・コート・ふくらんだほっぺた)'),
 'sandwichman': P('崖のサンドイッチ屋', 'Sandwich maker', 'm', 'n1218h118-l_market', '手紙を書くのが好き。約束は守るが、おそい客には小言。気に入った言葉をかべに書く', 'サンドイッチ屋(男・前かけ・おたま)'),
 'flyer': P('風を待つ人', 'Man in a helmet', 'm', 'n1217h131-f_deck', '高い所がこわいお父さん。娘にだけは言えない', '風を待つ人(男・ヘルメット・安全ベルト)'),
 'ceviche': P('ラ・マルの給仕', 'Waiter', 'm', 'n1217h118-f_checkout', '歩きながらしか話せない。日系のおばあちゃんがじまん。今日の海を信じている', 'セビーチェの店の給仕(男・青い前かけ・大きな皿)'),
 'ringlady': P('ピカロネスの屋台の人', 'Picarones seller', 'f', 'n1218h118-l_pub', 'せっかちで口が悪い。でも、おまけの1輪はかならずくれる。手は見ない', '屋台の人(女・白い前かけとぼうし・長い棒)'),
 'catman': P('猫にやさしい運転手', 'Truck driver', 'm', 'n1219h123-s_walker', 'こわい顔、高い声。猫の世話は職場にひみつ', '大きな体の男の人(男・革の上着・猫の皿)'),
 'brickreader': P('れんがを読む人', 'Woman reading bricks', 'f', 'n1217h154-m_forum', '働き者だったおじいちゃんの名前をさがす。しんみりする前に、冗談を言う', 'れんがを読む人(女・肩かけかばん・下を見ている)'),
 'fountaindad': P('びしょぬれのお父さん', 'Wet father', 'm', 'n1224h149-sin-jewel-traveler-front', 'いつも1秒おそい。息子にだまされ、妻に助けられる。きげんはいい', 'ぬれたお父さん(男・ずぶぬれのシャツ・カメラを高く)'),
 'checkin': P('チェックインの係員', 'Check-in staff', 'f', 'n1218h154-l_front', 'お客のセーターで、どこで買ったかを当てる。山の話になると目が上を向く', 'チェックインの係員(女・制服・会社のマークなし)'),
 'security': P('保安検査の係員', 'Security staff', 'f', 'n262h133-hnd_security', '「入れたままで」を言いすぎて、家でも言ってしまう。表情は変えない', '保安検査の係員(女・制服・片手で「止まれ」)'),
 'arrowman': P('右と左の案内係', 'Hallway guide', 'm', 'n1217h170-m_market', '自分のことを矢印だと思っている。世界の入口に立ち、どこへも行ったことがない', '通路の案内係(男・明るいベスト・両うでを左右に)'),
 'causalady': P('カウサの店の人', 'Causa shop staff', 'f', 'n1218h154-n_brk', 'だれでもすぐ友だちにする。だじゃれが止まらない。帰る人には少しさびしい', 'カウサの店の人(女・黄色いエプロン)'),
 'plugman': P('コンセントの学生', 'Student', 'm', 'n1218h154-l_luzia', 'たのまれるとことわれない。知らない人のスマホの性格まで分かってきた', '床にすわった学生(男・パーカー・線を何本も)'),
}

FRIEND = dict(name='Mateo', g='m', art='n1221h131-b_riverside', head=131, look='友達マテオ(男・短いかみ・日に焼けた顔・白いシャツ・料理見習いの前かけ)',
 sig=('Eat first, surf later. Chévere!', 'まず食べて、波乗りはあと。チェベレ！'),
 ask=("Can I have your number? I'll send you the best wave of the day.", "番号きいていい？その日いちばんの波を送るよ。"),
 bye_jp='ライムを、しぼっておくよ。', nice=("Thank you. I will remember your lime and onions.", "ありがとう。あなたのライムと玉ねぎ、忘れません。"),
 react=[("Chévere! You're next to my surf teacher now.", "チェベレ！波乗りの先生のとなりに入れたよ。"), ("Sure! Sorry, my phone smells like onions.", "いいよ！ごめん、スマホが玉ねぎくさくて。"), ("Ha! That is a tip I can keep in the sea, too.", "はは！それは、海の中でも落とさないごほうびだね。")],
 persona="Easygoing. Surfs in the morning and learns to cook in the afternoon. Says 'Chévere!' and is never in a hurry. Proud of his city's food, honest about its gray sky.",
 chat={'msgs': ["Chévere! It is Mateo from Lima. I am in Cusco now, and I can't run!", 'I am going up to the giant stones, very slowly. Come and look at the clouds with me!', 'At the airport, a man may say Taxi, my friend. Say: No, thank you. We have a car!'], 'cands': ['I will come and look at the clouds!', 'No, thank you. We have a car!', 'Walk slowly, Mateo!'], 'react': [(['cloud', 'clouds', 'look', 'stones'], 'Great! Bring your eyes and a snack.'), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], 'Chévere! See you up there, slowly!'), (['car', 'taxi', 'slowly', 'thank', 'thanks'], 'Perfect. You sound like you live here!')], 'dflt': 'Ha ha! See you up there!', 'bye': 'Save me some soup!', 'afterT': 'You asked at the right desk. Nice!', 'afterE': 'Best clouds of my life. Now, where is lunch?'},   # クスコの nc_cuz.py の VISITOR と同じ
 reunion=dict(
  hi=[("Hey, hey! It's %s! Look, dry hair for once!", [("Mateo! Where is the sea?", "I left it at home. It cried."), ("You look like a real cook!", "Don't tell the onions!"), ("Chévere!", "Ha! You say it better than me!")]),
      ("King? No way. It's %s, from Lima!", [("Your nose works today!", "Yes! And you smell like airplane."), ("Easy, easy!", "You kept my words! I like that."), ("Did you catch a wave?", "A small one. It caught me.")]),
      ("I knew that voice! %s here. Are you hungry?", [("Always!", "Good answer. I have a lime in my pocket."), ("I just ate.", "That was before. This is now."), ("What are you cooking?", "Rice. Only rice. But very good rice.")])],
  ask=[("Did you fall down on this trip?", [("Yes, in front of everybody!", "Perfect! Then you're learning."), ("Not yet.", "Easy. There's still time.")]),
       ("What did you eat this morning?", [("Bread and coffee.", "The best breakfast is the simple one."), ("Nothing yet.", "Nothing? Come. We fix that now.")]),
       ("Did you see the sun this week?", [("Yes, for one minute.", "In Lima, we call that summer!"), ("No, only clouds.", "Then you're ready to live with us.")])],
  bye=[("The next wave always comes. See you, King!", "See you, Mateo!"), ("I have to go. My rice is alone!", "Run! Save the rice!"), ("Eat first, surf later. Chévere! Chau, my friend!", "Chau, Mateo!")]),
)
# リマに遊びに来ている友達(マドリードのルシア。言葉は nc_mad.py の FRIEND と同じ)
VISITOR = dict(name='Lucia', city='Madrid', g='f', art='n1218h118-l_nata', head=118, trouble_at='train1', trouble_who='Bus driver', trouble_art='n1218h201-l_bus', event_at='x_bridge',
 sig=("Clap first, think later. That's my rule!", "まず手をたたいて、考えるのはあと。それがわたしの決まり！"),
 persona="Lively and honest. Dances flamenco in the morning and makes hot chocolate at night. Says 'Hola' and laughs at her own mistakes.",
 chat=dict(msgs=["Hola! It is Lucia from Madrid. I am in Lima now!", "Tonight I dance in a small square. Come and clap with me!", "Oh, and take a coat. The evening here is gray and damp. If someone says Are you cold, say: A little, thank you!"],
   cands=["I will come and clap!", "Thank you! I have a coat.", "A little, thank you!"],
   react=[(['clap', 'dance', 'fun'], "Yes! Loud hands, please!"), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Great! See you at the square!"), (['coat', 'cold', 'thank', 'thanks'], "Good. Dancers need warm friends!")],
   dflt="Ha ha! See you tonight!", bye="I'll keep the chocolate hot.", afterT="You took a coat, right? Smart!", afterE="Thank you for clapping! My feet were so happy."),
 reunion=dict(
  hi=[("Hola! It's me, %s! Look, no chocolate on my shoes today!", [("Lucia! I know that voice!", "Everybody does! Even the pigeons!"), ("You look great!", "It's the new shoes!"), ("Clap, clap!", "Ha! You remembered my rule!")]),
      ("I heard your voice, and my feet stopped. It's %s!", [("Your feet know me?", "They know everybody nice!"), ("Hola, Lucia!", "Hola! Give me a big hello!"), ("Are you dancing today?", "Always. Even in line!")]),
      ("King! %s from Madrid! Do I still smell like churros?", [("A little, and I like it!", "Ha ha! It never washes out."), ("No, like flowers!", "Liar! But thank you."), ("Now I am hungry!", "Me too! Always!")])],
  ask=[("Did you dance anywhere on your trip?", [("Only in my room.", "That counts! Best stage in the world."), ("Not yet.", "Then tap one foot. There, you started!")]),
       ("What was the loudest place today?", [("The market!", "Markets are music, right?"), ("Lulu!", "Ha! She has a big voice for a small robot.")]),
       ("Are your feet tired?", [("Yes, very tired.", "Put them up on a wall. Dancer's secret."), ("No, I am fine.", "Then you can carry my bag!")])],
  bye=[("Clap first, think later. That's my rule! See you!", "I will! Bye, Lucia!"), ("I have to run. My teacher hates late feet!", "Run! Good luck!"), ("Hasta luego! Keep your hands loud!", "Hasta luego!")]))
FRONT_LETTER = ("Before you go up, sir. This came for you. It traveled more slowly than you did.", "お部屋へ行かれる前に、キングさま。お手紙が届いております。おふたりより、ゆっくり旅をしてまいりました。", "Not at all, sir. A letter is the only thing here that is allowed to arrive late.", "とんでもございません。ここでは、おくれて着いてもよいのは、お手紙だけでございます。")

LOCAL_FIN = {'bye': ["Chau!", "Nos vemos!"]}
BREAK = [('shop1', 'nokanpe', [1]), ('hotel1', 'nokanpe', [0]), ('dep_checkin1', 'nokanpe', [0]), ('dep_gate1', 'nokanpe', [1])]
NAMES = dict(person='Mateo / Lucia', place='San Isidro / Miraflores / Barranco / Peru / Andes', brand='Mupeco', people='Nikkei / Peruvian', local='hola / gracias / chau / chévere / yapa / al toque / lonche / suspiro / emoliente / picarones / lúcuma / causa / ceviche / cajón / olé')
DREAM_TIP = ('In Lima, when something is nice, people say one word: "Chévere!" Say it with a big smile.', 'リマでは、いいなと思ったら、ひとこと「チェベレ！」。にっこりして言ってみてね。')
FACTS = ["In Peru, they do not stamp your passport now. Your days are on the internet. You check them yourself.",
         "In Huaca Pucllana, the old mud bricks stand up like books on a shelf.",
         "In the Larco Museum, visitors can walk into the storeroom. It is full of very old pots."]
FACT_SRC = ['https://elperuano.pe/noticia/284715-turistas-extranjeros-deben-verificar-su-tiempo-de-permanencia-en-el-pais', 'https://andina.pe/agencia/noticia-apec-peru-2024-huaca-pucllana-un-viaje-al-pasado-el-corazon-miraflores-1006516.aspx', 'https://www.museolarco.org/en/?p=1090']
STAYREF = dict(t24='Twenty-four hours in Lima first, please. Come back after {T}. You have not finished eating!', arr='You just arrived! Your ticket needs one full day in Lima. Go and find some lunch.',
               tom='Not yet. You fly tomorrow. Tonight, go and look at the sea.', later='You are early! In this city, that is very strange. Come back a little later.', again='Your flight is still on another day. But your sweater looks great!')

TEACHERS = dict(
 f=dict(name='Bella', voice='en-GB-BellaNeural', trait='傘を4本持ってきたのに、一度も使っていない。何でも笑いとばす', **{'from': 'England'}, line=[
   "Hiya! I'm Bella. Hang your coat on an umbrella. I've got four.", "I'm from Manchester, in England. It rains there. Where's home for you?", "Japan! Then you own a good umbrella, too. We're umbrella people!",
   "All the way around? And your shoes are still alive! Brilliant.", "That's it. Grab the doing word from my question, and off you go.", "Lovely chat. Now go and eat something with lime on it!"]),
 m=dict(name='Noah', voice='en-GB-NoahNeural', trait='1か月のつもりで来て、もう6年。いいベンチの地図を作っている', **{'from': 'England'}, line=[
   "Hello, hello. I'm Noah. Please excuse the maps on the floor.", "I came from Bristol for one month. That was six years ago. And you?", "Japan? I'd need a much bigger map. Show me your town one day.",
   "Around the world, and you still had time for me. Thank you.", "Well done. Small words, big picture. That's all we need.", "Go gently. And if you find a good bench, tell me."]))

# (語, 絵が無いときの絵文字, 形, 組, 日本語の意味=報告用)
WORDS = [
 ('ear', '👂', 'an', 'A', '耳'), ('cloud', '☁️', 'a', 'A', '雲'), ('hole', '🕳️', 'a', 'A', '穴'), ('string', '🧵', 'a', 'A', 'ひも'), ('dust', '🧹', 'mass', 'A', 'ほこり'), ('smoke', '💨', 'mass', 'A', '煙'), ('cheeks', '😊', 'pl', 'A', 'ほっぺた'),
 ('scratch', '🐾', 'a', 'B', '引っかき傷'), ('root', '🥕', 'a', 'B', '根っこ'), ('mud', '🟤', 'mass', 'B', 'どろ'), ('squash', '🎃', 'a', 'B', 'かぼちゃ'), ('belly', '🫃', 'a', 'B', 'おなか'), ('dishes', '🍽️', 'pl', 'B', 'お皿・食器'),
 ('ship', '🚢', 'a', 'C', '船'), ('hummingbird', '🐦', 'a', 'C', 'ハチドリ'), ('wrinkles', '👴', 'pl', 'C', 'しわ'), ('library', '📚', 'a', 'C', '図書館'), ('stitch', '🧶', 'a', 'C', '編み目'), ('sigh', '😮‍💨', 'a', 'C', 'ため息'), ('granddaughter', '👧', 'a', 'C', '孫娘'), ('lawn', '🌱', 'a', 'C', '芝生'), ('earthquakes', '🌐', 'pl', 'C', '地震'),
 ('storeroom', '🏺', 'a', 'D', '倉庫'), ('horns', '🚗', 'pl', 'D', '(車の)クラクション'), ('electricity', '⚡', 'mass', 'D', '電気'), ('bookshelf', '📚', 'a', 'D', '本だな'), ('crack', '⚡', 'a', 'D', 'ひび'), ('cousin', '🧑‍🤝‍🧑', 'a', 'D', 'いとこ'),
]
DRINKS = [('a black coffee from Cusco', 'black coffee', '☕'), ('a muna tea', 'muna tea', '🌿'), ('a lucuma shake', 'lucuma shake', '🥤')]
CAFE_SAY = [("Hello, hello. Sit where you like. What can I make for you?", "One {d}. Slowly made, so please drink it slowly.", "Is the {d} all right? You can tell me.", "I'm glad. I'll tell the mountains."),
            ("You came back! I was hoping. What will it be?", "One {d}. I was not nervous this time. Well, a little.", "Better than before? Really?", "Now I'm smiling all day. See you!"),
            ("I heard your robot from the kitchen. The same table?", "One {d}, for our own people.", "The baker asked who you are. He never asks!", "Go on, then. The gray is lovely today.")]
MENU_Q = "What would you like now?"
ACK = ["Chévere!", "No! Tell me more.", "Ha! I can see it.", "That is so Lima.", "My mother says the same.", "Good. Very good.", "Ah, now I understand.", "You are lucky!"]
TOPICS = ["Did you hold your breath on the bridge?", "What did the bird bottle say to you?", "How long did you wait for your taxi?", "Did a cat sit on your foot?", "What did you eat with lime?",
          "Which pot looked like you?", "What was the loudest horn today?", "Did you see the sun at all?", "Who gave you something extra today?", "What color did you buy at the market?"]

STALK = dict(
 sets={2: [('hello', "Is the sky gray every day?", "No, no. Some days, it's dark gray.", "Ha ha! Then today is a bright day!"), ('seat', "Is this chair free?", "It is now. My bag was tired, but she can stand.", "Thank you. And thank you, bag!")],
       3: [('tips', "What goes well with this coffee?", "Bread with lúcuma. It looks boring. It isn't.", "I trust you. One of those, then!"), ('local', "Where do people go on a free day?", "To the cliff. We talk about the clouds. For hours.", "I like clouds, too."), ('weather', "Do I need an umbrella here?", "An umbrella? I've never owned one.", "Not even one? Wow!")],
       4: [('wait', "Are you waiting for somebody?", "My cousin. She said al toque. So, maybe Thursday.", "Ha ha! I know that word now."), ('praise', "What a beautiful bag!", "My aunt made it. It took her a whole winter.", "It looks like a small garden."), ('hello', "How is your day going?", "My bus moved! Twice!", "Then this is a great day!"), ('place', "Who made those dolls?", "People up in the mountains. Each one is somebody's neighbor.", "That one looks like my uncle!")],
       5: [('place', "What is all that noise outside?", "Our horns. Nobody is angry. We're only talking.", "How do you say I love you with a horn?", "Two short, one long. It worked for my parents.", "I will remember that one!"),
           ('weather', "Does the sun ever come out here?", "In summer. We don't trust it at first.", "And then what do you do?", "Then everybody goes to the beach on the same day.", "That must be a full beach!"),
           ('tips', "What is this purple drink?", "Chicha morada. Drink it, and you'll have a purple mustache.", "Is it made from grapes?", "From corn. Purple corn. Everybody says grapes.", "My mouth says grapes, too!"),
           ('local', "Do you have a favorite place in Lima?", "A bench. But I can't tell you which one.", "Why not?", "Because then you'll be sitting on it.", "Fair enough. I will find my own!")],
       6: [('hello', "You look like you have good news.", "My mother learned to send photos.", "That's wonderful!", "She sent me forty. They're all of her thumb.", "It must be a very nice thumb."),
           ('tips', "What should I take home from Peru?", "An empty stomach, for next time.", "I mean, for my family.", "Oh! Chocolate, and a long story. In that order.", "The long story is ready!"),
           ('weather', "Is it always so wet by the sea?", "It's not rain. It's air with bad manners.", "Ha ha! So what do you wear?", "Everything I own, and then a scarf.", "Then I need more clothes!"),
           ('local', "What do you remember about this street?", "My father, a red bicycle, and warm bread.", "Did he teach you to ride?", "He taught me to fall. I learned to ride alone.", "What a good father.")]},
 close="This was chévere. Go with care!",
 bye=["Keep some room for lunch!", "If you see the sun, say hello from us!", "Come back. My chair knows you now!", "I have to go, too. Al toque! ...Soon.", "You made my gray day yellow!"],
 first_ft=("You two! This side has the better light.", "Oh, thank you! Is it okay to sit?"),
 talk={2: [(["It is! Somebody even wore sunglasses. Is this your first time in Lima?", "She says you're welcome. Is this your first time in Lima?"], "Yes. We came on a night flight."), ("All night on a plane! So what did you do first?", "We ate. Then we walked, and ate again."), ("Then you know the city already! And what will you do today?", "I want to see a bridge and eat something with lime.")],
       3: [(["Good. Now you have yellow on your nose! Did you find the old pyramid?", "Then you're one of us. Did you find the old pyramid?", "It never really rains. It only thinks about it. Did you find the old pyramid?"], "Yes! It was behind an apartment building."), ("Everybody says that! What did you think of it?", "The bricks looked like books. I wanted to read one."), ("I walk past it every day, and I never look. Isn't that sad?", "Look today! And say hello to the dog.")],
       4: [(["Then you're a local! What did you buy at the market?", "I'll tell her! She'll want to make you one. What did you buy at the market?", "It is! And you, what did you buy at the market?", "Then take him home! What did you buy at the market?"], "A red sweater. It is very bright."), ("Red, in this city? You're brave.", "The lady said people in red always meet."), ("She's right. I found you, didn't I? Where do you go next?", "To Cusco. Up, up, up!"), ("Ah, then you'll see blue sky. Don't forget us down here.", "Never. Keep the sky gray for us!")]})
TROUBLE = []
CITY_ASK = [("Did you hear all the car horns?", [("Yes! I can speak car now!", "Ha! What did you say?"), ("I slept with a pillow on my head.", "Smart! I'll try that, too.")]),
            ("Did you eat the fish with lime?", [("Yes, two plates!", "Only two? Go back tomorrow!"), ("Not yet.", "Go at lunch. The door sleeps at night!")])]
TRIP = dict(air_in='Iberia', air_out='LATAM', day_in='Lima. A gray sky, and a red sweater.', day_out='Lima. Today we go up to Cusco.', line='Lima. Lunch first.',
            night=['No stamp, but we are here. Hello, Lima!', 'The sea was somewhere in the gray, singing.'], album=['We came to Lima.', 'We had a whole day by the sea cliff.'])
STAMP = ['#cfd6de', '................', '.sss............', 'sssss...g.......', '.......gGGkkk...', '......GGG.......', '.....g..........', '......TTTT......', '......tTtT......', '....TTTTTTTT....', '....TtTtTtTt....', '..TTTTTTTTTTTT..', 'gggggggggggggggg']
NEXT_LETTER = {'c': 'Cusco', 'f': 'the juice lady at the market', 't': 'Hello from Cusco, my king!\nWe are very high up, so please walk slowly.\nDrink water, eat a little, and bring a warm hat.\nI will keep a chair for you. No ice, right?', 'j': 'クスコから、こんにちは、わたしの王さま！\nここはとても高いところだから、ゆっくり歩いてね。\n水を飲んで、食事は少なめに、あたたかいぼうしを持ってきて。\nいすをひとつ、とっておくよ。氷はなし、だよね？', 'jf': '市場のジュース屋より'}   # クスコの nc_cuz.py の THIS_LETTER と同じ
PRAISE = ("When you came, you looked at the words. Now you look at us. Chévere!", "来たときは、言葉のほうを見てたのに。今は、わたしたちの顔を見て話してる。チェベレ！")
CARL = dict(genre='思い出', item='post', look=['🌅', 'ONE MINUTE OF SUN'], ja='奥さんとの思い出（リマの崖で待ったお日さま）', have='This card is from Lima. My wife wrote it on the cliff. Will you read it?',
            paper=['We sat on the cliff all day and waited for the sun.', 'You gave me your coat, and you sang very badly.', 'A dog came and sat between us.', 'Then one minute of gold on the water!', 'I was looking at you. How was it, dear?'],
            thanks=[['smile', 'One minute of gold on the water! I never saw it, dear. I was looking at you.'], ['smile', 'Thank you. We both missed the sun that day. And I was so happy.']])
MUSIC = ('charango', 'pluck', 'clapsticks', '小さな10本弦のギター、チャランゴと、箱をたたくような乾いた音')
VOICE_INTRO = '専用ロケールなし → 代替：en-US＋en-GB'
VOICE_ROWS = [('入国審査官', 'en-US-DavisNeural', '男・落ち着いた'), ('空港係員', 'en-US-MichelleNeural', '女・中堅'), ('ホテル受付', 'en-GB-ElliotNeural', '男・中堅'), ('カフェ店員', 'en-US-JaneNeural', '女・若め'), ('タクシー運転手', 'en-US-JasonNeural', '男・中堅'), ('店員', 'en-US-SaraNeural', '女・中堅')]
VOICE_STD, VOICE_LOCAL = ('en-US', 'en-GB', 'en-CA', 'en-AU'), ('en-US', 'en-CA', 'en-GB')

# ---- 先生とのフリートーク(試作2の形: talkq1228_data.py の行の書き方) ----
TALKQ = dict(f='''Oh good, it's you! Mind the umbrellas.|You're back! I saved you the chair that doesn't wobble.|Oh, that's brilliant.|You've made me laugh now.|I'm telling my mum that one.
I brought four umbrellas to Lima, and it never rains! ;; What silly thing *did* you *pack* for this trip? ;; I packed a swimsuit./I packed an umbrella./I packed a big book. ;; You packed {something} for this trip. *Did* you *use* it this week? ;; Yes, I used it this week. ;; so I was proud
My bus driver sang all the way here, and now I can't stop. ;; What song *did* you *hum* today? ;; I hummed an old song./I hummed a slow song./I hummed a silly song. ;; You hummed {a song} last time. *Did* you *hum* it again? ;; Yes, I hummed it again. ;; because it is in my head
I had fish with lime, and my whole face went like this! ;; What sour thing *did* you *bite*? ;; I bit a lime./I bit a pickle./I bit a green apple. ;; You bit {something sour}. *Did* you *make* a funny face? ;; Yes, I made a funny face. ;; but it was good
The sweater lady is teaching me to knit. I made half a sock. ;; What *did* someone *teach* you to make? ;; My mother taught me to make soup./My friend taught me to make a paper bird./My father taught me to make noodles. ;; You learned to make {something}. *Did* you *show* someone how? ;; Yes, I showed my friend how. ;; and we laughed
The sky was gray again, so I bought yellow flowers. ;; What colour *do* you *choose* on a gray day? ;; I choose yellow./I choose red./I choose blue. ;; You choose {a colour} on a gray day. *Did* you *choose* it today? ;; Yes, I chose it today. ;; because it is bright
I stood on the cliff and shouted good morning at the sea! ;; What *do* you *shout* when you are happy? ;; I shout hooray./I shout a friend's name./I shout nothing. ;; You told me about your happy shout. *Did* you *shout* it here? ;; Yes, I shouted it here. ;; and a bird answered
A cat sat on my newspaper, so I couldn't read the news. ;; What animal *did* you *follow* with your eyes today? ;; I followed a cat./I followed a small dog./I followed a bird. ;; You followed {an animal} with your eyes. *Did* it *come* to you? ;; Yes, it came to me. ;; but it was shy
One small rule here. We knock twice, because this door sticks. ;; Whose door *did* you *knock* on this week? ;; I knocked on your door./I knocked on my friend's door./I knocked on the wrong door. ;; I told you about our sticky door. *Did* you *push* it hard today? ;; Yes, I pushed it hard. ;; so it opened''',
 m='''Ah, come in. I was just drawing a new bench.|There you are. The chair by the map is yours.|That's a lovely picture.|I can almost see it.|I'll put that on my map.
I came here for one month. That was six years ago. ;; Where *did* you *stay* longer than you planned? ;; I stayed longer at a museum./I stayed longer at a market./I stayed longer in bed. ;; You stayed longer {somewhere}. *Did* you *miss* something else? ;; Yes, I missed a train. ;; but I was happy
There is a wall of mud behind my bakery. It's older than my country. ;; What old thing *do* you *have* at home? ;; I have an old clock./I have an old bowl./I have an old photo. ;; You have {something old} at home. *Did* you *think* of it here? ;; Yes, I thought of it here. ;; because I love old things
The potato lady gave me three colours today. One was purple. ;; What vegetable *did* you *hate* as a child? ;; I hated carrots./I hated onions./I hated green peppers. ;; You hated {a vegetable} as a child. *Did* you *eat* it this year? ;; Yes, I ate it this year. ;; and it was fine
I tried to surf once. The sea is still laughing. ;; What *did* you *fall* off? ;; I fell off a bike./I fell off a horse./I fell off my chair. ;; You fell off {something}. *Did* you *get* back on? ;; Yes, I got back on. ;; but I was scared
My taxi came al toque. I read a whole newspaper first. ;; What *do* you *count* when you wait? ;; I count cars./I count birds./I count red shirts. ;; You count {things} when you wait. *Did* you *count* them today? ;; Yes, I counted them today. ;; because the bus was late
My neighbour plays a tiny guitar with ten strings, called a charango. ;; What music *do* you *tap* your foot to? ;; I tap my foot to jazz./I tap my foot to old songs./I tap my foot to the rain. ;; You tap your foot to {some music}. *Did* you *tap* it today? ;; Yes, I tapped it today. ;; and people looked
I am making a map of all the good benches by the sea. ;; What *do* you *collect*? ;; I collect coins./I collect stickers./I collect shells. ;; You collect {things}. *Did* you *add* one on this trip? ;; Yes, I added one on this trip. ;; so my bag is heavy
A small rule, please. We keep our voices low when the window is open. A baby sleeps next door. ;; Who *do* you *whisper* to? ;; I whisper to my friend./I whisper to my cat./I whisper to my plants. ;; I told you about the baby next door. *Did* you *whisper* on the stairs? ;; Yes, I whispered on the stairs. ;; so the baby slept''')
TALK_KEEP = 'swimsuit umbrella book lime pickle apple soup paper noodles yellow red blue cat dog bird clock bowl photo carrots onions peppers bike horse coins stickers shells cars birds shirts jazz'
TALK_PAST = 'pack:packed hum:hummed teach:taught shout:shouted knock:knocked push:pushed hate:hated count:counted tap:tapped collect:collected add:added whisper:whispered'
TALK_NOD = dict(f='uk', m='soft')

# ---- 前の町・次の町(名前だけ)。prev2=2つ前 prev=1つ前 next=次 ----
NEIGHBORS = dict(prev2=('ヘルシンキ', 'Helsinki', 24.96, 60.32), prev=('マドリード', 'Madrid', -3.57, 40.49), next=('クスコ', 'Cusco', -71.94, -13.54), air='')
THIS_LETTER = dict(c='Lima', f='the sandwich shop by the sea cliff', t="Hello, King and Lulu!\nI hear you are flying to Lima.\nThe sky here is gray, but the food is full of color.\nLeave some room in your stomach. I will save you a warm sandwich!",
                   j="キング、ルル、こんにちは！\nリマへ飛んでくるって聞いたよ。\nこっちの空は灰色だけど、食べものは色とりどり。\nおなかをすかせておいで。あたたかいサンドイッチをとっておくね！", jf='海の崖のそばのサンドイッチ屋より')

# ルルのおっちょこちょい(後半の町は2つ。寄り道の場面の、選択のない番のあと)
CLUMSY = [('x_larco', 3, 'I waved at a pot. It did not wave back. How rude.'), ('x_bridge', 3, 'I held my breath, too. Then I remembered. I have none.')]
