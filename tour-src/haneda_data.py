# -*- coding: utf-8 -*-
# 世界一周編 1日目「羽田から出発」(タスク043)。チェックイン → 保安検査 → 出国 → 出発ゲート → 搭乗 → 機内(深夜便)。
# ※会話文はすべて仮(台本は後から差し込む)。差し込むときは、場面の id・bg・sp・words の形は変えず、pairs と intro だけを入れ替える。
#   券ごとの出し分け: _ow = oneworld(Qatar Airways・ドーハ乗り継ぎ) / _star = Star Alliance(Turkish Airlines・イスタンブール乗り継ぎ)。
#   便の時刻・便名は物語の中の架空(実在の便の時刻ではない。作る直前に公式で確認する)。会話に「復習」「テスト」の言葉は使わない。
# 秘密イベントの下地: hnd_gate_ow / hnd_gate_star は keep='hnd1' を持つ。この場面を最後まで遊ぶと、ルルが小さな忘れ物を拾ってカバンに入る
#   (保存は既存の kanpe-tour-save-v1 の keep。画面では予告せず、設定のルルのポケットの記録帳に静かに載るだけ)。回収の場面(帰国の羽田)はまだない。
# タスク057 第2弾(2026-11-25): 羽田の11場面を新しい会話の流れ(061・flow2)へ。選ぶのは1場面に1回だけ(日本語の短い単語カード2枚。羽田・日本国内なので現地カードはなし)。
#   カード → 見本の英語が音声だけ → カンペ(文字) → 声に出す → 間違えたら自動おてほん(074) → 相手の反応(rep)。ほかのターンは固定文(カンペを読んで声に出す)。
#   カードにしたターン(0始まり): checkin_*=2(席)・sec=2(液体)・exit=2(旅の目的)・gate_*=2(ひとこと)・board_*=2(ブリッジのあと)・plane_*=2(荷物入れのあと)・return=3(お礼)。
#   ターンの数(5往復)と順番は変えていない。カードの前後の相手の一言は、どのカードでも筋が通るよう最小限だけ整えた(checkin の「Yes, a window seat.」は rep へ、
#   gate の「Yes,」・plane の「Of course.」は rep と重なるので外した)。fork の語=カードを出してからタップするまでの時間を裏で測る語(061の forkNote/noteWord)。words の5語は残す。
#   hnd_gate_ow / hnd_gate_star の keep='hnd1'(秘密イベントの下地。hnd_return の出現条件)は変換後もそのまま。
#   hnd_return(053の分かれ目2か所)は、「お礼」の1か所だけをカードに、「木の飛行機を見つけた」の側は固定文のターン(本線の返事・rep つき)に戻した。計測語は 'thank' に寄せた('airplane' は外した)。
from window_data import star, O, OT, T


def add(D):
    def d(id, who, bg, sp, intro, pairs, words, **kw):
        D.append(dict(id=id, who=who, bg=bg, sp=sp, intro=intro, pairs=pairs, words=words, **kw))

    # ---- チェックイン(券ごとに航空会社がちがう) ----
    d('hnd_checkin_ow', 'Qatar Airwaysのチェックイン係', 'checkinQ', 'qr_checkin', '羽田空港の夜。Qatar Airwaysのカウンターで、係の人が笑顔で待っている。', [
        ("Good evening. Welcome to Qatar Airways. Where are you flying tonight?", "こんばんは。カタール航空です。本日はどちらまで？", "*We* *are* *flying* *to* *Doha*, *then* *Nairobi*.", "ドーハを通って、ナイロビへ行きます。"),
        ("Passports, please. Do you have any bags to check in?", "パスポート、お預かりしますね。お預けのお荷物は？", "*Yes*. *One* *suitcase*, *please*.", "はい。スーツケースを1つお願いします。"),
        OT("Please put it on the scale. Thank you. It is fine.", "では、こちらにのせてください。…はい、重さ大丈夫です。お席のご希望は？", [
            O('window', "Can I have a window seat?", "窓側の席をお願いできますか。", card='窓側', ico='🪟',
              rep=("Yes, a window seat.", "窓側ですね。お取りしました。")),
            O('aisle', "Can I have an aisle seat, please?", "通路側の席をお願いできますか。", card='通路側', ico='🚶',
              rep=("Yes, an aisle seat.", "通路側ですね。お取りしました。"))],
           cards=1, fork={'tw': ['window seat']}),
        ("Your flight leaves late tonight.", "本日は、深夜の出発になりますね。", "*What* *time* *does* *boarding* *start*?", "搭乗は何時からですか。"),
        ("About forty minutes before. Here are your boarding passes. Have a good trip!", "出発の40分前くらいからですね。こちら、搭乗券です。いってらっしゃいませ。", "*Thank* *you*. *See* *you* *later*!", "ありがとう。またあとで！")],
        [("check in", "チェックインする"), ("suitcase", "スーツケース"), ("window seat", "窓側の席"), ("boarding pass", "搭乗券"), ("tonight", "今夜")], conv=1, flow2=1)
    d('hnd_checkin_star', 'Turkish Airlinesのチェックイン係', 'checkinT', 'tk_checkin', '羽田空港の夜。Turkish Airlinesのカウンターで、係の人が手をあげている。', [
        ("Good evening. Welcome to Turkish Airlines. Where are you flying tonight?", "こんばんは。ターキッシュ エアラインズです。本日はどちらまで？", "*We* *are* *flying* *to* *Istanbul*, *then* *Nairobi*.", "イスタンブールを通って、ナイロビへ行きます。"),
        ("Passports, please. Do you have any bags to check in?", "パスポート、お預かりしますね。お預けのお荷物は？", "*Yes*. *One* *suitcase*, *please*.", "はい。スーツケースを1つお願いします。"),
        OT("Please put it on the scale. Thank you. It is fine.", "では、こちらにのせてください。…はい、重さ大丈夫です。お席のご希望は？", [
            O('window', "Can I have a window seat?", "窓側の席をお願いできますか。", card='窓側', ico='🪟',
              rep=("Yes, a window seat.", "窓側ですね。お取りしました。")),
            O('aisle', "Can I have an aisle seat, please?", "通路側の席をお願いできますか。", card='通路側', ico='🚶',
              rep=("Yes, an aisle seat.", "通路側ですね。お取りしました。"))],
           cards=1, fork={'tw': ['window seat']}),
        ("Your ticket starts tonight, and your trip can be ten days to one year.", "世界一周の券、今日からのご利用ですね。期間は10日から1年までになります。",   # タスク188: 決まり(10日〜1年)は、券を初めて使うここで初めて言う(window_data.RULE_JIT)
         "*What* *time* *does* *boarding* *start*?", "搭乗は何時からですか。"),
        ("About forty minutes before. Here are your boarding passes. Have a good trip!", "出発の40分前くらいからですね。こちら、搭乗券です。いってらっしゃいませ。", "*Thank* *you*. *See* *you* *later*!", "ありがとう。またあとで！")],
        [("check in", "チェックインする"), ("suitcase", "スーツケース"), ("window seat", "窓側の席"), ("boarding pass", "搭乗券"), ("tonight", "今夜")], conv=1, flow2=1)

    # ---- 保安検査(券によらず1本) ----
    d('hnd_sec', '保安検査の係員', 'security', 'sec_n1', '保安検査の列。係員が、手ぎわよく次々と案内している。', [
        ("Next, please. Please put your bag on the belt.", "次の方どうぞー。かばんはこちらのベルトにお願いします。", "*Okay*. *Do* *I* *take* *out* *my* *laptop*?", "はい。ノートパソコンは出しますか。"),
        ("Yes, please. Put it in a separate tray.", "はい、出してください。パソコンだけ別のトレーに。", "*Here* *you* *are*. *What* *about* *my* *jacket*?", "どうぞ。上着はどうしますか。"),
        OT("Jackets off, please. Do you have any liquids?", "上着も脱いで、トレーにお願いします。液体物はお持ちですか？", [
            O('bottle', "Only a small bottle. It is empty.", "小さいボトルだけです。空です。", card='空のボトル', ico='🧴',
              rep=("An empty bottle. Thank you.", "空なら大丈夫です。どうぞ。")),
            O('none', "No, I have no liquids.", "いいえ、液体はありません。", card='液体なし', ico='🙅',
              rep=("No liquids. Thank you.", "はい、ありがとうございます。"))],
           cards=1, fork={'tw': ['liquids']}),
        # 2026-12-21(羽田の短縮 候補4・キング決定): 締めの前の1往復(ゲートを通って/こうですか)を削り、ゲートの案内は締めの台詞へ移した
        ("That is fine. Please walk through the gate. Have a safe flight.", "はい、ゲートどうぞ。…はい、大丈夫です。お気をつけて。", "*Thank* *you*. *Good* *night*!", "ありがとう。おやすみなさい！")],
        [("laptop", "ノートパソコン"), ("tray", "トレー"), ("jacket", "上着"), ("liquids", "液体"), ("empty", "空の")], conv=1, flow2=1)

    # ---- 出国審査(券によらず1本) ----
    d('hnd_exit', '出国審査の係官', 'immigH', 'officer', '出国審査の窓口。係官が、パスポートを受け取った。', [
        ("Passport and boarding pass, please.", "パスポートと搭乗券をお願いします。", "*Here* *you* *are*.", "どうぞ。"),
        ("Thank you. Where are you going tonight?", "どちらまで行かれますか？", "*We* *are* *going* *to* *Nairobi*, *in* *Kenya*.", "ケニアのナイロビへ行きます。"),
        OT("Nairobi, nice. Is this a business trip?", "ナイロビ…ケニアですね。お仕事で？", [
            O('world', "No. We are traveling around the world.", "いいえ。世界を旅しています。", card='世界一周', ico='🌏',
              rep=("Around the world? Wow.", "世界一周ですか。いいですね。")),
            O('vacation', "No. We are on vacation.", "いいえ。休暇で行きます。", card='休暇', ico='🏖️',
              rep=("A vacation. Lovely.", "ご旅行ですね。"))],
           cards=1, fork={'tw': ['business trip']}),
        # 2026-12-21(羽田の短縮 候補4・キング決定): 締めの前の1往復(カメラを見て/こうですか)を削った
        ("Wonderful. All done. Enjoy your trip!", "はい、どうぞ。お気をつけて。", "*Thank* *you*. *Goodbye*!", "ありがとう。さようなら！")],
        [("passport", "パスポート"), ("business trip", "出張"), ("around the world", "世界じゅうを"), ("camera", "カメラ"), ("enjoy", "楽しむ")], conv=1, flow2=1)

    # ---- 出発ゲート(背景は券で出し分け。ルルの拾い物=秘密イベントの下地: keep='hnd1') ----
    d('hnd_gate_ow', '出発ゲートの係員', 'hgateOW', 'gate_agent', '深夜の出発ゲート。大きな窓のむこうに、Qatar Airwaysの飛行機がとまっている。', [
        ("Good evening. Is this your first time on Qatar Airways?", "こんばんは。カタール航空のご利用は、初めてですか？", "*Yes*, *it* *is*. *Is* *this* *the* *gate* *for* *Doha*?", "はい、はじめてです。ここはドーハ行きのゲートですか。"),
        ("Yes, this is Gate 141. Boarding will start soon.", "はい、こちら141番です。もうすぐ搭乗が始まりますね。", "*Can* *we* *sit* *here* *and* *wait*?", "ここで座って待ってもいいですか。"),
        OT("Certainly. Please sit on any bench.", "どうぞどうぞ。空いているところにおかけください。", [
            O('quiet', "It is very quiet tonight.", "今夜はとても静かですね。", card='静か', ico='🤫',
              rep=("Yes, it is quiet at night.", "この時間は静かですよね。")),
            O('sleepy', "I am a little sleepy.", "ちょっと眠いです。", card='眠い', ico='😴',
              rep=("It is late, I know.", "遅い時間ですもんね。"))],
           cards=1, fork={'tw': ['bench']}),
        # 2026-12-21(羽田の短縮 候補4・キング決定): 締めの前の1往復(おそい便です/機内で眠ります)を削った
        ("Please wait here. I will call you when it is time.", "では、こちらでお待ちください。時間になったらご案内しますね。", "*Thank* *you*. *We* *will* *wait* *here*.", "ありがとう。ここで待っています。")],
        [("gate", "ゲート"), ("bench", "ベンチ"), ("quiet", "静かな"), ("late", "おそい"), ("asleep", "眠っている")], keep='hnd1', conv=1, flow2=1)
    d('hnd_gate_star', '出発ゲートの係員', 'hgateST', 'gate_agent2', '深夜の出発ゲート。大きな窓のむこうに、Turkish Airlinesの飛行機がとまっている。', [
        ("Good evening. Is this your first time on Turkish Airlines?", "こんばんは。ターキッシュ エアラインズのご利用は、初めてですか？", "*Yes*, *it* *is*. *Is* *this* *the* *gate* *for* *Istanbul*?", "はい、はじめてです。ここはイスタンブール行きのゲートですか。"),
        ("Yes, this is Gate 141. Boarding will start soon.", "はい、こちら141番です。もうすぐ搭乗が始まりますね。", "*Can* *we* *sit* *here* *and* *wait*?", "ここで座って待ってもいいですか。"),
        OT("Certainly. Please sit on any bench.", "どうぞどうぞ。空いているところにおかけください。", [
            O('quiet', "It is very quiet tonight.", "今夜はとても静かですね。", card='静か', ico='🤫',
              rep=("Yes, it is quiet at night.", "この時間は静かですよね。")),
            O('sleepy', "I am a little sleepy.", "ちょっと眠いです。", card='眠い', ico='😴',
              rep=("It is late, I know.", "遅い時間ですもんね。"))],
           cards=1, fork={'tw': ['bench']}),
        # 2026-12-21(羽田の短縮 候補4・キング決定): 締めの前の1往復(おそい便です/機内で眠ります)を削った
        ("Please wait here. I will call you when it is time.", "では、こちらでお待ちください。時間になったらご案内しますね。", "*Thank* *you*. *We* *will* *wait* *here*.", "ありがとう。ここで待っています。")],
        [("gate", "ゲート"), ("bench", "ベンチ"), ("quiet", "静かな"), ("late", "おそい"), ("asleep", "眠っている")], keep='hnd1', conv=1, flow2=1)

    # ---- 搭乗(同じゲート。ここで1区間めの券をちぎる) ----
    d('hnd_board_ow', '出発ゲートの係員', 'hgateOW', 'gate_agent2', 'アナウンスが流れた。搭乗がはじまる。', [
        ("Attention, please. Flight to Doha is now boarding.", "ご案内いたします。ドーハ行き、ただいまより搭乗を開始いたします。", "*Excuse* *me*. *Can* *we* *board* *now*?", "すみません。いま乗れますか。"),
        ("May I see your boarding passes and passports?", "搭乗券とパスポート、拝見します。", "*Here* *they* *are*.", "どうぞ。"),
        OT("Thank you. Please go down the bridge to the plane.", "ありがとうございます。そのまま、ブリッジをお進みください。", [
            O('length', "How long is the flight?", "フライトはどのくらいですか。", card='飛行時間', ico='⏱️',
              rep=("More than twelve hours.", "12時間ちょっと、ですね。")),
            O('sleep', "Can we sleep on the plane?", "機内で眠れますか。", card='眠れる？', ico='😴',
              rep=("Of course you can.", "ええ、ゆっくり眠れますよ。"))],
           cards=1, fork={'tw': ['bridge']}),
        # 2026-12-21(羽田の短縮 候補4・キング決定): 締めの前の1往復(長いフライトです/ありがとうございました)を削り、「ゆっくり休んで」は締めの台詞へ移した
        ("It is a long flight, so please get some rest. Have a safe flight!", "長旅ですね。どうぞ、いってらっしゃいませ。", "*Thank* *you*. *Goodbye*, *Tokyo*!", "ありがとう。さよなら、東京！")],
        [("board", "搭乗する"), ("bridge", "ブリッジ"), ("flight", "フライト"), ("rest", "休む"), ("safe", "安全な")], conv=1, flow2=1)
    d('hnd_board_star', '出発ゲートの係員', 'hgateST', 'gate_agent2', 'アナウンスが流れた。搭乗がはじまる。', [
        ("Attention, please. Flight to Istanbul is now boarding.", "ご案内いたします。イスタンブール行き、ただいまより搭乗を開始いたします。", "*Excuse* *me*. *Can* *we* *board* *now*?", "すみません。いま乗れますか。"),
        ("May I see your boarding passes and passports?", "搭乗券とパスポート、拝見します。", "*Here* *they* *are*.", "どうぞ。"),
        OT("Thank you. Please go down the bridge to the plane.", "ありがとうございます。そのまま、ブリッジをお進みください。", [
            O('length', "How long is the flight?", "フライトはどのくらいですか。", card='飛行時間', ico='⏱️',
              rep=("More than twelve hours.", "12時間ちょっと、ですね。")),
            O('sleep', "Can we sleep on the plane?", "機内で眠れますか。", card='眠れる？', ico='😴',
              rep=("Of course you can.", "ええ、ゆっくり眠れますよ。"))],
           cards=1, fork={'tw': ['bridge']}),
        # 2026-12-21(羽田の短縮 候補4・キング決定): 締めの前の1往復(長いフライトです/ありがとうございました)を削り、「ゆっくり休んで」は締めの台詞へ移した
        ("It is a long flight, so please get some rest. Have a safe flight!", "長旅ですね。どうぞ、いってらっしゃいませ。", "*Thank* *you*. *Goodbye*, *Tokyo*!", "ありがとう。さよなら、東京！")],
        [("board", "搭乗する"), ("bridge", "ブリッジ"), ("flight", "フライト"), ("rest", "休む"), ("safe", "安全な")], conv=1, flow2=1)

    # ---- 機内(深夜便。終わると世界マップの飛ぶ画面 → ナイロビ到着) ----
    # キングの決定(2026-12-14): スター券の羽田からの便はイスタンブール行き(チェックインの「イスタンブールを通って、ナイロビへ」と合わせる)。ゲート・搭乗・機内の台詞はイスタンブール行き。ゲートの絵の NAIROBI 表示は絵の直しリストへ
    d('hnd_plane_ow', 'Qatar Airwaysの客室乗務員', 'cabinQ', 'qr_crew', '機内。ライトがうすくなって、客室乗務員が小さな声で声をかけてくれた。', [
        ("Good evening. Welcome aboard. May I see your boarding pass?", "こんばんは。ご搭乗ありがとうございます。搭乗券を見せていただけますか。", "*Good* *evening*. *Here* *it* *is*.", "こんばんは。これです。"),
        ("Thank you. Your seat is on the left, by the window.", "ありがとうございます。お席は左の窓側です。", "*Thank* *you*. *Where* *can* *I* *put* *my* *bag*?", "ありがとう。かばんはどこに置けますか。"),
        OT("In the overhead bin. Let me help you.", "頭上の荷物入れに。お手伝いします。", [
            O('blanket', "That is very kind. May I have a blanket?", "ご親切にどうも。毛布をいただけますか。", card='毛布', ico='🛏️',
              rep=("Absolutely. A soft blanket.", "もちろん。やわらかい毛布ですよ。")),
            O('water', "That is very kind. May I have some water?", "ご親切にどうも。お水をいただけますか。", card='お水', ico='💧',
              rep=("Sure. Some water.", "もちろん。お水ですね。"))],
           cards=1, fork={'tw': ['overhead bin']}),
        ("It is a night flight, so we will turn the lights down.", "夜の便ですので、ライトを少し暗くしますね。", "*That* *sounds* *nice*. *Good* *night*.", "いいですね。おやすみなさい。"),
        ("Good night. Sleep well. We will land in Doha in the morning.", "おやすみなさい。ぐっすりどうぞ。ドーハには朝に着きます。", "*Thank* *you*. *See* *you* *in* *Doha*!", "ありがとう。ドーハで会いましょう！")],
        [("aboard", "搭乗して"), ("overhead bin", "頭上の荷物入れ"), ("blanket", "毛布"), ("night flight", "夜の便"), ("land", "着陸する")], conv=1, flow2=1)
    d('hnd_plane_star', 'Turkish Airlinesの客室乗務員', 'cabinT', 'tk_crew', '機内。ライトがうすくなって、客室乗務員が小さな声で声をかけてくれた。', [
        ("Good evening. Welcome aboard. May I see your boarding pass?", "こんばんは。ご搭乗ありがとうございます。搭乗券を見せていただけますか。", "*Good* *evening*. *Here* *it* *is*.", "こんばんは。これです。"),
        ("Thank you. Your seat is on the left, by the window.", "ありがとうございます。お席は左の窓側です。", "*Thank* *you*. *Where* *can* *I* *put* *my* *bag*?", "ありがとう。かばんはどこに置けますか。"),
        OT("In the overhead bin. Let me help you.", "頭上の荷物入れに。お手伝いします。", [
            O('blanket', "That is very kind. May I have a blanket?", "ご親切にどうも。毛布をいただけますか。", card='毛布', ico='🛏️',
              rep=("Absolutely. A soft blanket.", "もちろん。やわらかい毛布ですよ。")),
            O('water', "That is very kind. May I have some water?", "ご親切にどうも。お水をいただけますか。", card='お水', ico='💧',
              rep=("Sure. Some water.", "もちろん。お水ですね。"))],
           cards=1, fork={'tw': ['overhead bin']}),
        ("It is a night flight, so we will turn the lights down.", "夜の便ですので、ライトを少し暗くしますね。", "*That* *sounds* *nice*. *Good* *night*.", "いいですね。おやすみなさい。"),
        ("Good night. Sleep well. We will land in Istanbul in the morning.", "おやすみなさい。ぐっすりどうぞ。イスタンブールには朝に着きます。", "*Thank* *you*. *See* *you* *in* *Istanbul*!", "ありがとう。イスタンブールで会いましょう！")],
        [("aboard", "搭乗して"), ("overhead bin", "頭上の荷物入れ"), ("blanket", "毛布"), ("night flight", "夜の便"), ("land", "着陸する")], conv=1, flow2=1)

    # ---- 28日目 羽田に戻った場面: 初日に拾った落とし物(木のおもちゃの飛行機)を持ち主に返す(タスク059・oneworld の28日目だけ) ----
    # 出る条件: 保存の keep.hnd1(1日目の出発ゲートで拾った)があるセーブだけ。ない人には、この場面もタブも出ない。
    # 新しい保存キーは作らない。場面を遊ぶと save.seen['hnd_return'] が立つだけ(既存の記録)。keep.hnd1 はそのまま残し、カバンの記録帳の1行がここで「かえした」に変わる。
    # 背景は既存の出発ゲート(hgateOW)。人の絵は出さない(声だけ。出発ゲートの場面と同じ)。会話の型は 053 の「分かれ目」(conv=1): 画面は英語だけ・日本語訳は出さない。
    # ok なしの返事 = 聞き違えた人の返事(相手が言い直してくれる。物語は止まらない)。個人名なし・実在の店名なし。
    d('hnd_return', '落とし物の持ち主', 'hgateOW', 'gate_agent2', 'ひさしぶりの羽田。出発ゲートの前で、ひとりの男の人が、足もとを見ながらゆっくり歩いている。', [
        ("Excuse me, I am sorry to bother you. A month ago, I lost a small toy at this gate.",
         "すみません、お邪魔してごめんなさい。1か月前、このゲートで小さなおもちゃをなくしたんです。",
         star("A toy? What kind of toy is it?"), "おもちゃ？どんなおもちゃですか。"),
        T("It is a wooden airplane with a blue tail. My son loves it. He asks about it every day.",
          "青い尾翼の、木の飛行機です。息子が大好きで、毎日それのことを聞くんです。",
          "A wooden airplane? I think we found it!", "木の飛行機？それ、見つけたと思います！",
          rep=("You found it? Oh, that is wonderful news!", "見つけた？ああ、すばらしい知らせです！")),
        ("Please, may I see it? I only want to know if it is the same one.",
         "見せてもらえませんか。同じものか、確かめたいだけなんです。",
         star("Yes. Lulu found it at this gate. She kept it safe in her bag."), "はい。ルルがこのゲートで拾いました。ずっとカバンの中で大切に持っていました。"),
        OT("It is the same one! It traveled around the world with you. How can I thank you?",
           "同じものです！あなたたちと世界をひとまわりしたんですね。どうお礼をしたらいいでしょう。", [
            O('home', "No need to thank us. I am just happy it is home.", "お礼はいりません。帰ってこられて、うれしいだけです。", card='お礼はいらない', ico='🏠',
              rep=("You are very kind. My son will be so happy.", "とても親切な方ですね。息子がどんなに喜ぶでしょう。")),
            O('son', "Please give it to your son. Thank you for waiting.", "息子さんにわたしてあげてください。待っていてくれて、ありがとう。", card='息子さんへ', ico='🧒',
              rep=("I will. He will take it to bed tonight, I am sure.", "そうします。今夜はきっと、ベッドに持っていきますよ。"))],
           cards=1, fork={'tw': ['thank']}),
        ("Welcome home, travelers. Please take care on your way. I hope you had a wonderful trip.",
         "おかえりなさい、旅人さん。気をつけて帰ってくださいね。すばらしい旅だったのならいいのですが。",
         star("Thank you. It was the best trip. Goodbye!"), "ありがとう。最高の旅でした。さようなら！"),
    ],
        [("airplane", "飛行機"), ("wooden", "木の"), ("toy", "おもちゃ"), ("lost", "なくした"), ("thank", "感謝する")], conv=1, flow2=1)
