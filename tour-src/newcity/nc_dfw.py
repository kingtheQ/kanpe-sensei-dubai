# -*- coding: utf-8 -*-
"""ダラス(新しい町 5)の設定。会話は nc_dfw.txt。事実の出典と確認日は research/dallas.md(末尾の追記も)。
マイアミから国内線で着くので、入国審査はない。到着の4つの席は、通路の案内・荷物・ターミナル間のバス・市内への電車に読みかえた。"""
CITY = dict(code='dfw', page='dallas', iata='DFW', ja='ダラス', en='Dallas', nat='アメリカ', land='Texas', tz='America/Chicago', lat=32.90, lon=-97.04,
            T=[8, 10.5, 14.5, 18.5, 23, 27.5, 30, 30, 26, 20.5, 14, 9], H=[67, 67, 64, 63, 69, 65, 58, 58, 64, 64, 66, 67],
            ico='🤠', hotel=(260, 'USD'), map=['#ecc58f'])

PLACES = {
 'simmig1': dict(name='到着の通路', ico='🧡', tip=['到着の通路', '国内線なので、入国審査はない'], amb='lounge'),
 'simmig2': dict(name='荷物の受け取り', ico='🧳', tip=['荷物の受け取り', '大きい箱が次々に出てくる回転台'], amb='lounge'),
 'squar': dict(name='ターミナル・リンク', ico='🚌', tip=['ターミナル・リンク', '外を走るバス・電車の駅はターミナルA'], amb='doh-street'),
 'strain': dict(name='オレンジ線の駅', ico='🚈', tip=['オレンジ線の駅', '3時間券か1日券・街の真ん中まで1本'], amb='metro'),
 'slounge': dict(name='お迎えの犬', ico='🐶', tip=['到着ロビー', 'なでてもいい、ボランティアの犬'], amb='lounge'),
 'apt1': dict(name='到着階の店と駅', ico='🍔', tip=['到着階の店と駅', 'ハンバーガー・忘れ物のハット・新しい電車'], amb='lounge'),
 'scafe': dict(name='ピーカン・ロッジ', ico='🍖', tip=['ピーカン・ロッジ', '火が消えない、燻した肉の店'], amb='cafe'),
 'sshop': dict(name='ファーマーズ・マーケット', ico='🍠', tip=['ファーマーズ・マーケット', 'ピーカン・さつまいも・大きな犬'], amb='cafe'),
 'shotel': dict(name='ザ・ジュール', ico='🏨', tip=['ザ・ジュール', '昔の銀行・道の上に突き出たプール'], amb='room'),
 'sharbour': dict(name='塔と広場', ico='🗼', tip=['塔と広場', '丸い玉の塔・牛の銅像・静かな博物館'], amb='lounge'),
 'sbridge': dict(name='公園と路面電車', ico='🚋', tip=['公園と路面電車', '道路の上の公園・マチルダ号・飛行機の広場'], amb='zur-street'),
 'sbondi': dict(name='カウボーイの店と街', ico='🐂', tip=['カウボーイの店と街', 'ハット・ブーツ・牛の行進・おどり'], amb='fra-street'),
 'scheck': dict(name='チェックイン', ico='🎫', tip=['チェックイン', '席と荷物・ホノルル行き'], amb='lounge'),
 'sexit': dict(name='保安検査', ico='🛃', tip=['保安検査', 'ソースは液体・パイはだいじょうぶ'], amb='lounge'),
 'sgate': dict(name='搭乗口', ico='🛫', tip=['搭乗口', '海を見たことがない、大きな人'], amb='lounge'),
 'strs': dict(name='ワタバーガー', ico='🍟', tip=['ワタバーガー', 'オレンジと白のしま・見張られた番号札'], amb='cafe'),
}
MODE_TITLES = dict(arr='通路・荷物・バス・オレンジ線の電車', city='食堂・市場・ホテル', dep='チェックインから搭乗口まで', opt='塔・公園・カウボーイの街・空港の寄り道')
GATE_MENU = ('Go through security', 'Ask about the crowd', 'Here is the line for security. What now?')

# zone・tags は、道で会う人の話題の決まり(enc1227_data)と同じ
BGS = {
 'gatehall': dict(ja='到着の通路', wall='#dfe3e6', floor='#8d8478', out=False, tr=True, zone='hall', tags='SG', look='ダラス・フォートワース空港の、飛行機をおりてすぐの長い通路。大きな窓、いすの列、ゆるい曲がり角。灰色と明るいオレンジ色の案内の台'),
 'hall': dict(ja='到着ロビー', wall='#e6e0d4', floor='#978d80', out=False, tr=True, zone='hall', tags='SXG', look='到着ロビーのすみの、いすのある明るい所。大きな窓、床の丸い模様、犬が寝そべれる広い床'),
 'bags': dict(ja='荷物の受け取り', wall='#cfd4d8', floor='#8b8780', out=False, tr=True, zone='hall', tags='G', look='荷物の回転台。大きな段ボール箱、ゆりいす、釣りざおの筒、緑のかばん。画面と柱'),
 'shuttle': dict(ja='ターミナル・リンクの乗り場', wall='#a7cdea', floor='#a39d92', out=True, tr=True, zone='stop', tags='GCA', look='ターミナルの外の車寄せ。空港の中を走るバスと、頭の上の高い線路を行く無人の電車。大きな空'),
 'darta': dict(ja='ターミナルAの駅', wall='#b7d6ea', floor='#9b968c', out=True, tr=True, zone='station', tags='SGA', look='DART のターミナルA駅。床と電車の高さが同じホーム、オレンジ色の案内、券売機、黄色と白の路面電車型の電車'),
 'dartb': dict(ja='ターミナルBの駅', wall='#c5d3dc', floor='#a19c93', out=True, tr=True, zone='station', tags='GA', look='DART のターミナルB駅。新しい銀色の電車、窓から見える席の上の荷物だな。券売機はない'),
 'hatseat': dict(ja='到着階の待合', wall='#e2dccb', floor='#948a7c', out=False, tr=True, zone='hall', tags='SG', look='待合のいすの列。いすのひとつに、つばの広いうす茶色のカウボーイハットが、さかさまに置いてある'),
 'burger': dict(ja='ツイステッド・ルート（空港）', wall='#8f4a34', floor='#7c6650', out=False, tr=True, zone='airfood', tags='FMXG', look='空港のハンバーガーの店 Twisted Root Burger Co.。木と赤茶色のかべ、手書きのメニューの板、カウンターと呼び出しのマイク'),
 'pit': dict(ja='ピーカン・ロッジ カウンター', wall='#6b4a36', floor='#8a7763', out=False, zone='eat', tags='FMXG', look='Pecan Lodge(ディープ・エラム)のカウンター。木のまな板、茶色の紙、切り分ける肉、メニューの板、Tシャツのたな'),
 'pitback': dict(ja='ピーカン・ロッジ 火のかま', wall='#7b8a92', floor='#7d756b', out=True, zone='street', tags='P', look='店の裏。黒い鉄の大きなかま、開いた口の中の赤い火、積んだメスキートの薪、灰のバケツ、うすい煙'),
 'tables': dict(ja='ピーカン・ロッジ 長いテーブル', wall='#7a5842', floor='#8f7c68', out=False, zone='eat', tags='FSM', look='木の長い相席のテーブル。皿からあふれる大きなさつまいもの料理、紙ナプキンの束、びんのソース'),
 'shed': dict(ja='ザ・シェッド', wall='#b9d7e6', floor='#b0a593', out=True, zone='market', tags='FRHC', look='Dallas Farmers Market の屋根だけの市 The Shed。鉄の柱と高い屋根、両側に台、ピーカンの袋の山'),
 'shedend': dict(ja='ザ・シェッドのはしっこ', wall='#c4dbe2', floor='#ada28f', out=True, zone='market', tags='FRC', look='The Shed のはしの農家の台。きれいに並んだオレンジと紫のさつまいも、赤んぼうくらいのひとつ、味見の皿、トラックの荷台'),
 'patio': dict(ja='ザ・マーケットの入口', wall='#d6a877', floor='#aaa091', out=True, zone='square', tags='SFC', look='屋内の市場 The Market の入口と外の席。ガラスのドアのむこうに店の明かり、犬の水入れ、遠くに街のビル'),
 'lobby': dict(ja='ザ・ジュール ロビー', wall='#3f5a63', floor='#8a7862', out=False, zone='lobby', tags='XSP', look='The Joule のロビー。1920年代の銀行だったネオゴシックの建物。真ん中にガラスのモザイクの丸いバー、とがったアーチ、低いソファ、受付の台'),
 'room': dict(ja='ザ・ジュール デラックス・ダブルの部屋', wall='#efe6d3', floor='#7d98a0', out=False, zone='private', look='The Joule の Deluxe Double(約33平方メートル)。クリーム色のかべ、青と緑の布、フルサイズのベッド2台、彫刻のような形の明かり、ゆったりすわる所、仕切りの少ない浴室と見せる洗面台、天井から雨のように落ちるシャワー、小さな冷蔵庫。窓の外は公式に説明がないので、うすいカーテン'),
 'pool': dict(ja='ザ・ジュール 屋上プール', wall='#8fc6e8', floor='#5fb3c4', out=True, zone='pool', tags='PWVC', look='10階の屋上プール。片方のはしが透明なかべで、建物から2メートル半ほどメインストリートの上へ突き出ている。白いタオルのたな、まわりのビル、向かいの芝生に大きな目玉'),
 'eyelawn': dict(ja='大きな目玉の芝生', wall='#a9cfe8', floor='#7fae62', out=True, zone='sight', tags='PKC', look='ホテルの向かいの芝生と、高さ約9メートルの目玉の彫刻(実在の作品なので、そっくりには写さず、青いひとみの大きな玉として)。うしろに石のビル'),
 'tower': dict(ja='リユニオン・タワー 展望台', wall='#a8d2ee', floor='#6f7780', out=False, zone='view', tags='PVC', look='Reunion Tower の GeO-Deck。ぐるりと丸い窓、三角の骨組み、外に出るドアと望遠鏡。平らな土地と大きな空、細い道の線'),
 'towernight': dict(ja='リユニオン・タワー 夜の展望台', wall='#1d2a4a', floor='#3a4252', out=False, zone='view', tags='PV', night=True, look='夜の GeO-Deck。黒い地面いっぱいの細かい明かり、望遠鏡、窓にうつる人の影'),
 'pioneer': dict(ja='パイオニア・プラザ', wall='#acd3e6', floor='#8cab66', out=True, zone='sight', tags='PWKC', look='Pioneer Plaza。小川をわたるロングホーンの群れのブロンズ像(そっくりには写さない)、馬に乗った3人、人工の低いがけと小さな滝、木'),
 'sixthdoor': dict(ja='シックスス・フロア博物館 入口', wall='#a5593f', floor='#a79c8d', out=True, zone='street', tags='T', look='赤いれんがの古い建物の入口と、静かな歩道、木のベンチ。展示も標識も描かない。人は少なく、光はやわらかく'),
 'klyde': dict(ja='クライド・ウォーレン・パーク', wall='#aed8ec', floor='#83b464', out=True, zone='park', tags='PFSCT', look='Klyde Warren Park。高速道路の上の芝生、並んだ食べ物のトラック、卓球台、動かせるいすとテーブル、まわりのガラスのビル'),
 'trolley': dict(ja='エムライン・トロリー', wall='#c98f52', floor='#8c6b48', out=False, tr=True, zone='ride', tags='SG', look='昔の路面電車の中。木の長いす、真ちゅうの手すり、鐘のひも、運転士のそばの小さな箱。窓の外に公園とれんがの道'),
 'founders': dict(ja='ファウンダーズ・プラザ', wall='#9fcdf0', floor='#a4ab6b', out=True, zone='view', tags='PVKCS', look='Founders\' Plaza。広い草地とベンチ、望遠鏡、無線の流れるスピーカーの柱。低くおりてくる飛行機(会社のマークなし)'),
 'hats': dict(ja='ワイルド・ビルズ 帽子の台', wall='#8a5f3f', floor='#7a5b41', out=False, zone='shop', tags='HX', look='Wild Bill\'s Western Store の帽子の台。かべいっぱいのカウボーイハット、白い蒸気の出るやかん、木の頭の型、本物の鞍'),
 'boots': dict(ja='ワイルド・ビルズ ブーツ売り場', wall='#9b6b45', floor='#80604a', out=False, zone='shop', tags='HS', look='ブーツの売り場。天井まで並んだブーツ、低いいす、大きな鏡、革とぬい目の模様、くつ下のかご'),
 'pens': dict(ja='ストックヤード 牛のさく', wall='#a6cfe6', floor='#b9946a', out=True, zone='sight', tags='PC', look='フォートワース・ストックヤードの木のさく。角の長いロングホーンが数頭、干し草の束、鞍のついた馬'),
 'exchange': dict(ja='ストックヤードのれんがの通り', wall='#b2d3e2', floor='#a65f46', out=True, zone='street', tags='PQCG', look='East Exchange Avenue。赤いれんがの道、両側の古い西部の建物と歩道の人、遠ざかる牛の群れのうしろ姿'),
 'honkytonk': dict(ja='ビリー・ボブズ・テキサス', wall='#5a2d2f', floor='#a5713f', out=False, zone='bar', tags='SP', look='Billy Bob\'s Texas のおどりの床。つやつやの木の床、低いさく、まわりのテーブル、ぶたいの明かり(お酒は描かない)'),
 'checkin': dict(ja='チェックイン', wall='#dfe2e4', floor='#928a7e', out=False, tr=True, zone='hall', tags='LXG', look='出発のカウンターの列。大きな窓、荷物をのせる台、列の仕切り(会社のマークなし)'),
 'security': dict(ja='保安検査', wall='#d3d8db', floor='#918d86', out=False, tr=True, zone='booth', tags='LG', look='保安検査。灰色のトレーの流れる台、大きなびんがうつった画面、長い列'),
 'whata': dict(ja='ワタバーガー（ターミナルD）', wall='#f0a45a', floor='#a59a8c', out=False, tr=True, zone='airfood', tags='FMSXG', look='ターミナルDのハンバーガーの店 Whataburger。オレンジと白のしま模様、テーブルの小さな三角の番号札、カウンター(大きなロゴは描かない)'),
 'gate': dict(ja='搭乗口', wall='#d5e0e8', floor='#8f877b', out=False, tr=True, zone='hall', tags='SXLG', look='搭乗口の待合。いすの列、大きな窓と滑走路、夕日の大きな空、窓の外の飛行機(会社のマークなし)'),
}

def P(ja, en, g, art, mood, look): return dict(ja=ja, en=en, g=g, art=art, mood=mood, look=look)

PEOPLE = {
 'dogmom': P('お迎えの犬の飼い主', 'Dog volunteer', 'f', 'n1219h154-s_stroll', '犬の気持ちを全部かわりに言う。自分の言いたいことも犬のせいにする', '空港のボランティア(女・年配・白い髪・ひもの先に、もしゃもしゃの中くらいの犬)'),
 'ambassador': P('案内のボランティア', 'Airport volunteer', 'm', 'n1219h154-s_guide', 'あいさつの前の質問は受けつけない。小さな町の出身で、空港の大きさにまだおどろいている', '空港の案内のボランティア(男・年配・灰色と明るいオレンジ色のベスト・ハットなし)'),
 'bagguy': P('荷物の係', 'Baggage staff', 'm', 'n1221h177-b_gchange', '元はロデオの時計係。荷物を取る人を見ると、つい秒をはかる', '荷物の係(男・紺の作業服・古い腕時計を手に)'),
 'shuttle': P('空港のバスの運転手', 'Shuttle driver', 'f', 'n1218h201-l_bus', '無人の電車に本気でやきもちを焼いている。話を聞いてくれる客が宝物', 'ターミナル・リンクの運転手(女・紺の上着・片手はいつもハンドル)'),
 'railhelp': P('駅の案内係', 'Station staff', 'f', 'n152h114-rail', '人の予定を聞いて、かわりに決めてしまう。かばんの置き場所にきびしい', '駅の案内係(女・青い帽子とシャツ・腰に手)'),
 'hatguard': P('ハットの番をする人', 'Young traveler', 'm', 'n1224h149-sin-jewel-traveler-front', '礼儀正しすぎて動けなくなる心配性。すぐもらい泣きする', '旅の若い人(男・緑のシャツ・両手を上げている)'),
 'burgerguy': P('ハンバーガーの店員', 'Burger staff', 'm', 'n1219h154-s_chips', '客に名前をつけるのが生きがい。選び直しは受けつけない', 'ハンバーガーの店員(男・前かけ・マイク)'),
 'silverman': P('ターミナルBの駅の係', 'Station staff', 'm', 'n1217h154-m_metro', '新しい電車がじまん。でも来るのは迷子ばかりで、少し傷ついている', '駅の係(男・紺の制服・白い手ぶくろ)'),
 'cutter': P('肉の切り分け係', 'Barbecue staff', 'm', 'n1217h116-z_alley', '1日に使う言葉の数が決まっている。やさしさは肉の切り方に出る', 'ピーカン・ロッジの切り分け係(男・がっしり・茶色い前かけ・長い包丁)'),
 'firelady': P('火の番の人', 'Pit keeper', 'f', 'n1218h118-l_pub', '火を赤ちゃんのように育てている。声はいつもひそひそ', '火の番の人(女・黒いTシャツ・厚い手ぶくろ・灰のついたブーツ)'),
 'whiteshirt': P('白いシャツの会社員', 'Office worker', 'f', 'n1218h118-n_out', '完ぺき主義。毎週、自分に危険な昼ごはんを課している', '相席の会社員(女・まっ白なシャツ・そでまくりなし)'),
 'pecanlady': P('ピーカン売りの人', 'Pecan seller', 'f', 'n1218h118-l_belem', '両親のけんかを世界じゅうの人に決めてもらおうとしている', 'ピーカン売りの人(女・白い前かけ・手の中に木の実)'),
 'farmer': P('さつまいもの農家の人', 'Farmer', 'm', 'n1217h170-m_market', 'とても背が高くて、とても声が小さい。いもには名前と思い出がある', '農家の人(男・とても背が高い・オーバーオール・土のついた手)'),
 'dogman': P('大きな犬の飼い主', 'Dog owner', 'm', 'n1218h185-l_lead', '犬に引っぱられて生きている。あやまるのが早い', '大きな犬の飼い主(男・緑のシャツ・小馬くらいの灰色の犬)'),
 'front': P('ホテルのフロント', 'Hotel front desk', 'f', 'n1218h154-l_front', '都会の人のふりがじょうず。ほっとすると、いなかの言葉が出る', 'ザ・ジュールのフロント(女・濃い色の細い上着・まとめた髪)'),
 'poolguy': P('プールの係', 'Pool staff', 'm', 'n1221h131-b_riverside', '固まった客を何人も助けてきた。じつは自分もはしまで行ったことがない', '屋上プールの係(男・白いシャツ・積んだタオル)'),
 'doorman': P('ドアマン', 'Doorman', 'm', 'n1218h170-n_bell', '負けずぎらい。相手は大きな目玉の彫刻', 'ホテルのドアマン(男・長い上着と帽子・腕組み)'),
 'towerlady': P('展望台の案内係', 'Tower guide', 'f', 'n1218h118-l_askme', '笑顔は一流、高い所は大の苦手。景色は人から聞く', '展望台の案内係(女・紺の上着・窓に背中を向けている)'),
 'porchman': P('望遠鏡の年配の人', 'Man at the telescope', 'm', 'n254h154-a_flea', '毎晩、家の明かりを見に来る。妻の話になると若くなる', '望遠鏡の年配の人(男・白いひげ・帽子・古い腕時計)'),
 'deskgirl': P('会社員の人', 'Office worker', 'f', 'n1218h116-l_bridge', '休みたいと言えない人。牛の銅像にだけ本音を言う', '昼休みの会社員(女・赤いシャツ・首から名札・サンドイッチ)'),
 'quietman': P('博物館の入口の人', 'Museum door staff', 'm', 'n1218h154-n_church', '低い声で、待つことを知っている人。急がせない', '博物館の入口の人(男・紺の上着・両手を前に)'),
 'pongqueen': P('卓球のおばあさん', 'Ping-pong lady', 'f', 'n1219h154-s_hat', '負け知らず。つえは相手を油断させるため', '卓球のおばあさん(女・紫のワンピース・つえとラケット)'),
 'motorman': P('路面電車の運転士', 'Trolley driver', 'm', 'n1218h116-l_tram', '電車を家族のように「彼女」とよぶ。機嫌をとるのも仕事', '路面電車の運転士(男・紺の制帽と上着・手は電車のかべに)'),
 'planemom': P('飛行機を待つ人', 'Woman by the speaker', 'f', 'n1218h201-l_rider', '機長の娘の声を無線で聞きに来る。車輪が着くまで息を止める', '広場の人(女・黄色い上着・スピーカーを見上げる)'),
 'hatman': P('帽子の人', 'Hat maker', 'm', 'n1218h154-n_park', '人の頭を本のように読む。言葉は少なく、手は急がない', '帽子の人(男・年配・茶色い前かけ・両手でハットのつばを持つ)'),
 'bootlady': P('ブーツ売り場の人', 'Boot seller', 'f', 'n1217h107-z_choc', 'サイズの数字を信じない。足音で分かるという', 'ブーツ売り場の人(女・茶色い前かけ・片手にブーツ)'),
 'drover': P('牛追いのドローバー', 'Drover', 'm', 'n1221h154-b_pmahout', '人には照れ、牛には敬語。待つのが仕事の半分', '牛追いのドローバー(男・1800年代の服・革の足おおい・ブーツ・ハット)'),
 'shovelman': P('シャベルの人', 'Man with a shovel', 'm', 'n1217h185-f_tbill', '行進のいちばんうしろの人。拍手されたことがない', 'シャベルの人(男・年配・作業着・大きなシャベル)'),
 'dancer': P('おどりの先生', 'Dance teacher', 'm', 'n1218h154-l_fado', '下手な人ほど大好き。母の台所で教わった', 'おどりの先生(男・黒いシャツ・大きなバックル・つやつやのブーツ)'),
 'tentlady': P('ワタバーガーの店員', 'Burger shop staff', 'f', 'n1218h154-n_brk', 'にこにこしたまま、番号札を見張る', 'ワタバーガーの店員(女・オレンジ色のシャツ・番号札を持つ)'),
 'agent': P('チェックインの係員', 'Check-in staff', 'f', 'n1218h154-n_gateag', '別れに弱く、何でも大げさ。ハットの扱いにはうるさい', 'チェックインの係員(女・紺の制服・胸に手・会社のマークなし)'),
 'officer': P('保安検査の係官', 'Security officer', 'm', 'n139h114-sec_n1', '声の高さが一日じゅう変わらない。パイのことだけ、少し熱い', '保安検査の係官(男・紺の制服)'),
 'linelady': P('保安検査の列の係', 'Security line staff', 'f', 'n262h133-hnd_security', '並ぶ人みんなの話を知っている。仲直りさせるのが得意', '列の係(女・制服・口に手をそえて小声)'),
 'bigfella': P('ブーツの大きな人', 'Big man in boots', 'm', 'n1218h201-l_cab', '牛もヘビも平気、海だけがこわい。くじで旅が当たってしまった', '搭乗口の大きな人(男・ひげ・大きなバックル・ひざに小さなアヒルの浮き輪)'),
}

FRIEND = dict(name='Josie', g='f', art='n1220h139-sg_rider', head=139, look='友達ジョージー(女・そばかす・長い三つ編み・よく手入れしたうす茶色のハット・丸めた古い地図)',
 sig=("Crown down, chin up. That's how I live!", "ハットはさかさま、あごは上げて。それが、わたしの生き方！"),
 ask=("Do you have a phone? I want to send you a map from before this street had a name.", "スマホある？この通りに名前がつく前の地図を、送ってあげたいの。"),
 bye_jp='馬に、あなたのことを話しておくね。', nice=("Thank you. Your hat was easy to watch.", "ありがとう。いいハットだから、見ているのが楽しかったです。"),
 react=[("Yes! You're on my map now, right in the middle.", "やった！わたしの地図に入ったよ。どまんなかに。"), ("Of course! My horse doesn't text back.", "もちろん！うちの馬は、返事をくれないからね。"), ("Well, aren't you sweet! Here, that's my number.", "まあ、うれしいこと言うね！はい、これが番号。")],
 persona="Warm, funny, a little strict about hat manners. Rides horses in the morning and reads old maps at night. Says 'Howdy' once, then talks plainly.",
 chat=dict(msgs=["Howdy! It is Josie from Dallas. I am in Honolulu now!", "My oldest map says there is a horse trail near a big green valley. Come and walk it with me!", "Bring your hat. It is windy here. If someone says Is this your hat, say: Yes, thank you for catching it!"],
   cands=["I will come and walk with you!", "Is there a horse, too?", "Yes, thank you for catching it!"],
   react=[(['horse', 'ride'], "Two horses! One is very polite."), (['walk', 'come', 'sure', 'yes', 'ok', 'okay', 'great'], "Great! Wear good shoes. Mine are boots."), (['thank', 'thanks', 'hat', 'wind'], "Ha! You remembered your manners.")],
   dflt="Ha ha! I will draw you on the map!", bye="I'll tell my horse about you.", afterT="Somebody caught your hat? Good. Hats have good friends.", afterE="Thank you for walking with me. I wrote your name on the map!"),
 reunion=dict(
  hi=[("Howdy, stranger! Just kidding. It's %s! Where's your hat?", [("Josie! It is in my bag.", "In the bag? Oh, we have to talk."), ("On my head, see?", "And the right way round! I'm so proud."), ("You found me!", "I had a map!")]),
      ("Hold still. I'm drawing you on my map. It's me, %s!", [("Make me tall, please!", "I only draw the truth. ...Okay, a little taller."), ("Josie! Where am I on it?", "Right next to the best pie in town."), ("Am I lost?", "Not anymore!")]),
      ("My boots knew your voice before I did! It's %s!", [("Smart boots!", "Smarter than my horse. Don't tell him."), ("How is your horse?", "He asks about you. With his ears."), ("Your boots are dusty!", "That's not dust. That's a good morning.")])],
  ask=[("Did you put your hat down the right way today?", [("Upside down, every time!", "Good. Your luck is still in there."), ("I forgot once.", "Pick it up, say sorry, and we'll never speak of it.")]),
       ("Did you take a road with no name yet?", [("Yes, by mistake!", "Those are the best ones. I'll name it after you."), ("Only big roads.", "Turn left once. Just once. For me.")]),
       ("Guess where my foot got stuck this morning?", [("In your boot?", "Close! In the stirrup. I hopped around the whole barn."), ("In a pie?", "Ha! I wish! In the stirrup.")])],
  bye=[("Crown down, chin up. That's how I live! See you, King!", "See you, Josie!"), ("My horse hates waiting. Bye now!", "Give him an apple from me!"), ("If you get lost, look for me. I'm in the corner of the map!", "I will! Bye!")]),
)
# ダラスに遊びに来ている友達。人柄・決まり文句・チャット・再会は、マイアミの設定(nc_mia.py の FRIEND)と同じ文にそろえた(2026-12-29 の写し)
VISITOR = dict(name='Danny', city='Miami', trouble_at='immig1', trouble_who='Airport volunteer', trouble_art='n1219h154-s_guide', event_at='x_park',
 art='n1218h154-l_luzia', head=154, look='友達ダニー(男・黒い短い髪・白いグアジャベラを外に出して着る・手にコーヒーのカップがのった紙のふた)',
 sig=("Slam it down and tell me everything!", "ドミノをたたきつけて、全部話してよ！"),
 persona="Talkative and warm. Plays dominoes with his four uncles and swims in the ocean every morning. Talks about his family all the time. Says 'Dale!' when something is decided.",
 chat=dict(msgs=["It is Danny! I am in Dallas now. Do you know where the ocean is here? I asked three people. They laughed!", "Come and play dominoes with me. I brought the box from home. My uncles counted every tile before I left!", "Oh, and your hat! If you wear one inside, someone may say: You can hang it over there. Then say: Thank you, I will!"],
   cands=["I will come and play!", "There is no ocean there!", "Thank you, I will!"],
   react=[(['domino', 'dominoes', 'play', 'tile'], "Dale! You sit on my left. That is the lucky side."), (['come', 'sure', 'yes', 'ok', 'okay', 'great'], "Yes! I will save you a chair and a snack!"), (['ocean', 'sea', 'beach', 'no'], "No ocean! But the sky is so big that I almost swam in it."), (['hat', 'hang', 'thank', 'thanks'], "Good. My mom says manners are free, so take two.")],
   dflt="Ha ha! I will tell my uncles you said that!", bye="I'll save you the chair next to my uncles.", afterT="You hung up your hat? My mom would hug you!", afterE="You played so well that I told my uncles you lost. It is safer!"),
 reunion=dict(
  hi=[("Hey! It's me, %s! I have only one coffee today, so I have a free hand!", [("Danny! Give me that hand!", "Here! Careful, it's a little sticky."), ("Where are your uncles?", "At home, talking about my hair!"), ("You look so awake!", "I swam before breakfast. The fish say hi!")]),
      ("No way! Cousin! It's %s, from Miami! My mom said I would find you!", [("Your mom knows everything!", "Everything! It is a little scary."), ("Hello, cousin!", "Ha! You remembered! That makes it official."), ("Did you eat today?", "Hey, that is my mom's question!")]),
      ("I heard a small robot voice, and I ran! It's %s!", [("You heard Lulu?", "From two streets away! She is loud, like family."), ("You are out of breath!", "I stopped to talk to five people on the way."), ("Did you bring dominoes?", "Always. Listen to my pocket. Clack, clack!")])],
  ask=[("What time did you wake up? I saw the sun come up!", [("Very early, too.", "Then you are one of us! Morning people!"), ("Not early. Sorry!", "No problem. The sun comes back tomorrow.")]),
       ("Who did you call today? You have to call somebody!", [("I called my family.", "Good! Tell them Danny says hi."), ("Nobody yet.", "Then call now. I will hold your bag!")]),
       ("Did you share a coffee with anyone here?", [("Yes, with Lulu.", "She drinks coffee? Oh, she just holds it. Cute!"), ("No, I drank it alone.", "Alone? A coffee gets sad that way!")])],
  bye=[("I have to go. My uncle is alone with the good chair!", "Run, Danny! Save the chair!"), ("See you by the water! Slam it down and tell me everything!", "See you, cousin!"), ("Eat something! That is not me, that is my mom.", "Ha ha! I will! Bye!")]),
)
FRONT_LETTER = ("Hold on, King. You've got mail. Real mail, with a stamp and everything.", "ちょっと待って、キングさま。お手紙が来てます。本物の、切手までついたやつ。", "Sure thing. I read the postcard side. ...Only the picture!", "どういたしまして。はがきのほう、見ちゃいました。……絵だけですよ！")

LOCAL_FIN = {'bye': ["Take care, now!", "Bye, y'all!"]}
BREAK = [('shop1', 'nokanpe', [1]), ('hotel1', 'nokanpe', [0]), ('dep_checkin1', 'nokanpe', [0]), ('dep_gate1', 'nokanpe', [4])]
NAMES = dict(person='Josie / Gloria / Biscuit / Matilda / Rosie / Kevin / Robin Hood / Cinderella', place='Texas / Melbourne / Porto / Hawaii / Mexico', brand='Skylink', people='Texan', local="howdy / y'all / fixin' / brisket / okra / pecan / mesquite")
DREAM_TIP = ('In Texas, people like a hello before a question. Say "Howdy!" or just "Hi!" first, and then ask.', 'テキサスでは、何かを聞く前のあいさつが好かれるよ。まず「Howdy!」か「Hi!」と言って、それから質問しよう。')
FACTS = ["At DFW Airport, volunteers walk around with friendly dogs. On those days, you can pet a dog before your flight.",
         "In Dallas, there is a park on top of a highway. It is called Klyde Warren Park.",
         "In Fort Worth, longhorn cattle walk down a brick street twice a day. It takes about eight minutes."]
FACT_SRC = ['https://dallasnews.com/business/airlines/2023/11/22/pet-a-pup-work-out-the-kinks-and-get-your-game-on-8-of-dfw-airports-hidden-gems', 'https://www.klydewarrenpark.org/klyde-warren-faqs', 'https://www.fortworth.com/blog/stories/post/what-to-expect-at-the-fort-worth-cattle-drive/']
STAYREF = dict(t24='Not so fast, now. Twenty-four hours here first. Come back after {T}. The brisket needs that long, too.', arr='Your boots are still warm from the plane! That ticket wants one full day in Texas first.',
               tom='You are a day early, sugar. Your flight is tomorrow. Go look at the sky.', later='It is a bit soon for your flight. Get yourself a pie and come on back.', again='You again! Same answer, same smile. Not today.')

TEACHERS = dict(
 f=dict(name='Nancy', voice='en-US-NancyNeural', trait='声の大きいパイ焼き名人。失敗談ほど楽しそう', **{'from': 'Kentucky'}, line=[
   "Well, get in here! I'm Nancy, and that smell is only half my fault.", "I'm from Kentucky. I came for one weekend and never left. You?", "Japan! Do y'all have pie there? I've got work to do.",
   "All around the world? Sit down and start at the beginning.", "Chat away! If you get stuck, wave your hands. I'll guess.", "Bye now! Take a slice for the road. The black part's extra."]),
 m=dict(name='Wade', voice='en-US-TonyNeural', trait='雲をながめるのが好きな、ゆっくり話す人。間をこわがらない', **{'from': 'Kansas'}, line=[
   "Afternoon, or whatever it is. I'm Wade. Pull that chair over to the window.", "Kansas is home. Flat land, tall clouds. Where's yours?", "Japan. I hear your trains are never late. Our clouds are.",
   "Around the whole thing, huh? Then you've been under a lot of sky.", "No rush. A word is like a cow. It comes when it's ready.", "Look up on your way out. There's a good one over the parking lot."]))

# (語, 絵が無いときの絵文字, 形, 組, 日本語の意味=報告用)
WORDS = [
 ('tie', '👔', 'a', 'A', 'ネクタイ'), ('heel', '👢', 'a', 'A', 'かかと'), ('jar', '🫙', 'a', 'A', 'ふたつきのびん'), ('thumb', '👍', 'a', 'A', '親指'), ('puppy', '🐶', 'a', 'A', '子犬'), ('stomach', '😋', 'a', 'A', 'おなか・胃'),
 ('leash', '🦮', 'a', 'B', '犬のひも'), ('stain', '👕', 'a', 'B', 'しみ'), ('eyelid', '😉', 'an', 'B', 'まぶた'), ('porch', '🏡', 'a', 'B', '玄関先'), ('rocking chair', '🪑', 'a', 'B', 'ゆりいす'), ('creek', '🏞️', 'a', 'B', '小川'), ('yawn', '🥱', 'a', 'B', 'あくび'), ('ash', '🔥', 'mass', 'B', '灰'),
 ('flood', '🌊', 'a', 'C', '大水'), ('herd', '🐄', 'a', 'C', '動物の群れ'), ('hay', '🌾', 'mass', 'C', '干し草'), ('barn', '🏚️', 'a', 'C', '納屋・車庫'), ('cane', '🦯', 'a', 'C', 'つえ'), ('saddle', '🐴', 'a', 'C', '鞍'), ('lasso', '🤠', 'a', 'C', '投げなわ'), ('cactus', '🌵', 'a', 'C', 'サボテン'),
 ('rattlesnake', '🐍', 'a', 'D', 'ガラガラヘビ'), ('shelves', '🗄️', 'pl', 'D', '棚'), ('mesquite', '🪵', 'a', 'D', 'メスキートの木'), ('eyeball', '👁️', 'an', 'D', '目玉'), ('pumpkin', '🎃', 'a', 'D', 'かぼちゃ'), ('squeak', '🚋', 'a', 'D', 'キーッという音'),
]
DRINKS = [('an iced tea', 'iced tea', '🧊'), ('a peach soda', 'peach soda', '🥤'), ('a lemonade', 'lemonade', '🍋')]
CAFE_SAY = [("Come on in! Sit anywhere. What are you drinking?", "One {d}, big as Texas. Use both hands.", "Did that {d} hit the spot?", "Good! I'd fill it again, but then you'd never leave."),
            ("Hey there, sunshine. Something cold?", "Here's your {d}. Mind the ice, it jumps.", "You finished the whole {d}? All of it?", "Well, I'm impressed. My cousin still has his from Tuesday."),
            ("You're back! I told the kitchen you would be.", "Your {d}. I put the good straw in it.", "Need a bigger glass for that {d} next time?", "Thought so. I'll go look for a bucket.")]
MENU_Q = "All right, what are we doing next?"
ACK = ["Well, I'll be!", "You don't say!", "Now that's a story.", "I'd love to see that.", "Same thing happened to my uncle.", "Big smile, I love it.", "Keep going, I'm all ears.", "Texas is lucky to have you!"]
TOPICS = ["Fatty or lean? What did you say at the counter?", "Did you meet a longhorn up close?", "What was the biggest thing on your plate today?", "Did anybody call you honey today?", "What shape was the best cloud you saw?",
          "Did you try on a cowboy hat?", "Would you swim out over the street?", "Did you hear the trolley sing?", "Who did you wave at today?", "What does Texas smell like to you?"]

STALK = dict(
 sets={2: [('hello', "It smells like smoke in here!", "That's not smoke. That's lunch.", "Ha ha! Then I am very hungry."), ('seat', "Can I put my hat here?", "Upside down, friend. Now you can.", "Upside down. Thank you!")],
       3: [('tips', "What do people drink with this?", "Ask for a Coke. Then they'll ask you what kind.", "What kind? Isn't Coke just Coke?"), ('local', "Is your hometown near here?", "Real near. Only four hours by car.", "Four hours is near?"), ('weather', "Is it always this windy?", "Windy? That's just the sky saying hi.", "It almost took my hat!")],
       4: [('wait', "Is this the line?", "It's the tail of it. The front's in another town.", "Ha ha! Good thing I brought a book."), ('praise', "Your boots are beautiful.", "They were my grandpa's. They still know the way home.", "Those are smart boots!"), ('hello', "How are you today?", "Fine as frog hair. That means very, very good.", "But frogs have no hair!"), ('place', "What is that long, sad sound?", "A freight train. Count the cars. I dare you.", "I gave up at fifty!")],
       5: [('place', "Why is everything so big here?", "We had the room, so we used it.", "Even the napkins?", "Even the goodbyes. Ours take an hour.", "Then let's start now!"),
           ('weather', "Look at that dark cloud!", "Give it ten minutes. It'll change its mind.", "It sounds like my friend Lulu.", "And my aunt. She's bought one hat six times.", "Six times? The same hat?"),
           ('tips', "What do I say to a longhorn?", "Nothing. Let him go first.", "Does he say something?", "With his eyes. Mostly, he says grass.", "I look like that before breakfast!"),
           ('local', "Do you know all these people?", "No, but I wave at every one of them.", "Do they wave back?", "Always. You can't leave a wave hanging.", "Then hello, everybody!")],
       6: [('hello', "You look very proud today.", "My daughter drove the tractor. All by herself.", "Wow! Is she a big girl now?", "She has two kids of her own. She was scared till today.", "It is never too late!"),
           ('tips', "What is in that little notebook?", "Good places for pie. It's private.", "Can I see just one line?", "One. Quick. ...That's enough.", "I saw it! It said peach!"),
           ('weather', "Do you like the summer here?", "Nobody likes it. We just brag about it.", "How hot does it get?", "The hens lay boiled eggs.", "That saves time!"),
           ('local', "What do you love about this place?", "How low the sky starts.", "How low does it start?", "Right at your ankles. There's no hill in the way.", "I should look down more!")]},
 close="Good visiting with you. Take care, now!",
 bye=["Y'all be good out there!", "Say hey to the longhorns for me!", "Don't let anybody sit on your hat!", "Well, that pie won't eat itself. Bye!", "Come find me next time. I'll be right here, probably."],
 first_ft=("Well, look who it is! Sit down before the pie's gone.", "Thank you! Is it peach?"),
 talk={2: [(["Hungry is the right way to be. So, what brings you to Dallas?", "You learn quick. So, what brings you to Dallas?"], "We are going around the world. We came from Miami."), ("Around the world, and you stopped for us! What do you want to see?", "A big sky, and a cow with long horns."), ("That's easy. Look up, then look left. Which one first?", "The cow. The sky can wait.")],
       3: [(["Not here! They're all Coke, even the orange one. So, did you find your cow?", "You get used to it. So, did you find your cow?", "Hold on to it, then! So, did you find your cow?"], "Yes! He walked right past us. He was so calm."), ("Did he look at you?", "Yes. I think he felt sorry for me."), ("Ha! They do that. What did you do after?", "I went to buy socks. I came out with boots.")],
       4: [(["You'll finish it, too. So, what did you learn in Texas?", "Smarter than me, some days. So, what did you learn in Texas?", "And that's how fine I am! So, what did you learn in Texas?", "Fifty's good for a beginner. So, what did you learn in Texas?"], "Hats go upside down, and never on the bed."), ("Somebody raised you right! What are you taking home?", "A bag of pecans, and the smell of smoke."), ("That smell will outlive the pecans. Where to next?", "Honolulu. I want to put my new boots in the sea."), ("Take them off first, friend.", "Oh. That is a very good idea!")]})
TROUBLE = []
CITY_ASK = [("Did a longhorn look at you here?", [("Yes, right in the eyes!", "Me too! I said sorry, and I don't know why."), ("Not yet.", "Stand still and act like grass.")]),
            ("Did you eat the smoky meat here?", [("Yes, with my hands!", "Good! My shirt still smells like it."), ("Not yet.", "Go hungry, and don't ask for salad!")])]
TRIP = dict(air_in='American Airlines', air_out='American Airlines', day_in='Dallas. No passport line, just a dog and a big hello.', day_out='Dallas. A long flight over the ocean today.', line='Dallas. Big sky, slow words.',
            night=['A dog named Biscuit said welcome first. Hello, Dallas!', 'The city lights went all the way to the edge of the ground.'], album=['We came to Dallas.', 'We bought socks, and came out with boots.'])
STAMP = ['#e8a35a', '................', 'w..............w', 'ww............ww', '.www..tttt..www.', '...wwwttttwww...', '.....tttttt.....', '....tttttttt....', '....tktttkt.....', '.....tttttt.....', '......tTTt......', '......TkkT......', '.......TT.......']
NEXT_LETTER = dict(c='Honolulu', f='the little juice stand by the beach', t="Aloha, King and Lulu!\nA bird told me you are flying here from Texas.\nPlease take off your boots before you meet the sea.\nI will keep two cold juices in the shade!",
                   j="アロハ、キング、ルル！\nテキサスから飛んでくるって、鳥に聞いたよ。\n海に会う前に、ブーツはぬいでね。\n冷たいジュースをふたつ、日かげにとっておくね！", jf='浜辺の小さなジュース屋より')
PRAISE = ("Listen to you! You talk like you've got a seat here.", "まあ、聞いた？もう、うちの食卓に自分の席がある人の話し方だよ。")
CARL = dict(genre='ダンスの札', item='card', look=['💃', 'DANCE CARD'], ja='奥さんのダンスの札（テキサスのおどりの夜）', have='This is my wife\'s dance card, from a dance in Texas. Will you read it?',
            paper=['First dance: you. You stepped on my foot.', 'Second dance: you. The other foot.', 'Third dance: a tall cowboy asked me. I said no, thank you.', 'Fourth dance: you. A little better!', 'Last dance: you. It was always you.'],
            thanks=[['smile', 'Both feet! She kept that card for fifty years.'], ['surprise', 'A tall cowboy? She never told me about him! ...Always me. Thank you.']])
MUSIC = ('banjo', 'upright', 'woodblock', 'バンジョーと、ひづめのように歩く木の音')
VOICE_INTRO = 'en-US（南部の空気に近い、ゆっくりめの声を先に）'
VOICE_ROWS = [('入国審査官', 'en-US-RogerNeural', '男・年配'), ('空港係員', 'en-US-MichelleNeural', '女・中堅'), ('ホテル受付', 'en-US-MonicaNeural', '女・中堅'), ('カフェ店員', 'en-US-DavisNeural', '男・中堅'), ('タクシー運転手', 'en-US-SaraNeural', '女・中堅'), ('店員', 'en-US-AmberNeural', '女・若め')]
VOICE_STD, VOICE_LOCAL = ('en-US', 'en-CA', 'en-GB', 'en-AU'), ('en-US', 'en-CA', 'en-GB')

# ---- 先生とのフリートーク(試作2の形: talkq1228_data.py の行の書き方) ----
TALKQ = dict(f='''Get back in here! I saved you the crispy corner.|You came back! I told that pie you would.|Well, isn't that something!|Oh, I'm stealing that story!|Bless your heart, I love it!
I dropped a pie on the porch, and the whole street came to help me eat it! ;; What *do* you *bake* at home? ;; I bake bread./I bake cookies./I bake a cake. ;; You bake {something good} at home. *Did* you *bake* it for a friend? ;; Yes, I baked it for a friend. ;; but it was a little black
Somebody waved from a truck, so I waved back for a whole block! ;; Who *did* you *wave* at today? ;; I waved at a driver./I waved at a dog./I waved at nobody. ;; You waved at {someone} last time. *Did* you *wave* again today? ;; Yes, I waved again today. ;; and he waved back
My quilt has a patch from every shirt I ever tore. ;; What old thing *do* you still *wear*? ;; I wear an old shirt./I wear an old sweater./I wear an old hat. ;; You still wear {something old}. *Did* you *pack* it for this trip? ;; Yes, I packed it for this trip. ;; because it is so soft
A long train went by last night, and I counted every car! ;; What *did* you *count* on this trip? ;; I counted cows./I counted planes./I counted clouds. ;; You counted {things} on this trip. *Did* you *count* more today? ;; Yes, I counted more today. ;; but I stopped at ten
My new boots squeak. The whole library turned around! ;; What shoes *did* you *pack*? ;; I packed running shoes./I packed black shoes./I packed my old boots. ;; You packed {shoes}. *Did* you *walk* far in them? ;; Yes, I walked far in them. ;; so I need a chair
I can't find my glasses. ...Oh. They're on my head! ;; What *do* you *lose* all the time? ;; I lose my keys./I lose my phone./I lose my umbrella. ;; You lose {your things} all the time. *Did* you *find* everything this morning? ;; Yes, I found everything. ;; because Lulu helped me
My neighbor brought me peaches, so I gave her a pie. She gave me more peaches! ;; What *did* you *share* with a friend? ;; I shared my lunch./I shared a cake./I shared an umbrella. ;; You shared {something} with a friend. *Did* someone *share* a table with you here? ;; Yes, a lady shared her table. ;; and we talked a lot
One little house rule, honey. Hats come off at this table. ;; Where *do* you *hang* your hat? ;; I hang it by the door./I hang it on a chair./I hang it on the wall. ;; I told you my rule about hats. *Did* you *hang* something up today? ;; Yes, I hung up my coat. ;; so it is not on the floor''',
 m='''Well, there you are. The window's open.|Back again. I kept an eye on your cloud.|Well, how about that.|Huh. I can picture it.|That's worth keeping.
A cloud like a big boot went over this morning. It took its time. ;; What *did* you *notice* in the sky today? ;; I noticed a big cloud./I noticed a bird./I noticed the moon. ;; You noticed {something} in the sky. *Did* you *look* up again today? ;; Yes, I looked up again. ;; and it was so blue
I sat outside and watched the rain walk across a field. ;; Where *do* you *hide* from the rain? ;; I hide in a cafe./I hide in a shop./I hide under a tree. ;; You told me where you hide from the rain. *Did* you *listen* to the wind here? ;; Yes, I listened to the wind. ;; because it was loud
My truck wouldn't start, so I walked. I saw a lot more that way. ;; What *did* you *pass* on your way here? ;; I passed a park./I passed a food truck./I passed a big hotel. ;; You passed {a place} on your way. *Did* you *stop* there today? ;; Yes, I stopped there. ;; and I took a photo
I know one song on the banjo. My dog leaves the room. ;; What *do* you *play* for fun? ;; I play cards./I play the guitar./I play games on my phone. ;; You play {something} for fun. *Did* you *play* with Lulu? ;; Yes, I played with Lulu. ;; but she won
I stood an hour for barbecue. I'd do it again tomorrow. ;; What *did* you *stand* in line for? ;; I stood in line for lunch./I stood in line for coffee./I stood in line for a ticket. ;; You stood in line for {something}. *Did* you *make* a friend in line? ;; Yes, I made a friend in line. ;; so it was fast
A long, straight road is good for thinking. ;; What *do* you *think* about on a long flight? ;; I think about food./I think about my family./I think about my bed. ;; You think about {something} on a long flight. *Did* you *tell* someone about it? ;; Yes, I told my friend. ;; and we laughed
My hat blew into a creek once. A cow looked at it, and then at me. ;; What *did* you *catch* in your hands? ;; I caught a ball./I caught a hat./I caught nothing. ;; You caught {something} in your hands. *Did* you *throw* it to someone? ;; Yes, I threw it to a boy. ;; and he laughed
One thing about this room. We wait till a person's done talking. Slow is fine here. ;; Who *do* you *trust* with a secret? ;; I trust my mother./I trust my friend./I trust my dog. ;; I told you slow is fine here. *Did* you *speak* slowly to someone today? ;; Yes, I spoke slowly to a driver. ;; and he smiled''')
TALK_KEEP = 'cow cows cloud clouds cards keys umbrella lunch truck pie cookies plane planes boots pecans peach peaches banjo quilt'
TALK_PAST = 'bake:baked wave:waved pack:packed count:counted share:shared hang:hung notice:noticed hide:hid pass:passed throw:threw trust:trusted'
TALK_NOD = dict(f='us', m='soft')

# ---- 前の町・次の町(名前だけ)。prev2=2つ前 prev=1つ前 next=次 ----
NEIGHBORS = dict(prev2=('クスコ', 'Cusco', -71.94, -13.54), prev=('マイアミ', 'Miami', -80.29, 25.79), next=('ホノルル', 'Honolulu', -157.92, 21.32), air='American Airlines')
THIS_LETTER = dict(c='Dallas', f='the fire keeper at the smoky lunch place', t="Hello from Dallas!\nOur fire has been awake all night, waiting for you.\nWalk slow, say hi to everybody, and save room for pie.\nP.S. Your coat will smell like us for a week. Sorry!",
                   j="ダラスから、こんにちは！\nうちの火は、ひと晩じゅう起きて、おふたりを待っています。\nゆっくり歩いて、みんなにあいさつして、おなかにパイの場所をあけておいてね。\n追伸　コートは一週間、うちのにおいがします。ごめんなさい！", jf='煙の香りの食堂の、火の番より')

# ルルのおっちょこちょい(後半の町は2つ。寄り道の場面の、選択のない番のあと)
CLUMSY = [('x_tower', 3, 'I looked from the wrong side. My foot is very far away.'), ('x_boots', 3, 'I tried some boots, too. They were on the wrong feet. Your feet.')]
