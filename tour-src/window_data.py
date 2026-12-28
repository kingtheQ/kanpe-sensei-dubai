# -*- coding: utf-8 -*-
# 世界一周編 窓口の台本（タスク012）。設計の正本: docs/pm/deliverables/003（会話）・004（診断）・011（宣言文）。
# 会話1・2・5・7・8 は 003 のとおり。強調の＊印は star() が自動で付ける（冠詞・前置詞などは付けない）。
# 値段は素材集の数字（確認レベルB・公式未確認）。個人名なし。
import re
import ja223   # タスク223: 円の読み方(95万8,900)

STOP = set('a an the to of in on at and or for with from as is am are be it that this my your our so'.split())

def star(s):
    out = []
    for tok in s.split(' '):
        m = re.match(r"^([^A-Za-z0-9]*)(.*?[A-Za-z0-9])([^A-Za-z0-9]*)$", tok)
        if not m or m.group(2).lower() in STOP:
            out.append(tok)
        else:
            out.append(m.group(1) + '*' + m.group(2) + '*' + m.group(3))
    return ' '.join(out)

WHO = '世界一周の窓口係'

def scene(D, id, turns, intro='The Round the World desk.', auto=1, bg='tdesk'):
    D.append(dict(id=id, who=WHO, bg=bg, sp='desk_rtw', intro=intro, pairs=turns, words=[], win=1, auto=auto))

def T(n, njp, y, yjp, **kw):
    t = dict(n=n, njp=njp, y=star(y) if not kw.get('diag') else y, yjp=yjp)
    t.update(kw)
    return t

def O(k, y, jp, **kw):
    o = dict(k=k, y=star(y), jp=jp)
    o.update(kw)
    return o

def OT(n, njp, opts, **kw):
    t = dict(n=n, njp=njp, y='', yjp='', opts=opts)
    t.update(kw)
    return t


# ---- スターの決まり(公式・確認日2026-11-25。タスク088) と 1周目のルート ----
# 窓口で係員が一緒に数える。数字は下のルートから計算し、決まりを超えるルートならビルドを止める。
RULE = dict(stops=15, moves=16, same_country=3, days_min=10, days_max=365, trip_days=30)
NUMW = {3: 'three', 5: 'five', 10: 'ten', 13: 'thirteen', 15: 'fifteen', 16: 'sixteen', 30: 'thirty'}
# 寄港(24時間以上の滞在)。出発地(羽田)は数えない。[(都市, 国)]
ROUTE_STOPS = [('Nairobi', 'Kenya'), ('Doha', 'Qatar'), ('Rovaniemi', 'Finland'), ('Athens', 'Greece'), ('Rome', 'Italy'),
               ('Zurich', 'Switzerland'), ('Frankfurt', 'Germany'), ('London', 'United Kingdom'), ('Lisbon', 'Portugal'),
               ('New York', 'United States'), ('Honolulu', 'United States'), ('Sydney', 'Australia'),
               ('Singapore', 'Singapore'), ('Bangkok', 'Thailand'), ('Guam', 'United States')]
JPN = {'Nairobi': 'ナイロビ', 'Doha': 'ドーハ', 'Rovaniemi': 'ロヴァニエミ', 'Athens': 'アテネ', 'Rome': 'ローマ', 'Zurich': 'チューリッヒ',
       'Frankfurt': 'フランクフルト', 'London': 'ロンドン', 'Lisbon': 'リスボン', 'New York': 'ニューヨーク', 'Honolulu': 'ホノルル',
       'Sydney': 'シドニー', 'Singapore': 'シンガポール', 'Bangkok': 'バンコク', 'Guam': 'グアム'}
ROUTE_RAIL = [('Rome', 'Zurich'), ('Zurich', 'Frankfurt'), ('Frankfurt', 'London')]   # 陸路(鉄道)の区間
def route_facts():
    from collections import Counter
    city = ['Haneda'] + [c for c, _ in ROUTE_STOPS] + ['Haneda']
    moves = len(city) - 1
    rail = len(ROUTE_RAIL)
    for a, b in ROUTE_RAIL:
        assert city.index(a) + 1 == city.index(b), 'rail leg not on route: %s-%s' % (a, b)
    cc = Counter(k for _, k in ROUTE_STOPS)
    f = dict(stops=len(ROUTE_STOPS), moves=moves, rail=rail, flights=moves - rail, max_same=max(cc.values()),
             us=[c for c, k in ROUTE_STOPS if k == 'United States'])
    assert 2 <= f['stops'] <= RULE['stops'] and f['moves'] <= RULE['moves'] and f['max_same'] <= RULE['same_country'], f
    assert RULE['days_min'] <= RULE['trip_days'] <= RULE['days_max']
    return f

# ---- 世界一周デスク(タスク130)の決まりカード ----
# 数字はタスク088で確定したものだけ(RULE と、win_rules の台詞にある「24時間」)。新しい数字は作らない。
# 台詞(win_rules)と同じ5つの決まりを、短い英文で並べる。画面は英語だけ(日本語は足さない)。
STOP_HOURS = 24   # 088 win_rules の台詞「A stop is a stay of twenty-four hours or more.」
def desk_rows():
    R = RULE
    assert R['days_max'] == 365   # 「one year」= 365日(088の5つ目の決まり)
    return [
        'Go one way. Come home to the country where you started.',
        'Stop in %d places at most. A stop is a stay of %d hours or more.' % (R['stops'], STOP_HOURS),
        'Make %d moves at most. A flight is one move. A train ride is one move too.' % R['moves'],
        'Visit the same country %d times at most.' % R['same_country'],
        'The trip is %d days at least, and one year at most.' % R['days_min'],
    ]
DESK_ETICKET = 'Your ticket is an e-ticket. There is no paper ticket to pick up.'   # 実態(指示書130): 世界一周航空券は eチケット

# ---- 宣言文（011 の本文。70語・9文。まとまった1つの文として言う） ----
DECL = ("This is my promise, Lulu. We will travel around the world together, and have fun every day. "
        "My body is healthy, my mind is calm. I eat good food, sleep well, and never push too hard. "
        "When I feel afraid, I breathe and think of you. We both help each other. "
        "Let's see every village, hear every voice, and share every little treasure. "
        "Thank you for being here. Let's go!")
DECL_JP = ("ルル、これがわたしの約束だよ。ふたりで世界じゅうを旅して、毎日を楽しもう。からだは元気。心は穏やか。"
           "おいしいものを食べて、ぐっすり眠って、がんばりすぎない。こわくなったら、深呼吸して、あなたのことを思う。"
           "おたがいに、助け合おう。どの村も見よう。どんな声も聞こう。小さな宝ものも、ぜんぶ分けあおう。"
           "そばにいてくれて、ありがとう。さあ、行こう！")

# 宣言を文ごとに区切る(タスク089)。ルルがお手本→プレイヤーが言う、を1文ずつ。DECL 全体(終わりの宣言・比較の記録)は上の1本のまま。
DECL_SENT = [s.strip() for s in re.split(r'(?<=[.!?]) ', DECL)]
# 2026-12-21夜: 水晶の日本語の録音の文の差しかえ口。
# 2026-12-23 キング「おすすめどおりで進める」: 直しパック報告(docs/pm/deliverables/fix1221-pack-report-v1.md)の推し案で確定。
#   画面に1行ずつ並ぶ。変えたくなったら、この2つを書きかえて build.py をやり直すだけ(None に戻すと宣言Aの日本語5文に戻る)。
#   英語の「記録」の読み分け(名詞 RE-cord・動詞 re-CORD)は Merriam-Webster の record の項で確かめた。恒常テスト tour-src/tests/test_decide1223.py
CRYS_JP_TEXT = ["知ってますか。", "英語では、同じ言葉でも、強く読む場所で意味が変わります。",
                "前に力を入れると『記録』、後ろに力を入れると『記録する』。", "強さの場所を聞くと、意味が見えてきますね。"]
CRYS_LU = "誰かに教えてあげるみたいに、ゆっくり読んでね。（声はこのスマホの中だけに記録されます）"
DECL_SENT_JP = ["ルル、これがわたしの約束だよ。", "ふたりで世界じゅうを旅して、毎日を楽しもう。", "からだは元気。心は穏やか。",
                "おいしいものを食べて、ぐっすり眠って、がんばりすぎない。", "こわくなったら、深呼吸して、あなたのことを思う。", "おたがいに、助け合おう。",
                "どの村も見よう。どんな声も聞こう。小さな宝ものも、ぜんぶ分けあおう。", "そばにいてくれて、ありがとう。", "さあ、行こう！"]
assert ' '.join(DECL_SENT) == DECL and ''.join(DECL_SENT_JP) == DECL_JP and len(DECL_SENT) == len(DECL_SENT_JP) == 9, DECL_SENT

# ---- 読み上げ確認（004 の S3。券で値段・大陸の数だけ変わる） ----
def readback_full(price, cont):   # 旧い読み上げ(58語・9文)。タスク180 で流れから外した。消さずに残す
    return ("Let me read it back. Round the world, business class. %s continents in thirty days. "
            "We leave from Haneda on the fifth, and my first destination is Nairobi. "
            "I have one large bag and a small one. The price is %s yen. "
            "Everything is right. I will take it. Please issue the ticket." % (cont, price))
def readback_jp_full(price_jp, cont_jp):
    return ("読み上げます。世界一周、ビジネスクラス。30日で%s大陸。5日に羽田を出て、最初の目的地はナイロビ。"
            "大きいカバンが1つと小さいのが1つ。値段は%s円。すべて合っています。これにします。発券してください。" % (cont_jp, price_jp))
# タスク180: 読み上げは3文(約34語)。券の中身(世界一周・クラス・大陸数と日数・出発日と行き先・値段)は残し、「読みます」「荷物」「合っています」は外す
def readback(price, cont):
    return ("Round the world, business class, %s continents in thirty days. "
            "We leave Haneda on the fifth for Nairobi. "
            "The price is %s yen, so please issue the ticket." % (cont.lower(), price))
def readback_jp(price_jp, cont_jp):
    return ("世界一周、ビジネスクラス、30日で%s大陸。5日に羽田を出て、ナイロビへ。"
            "値段は%s円なので、発券してください。" % (cont_jp, price_jp))

# 値段（素材集の数字。確認レベルB・確認日2026-11-12・公式未確認）
PRICE = {
    'star': ('nine hundred fifty-eight thousand, nine hundred', '958,900', 'Five'),
    'ow5':  ('one million, seventy-four thousand, three hundred', '1,074,300', 'Five'),
    'ow4':  ('nine hundred thirty-six thousand, five hundred', '936,500', 'Four'),
}
TICKET_NAME = {'star': 'Star Alliance', 'ow5': 'oneworld Explorer', 'ow4': 'oneworld Explorer'}

# ---- タスク188: 最初の賢者の4行(キング確定 2026-12-12)。タスク211で逆再生をやめ、英文(en)を声で読み、日本語(jp)を字幕に出す ----
SAGE_REV = [
    dict(en="If they do not understand, that is where talking begins.", jp="伝わらないところから、会話は始まる。"),
    dict(en="Enjoy every conversation.", jp="コミュニケーションを、楽しみなさい。"),
    dict(en="What matters is the heart that tries to reach them.", jp="大切なのは、大きな声で伝えようとする、その気持ちだ。"),
    dict(en="Words are for reaching people.", jp="言葉は、伝えるためにある。"),
    # タスク208: 先生さがしの目的の一言。タスク211(キング決定 2026-12-13)で、ほかの4行と同じく英語で読む
    dict(en="On your journey, find the teacher of your own voice.", jp="旅の中で、自分の声の先生を見つけなさい。"),
]
# タスク211(キング決定 2026-12-13): 逆再生の声は怖く感じるので廃止。賢者はふつうの英語(ゆっくり)で en を読み、jp を字幕に出す。
#   1行ごとの Next はやめ、読み終わったら自動で次の行へ(タップでも次へ)。逆再生の音声ファイルはキングの判断で削除した(2026-12-13)
def rev_js():   # ページへは英文(声で読む)と字幕だけを渡す
    return [dict(jp=x['jp'], en=x['en']) for x in SAGE_REV]

# ---- 2026-12-21(キング決定): 冒頭の流れ。賢者は王様の位置。賢者の広間で「旅立ちの誓い」→チケットセンターで説明・最後に券を選ぶ→世界マップを渡す→飛行機→DAY 1→羽田 ----
#   賢者の言葉・ルルの言葉はキング案のまま(日本語)。賢者は英語の声で読み、日本語を字幕に出す(ほかの5行と同じ)。英文はクロードの訳。
#   旧案「Say it out loud, and this hall will remember your voice...」・旧ルル「旅立ちの誓いだよ。読んだ声は水晶に残るよ...」は使わない
SAGE1221 = dict(en="Now, speak English here in this hall. I will cast a spell on the voice you are about to speak.",
                jp="今からこの広間で英語を話してみてくれ。これからあなたが発音する声に魔法をかけよう。")
# ルルの日本語は羽田より前の案内だけ(Aoi の声・速さ1.15・ピッチ+5%・字幕も出す)。ルルが日本語で話してよい文は、この表(LULU_JA)の文だけ
LULU1221 = "キング、私のあとに続いて、発音してみて。あとで魔法にかかったキングの声がプレゼントされるよ。"
LULU_JA = [LULU1221]
# 気持ちの選択肢(断る選択肢はない。どれを選んでも同じ発音の場面へ。文字だけ・読み上げない)
FEEL1221 = ['素直に発音する', '緊張するけど、発音する', 'がんばって、発音する']
OATH_TITLE = '旅立ちの誓い'
# チケットセンターの人が世界マップを渡す言葉(キング案のまま)
MAP1221 = 'これがあなたのこれからの旅の世界一周マップだよ'

def oath_js():
    return dict(sage=SAGE1221, lulu=LULU1221, feel=FEEL1221, title=OATH_TITLE, lead=OATH_LEAD, map=MAP1221)

# ---- タスク188: ルールはジャストインタイム。賢者・窓口・デスクのカードから外した決まりを、旅の途中で「初めて効く場面」でスタッフが1行で言う。
#      (決まり, 場面ID, 何番目の相手の台詞か(0から), 台詞に必ず入る語(テストで確かめる), 理由)。どれもスター券の旅の場面(ow の旅には無い場面)。 ----
RULE_JIT = [
    ('days', 'hnd_checkin_star', 3, 'ten days to one year',
     '券を初めて使う(1区間目に乗る)夜。有効期間はこの便から数える'),
    ('same_country', 'nyc_dep_ticket1', 1, 'three at most',
     'ニューヨーク→ホノルル。アメリカに2回目に寄る便のチェックインで、同じ国の回数が初めて問題になる'),
    ('stop24', 'hnl_dep_ticket1', 2, 'twenty-four hours',
     'ホノルル→オークランド→シドニー。旅の表で唯一の乗り継ぎ(オークランドは寄港に数えない)'),
]

# 2026-12-21(羽田の短縮 候補3・キング決定): オープニングの語りから移した2行(キングの下書き074の文のまま)。誓いの前に、文字だけ(声なし)で出す
OATH_LEAD = 'キングの使命は、聞こえた英語をひたすら声に出すこと。意味がわからなくても大丈夫。耳と口が、自然に覚えていきます。'

def add(D):
    # ---------- 宣言(089) ----------
    # 係員の短い一言 → ルルがお手本(1文) → プレイヤーが言う(マイクの大きい絵)、を9文ぶん。前の旅のメモは win_memo(window.js が組む)に分けた。
    LULU = {'who': 'Lulu', 'sp': 'lulu'}
    decl = [T("This is a promise for your trip.", "これは、あなたの旅の約束です。",
              "Okay. I'm ready.", "はい。いいですよ。", lu=OATH_LEAD)]
    for i, (en, jp) in enumerate(zip(DECL_SENT, DECL_SENT_JP)):
        kw = dict(diag='decl', dp=1, di=i, cx=LULU)   # di=何文目か(タスク116: 声を文ごとに端末だけへ残す)
        if i == 0: kw['df'] = 1
        if i == len(DECL_SENT) - 1:
            kw['dl'] = 1
            kw['rep'] = ("That was beautiful, King.", "", "Lulu")   # 2026-12-16(KING 実機): ルルは日本語を話さない。英語の文字＋ルルの英語の声だけ(日本語の訳は付けない)
        decl.append(T(en, jp, en, jp, **kw))
    scene(D, 'win_decl', decl, intro='The Round the World desk. Lulu is beside you.', auto=0)
    # 2026-12-21(キング決定): 旅立ちの誓いは賢者の広間で読む(sage_decl)。係員の導入の1往復はなく、ルルのお手本→キングが文ごとに言う、の9文。
    #   win_decl は古いセーブ(窓口の途中)とチェックモードのために残す。誓いを終えた印は同じ save.win.dd(二重に読まない)
    D.append(dict(id='sage_decl', who='Lulu', bg='sage', sp='lulu', intro='The Sage Hall. Lulu is beside you.', pairs=decl[1:], words=[], win=1, auto=0, sage1221=1, oath=1))

    # ---------- 2026-12-21(キング決定): チケットセンターで世界一周航空券の説明 → 最後に「どっちにしますか？」で券を選ぶ(window.js の pickRun) ----------
    #   数字は公式で確認済みのものだけ(pick221_data.py: スター=寄れる町2〜15・ワンワールド=値段は大陸の数・どちらも16便まで・東か西へ一方向)。必須の進行を延ばしすぎないよう3往復
    scene(D, 'win_explain', [
        T("A round the world ticket goes one way, east or west, and brings you back to Japan.",
          "世界一周航空券は、東か西へ一方向に進んで、最後は日本に帰ってくる券です。",
          "I see.", "なるほど。", lu='ぐるっと回って、日本に帰ってくるんだね'),
        T("Both tickets allow up to sixteen flights.", "飛行機は、どちらの券も16便までです。",
          "Okay.", "はい。"),
        T("Star Alliance lets you stop in two to fifteen cities, and oneworld prices depend on how many continents you visit.",
          "スターアライアンスは、寄れる町が2から15か所。ワンワールドは、行く大陸の数で値段が決まります。",
          "Got it.", "わかりました。", lu='どっちの券にするか、選ぶんだね'),
    ], intro='The Round the World desk.')

    # ---------- 会話1：はじめての人(089: 1つの吹き出しは1文まで) ----------
    scene(D, 'win_c1', [
        T("Is this your first time?", "はじめてですか。",
          "Yes. I'm excited, but a little nervous.", "はい。わくわくしますが、少し緊張しています。"),
        OT("Do you already know where you want to go?",
           "行きたい場所はもう決まっていますか。", [
            O('A', "Not really. I just want to see famous cities.", "あまり。有名な街を見たいだけです。",
              mt='star', why="You want to see famous cities."),
            O('B', "Yes. I have a few places on my map.", "はい。地図にいくつか置いてあります。")]),
        T("Many people start that way.", "そう始める人は多いです。",
          "I see. Thank you.", "なるほど。ありがとう。",
          by={'A': ("Many people start that way.", "そう始める人は多いです。"),
              'B': ("All right. Your places will help us choose the ticket.", "よかった。その場所が、券選びの助けになります。")}),
        T("Star Alliance has simple rules.", "スターアライアンスは、決まりが簡単です。",
          "Simple rules. That sounds good.", "簡単な決まり。いいですね。"),
        T("Let me show you the rules on the map.", "地図で、決まりをお見せします。",
          "Yes, please show me.", "はい、お願いします。"),
    ])

    # ---------- 会話2：大陸を数える ----------
    scene(D, 'win_c2', [
        T("Let me look at your map. Kenya, Finland, Peru, and Hawaii.", "地図を見せてください。ケニア、フィンランド、ペルー、ハワイ。",
          "Yes. Those are my four dreams.", "はい。それがわたしの4つの夢です。"),
        T("Let's count the continents together. Asia is one, because you start in Japan.",
          "大陸をいっしょに数えましょう。アジアで1つ。日本から出発するからです。",
          "Oh, Japan counts too?", "えっ、日本も数えるのですか。"),
        T("Yes. Then Africa, Europe, South America, and North America. Hawaii is part of North America.",
          "はい。それからアフリカ、欧州、南米、北米。ハワイは北米に入ります。",
          "One, two, three, four, five. Five continents!", "1、2、3、4、5。5大陸！"),
        OT("Five is a lot. Do you want to keep all five?", "5つは多いですよ。5つとも残しますか。", [
            O('A', "Yes. I want all five.", "はい。5つとも行きたいです。", mt='ow', why="You said five continents.", cont=5),
            O('B', "Maybe I can cut one.", "1つ減らせるかもしれません。", cont=4)]),
        T("Then oneworld Explorer is strong.", "それなら oneworld Explorer が強いです。",
          "Far places cost the same. I like that.", "遠い場所でも同じ値段。いいですね。",
          by={'A': ("Then oneworld Explorer is strong. Distance does not matter, so far places cost the same.",
                    "それなら oneworld Explorer が強いです。距離は関係ないので、遠い場所でも値段は同じです。"),
              'B': ("Then the price goes down one step. We can check both ways.", "それなら値段が1段下がります。両方で見てみましょう。")},
          cueBy={'B': (star("Okay. Let's check both ways."), "はい。両方で見てみましょう。")}),
    ])

    # ---------- 会話5：南米 ----------
    scene(D, 'win_c5', [
        T("Now, South America. You chose Cusco and Machu Picchu.", "次は南米です。クスコとマチュピチュを選びましたね。",
          "Yes. I have wanted to go there for a long time.", "はい。ずっと前から行きたかった場所です。"),
        OT("A lovely dream. Is South America the star of your trip?", "すてきな夢ですね。南米は、この旅の主役ですか。", [
            O('A', "Yes. It is the main part.", "はい。いちばんの目的です。", mt='star', why="You said South America is the star of your trip."),
            O('B', "It is one of my four dreams.", "4つの夢のうちの1つです。")]),
        T("Then please listen carefully. oneworld has no home airline in South America.",
          "それなら、よく聞いてください。oneworld には、南米を拠点にする航空会社がありません。",
          "No home airline? Can I still go?", "拠点の航空会社がない？それでも行けますか。"),
        T("Yes. You can fly to Lima. But from Lima to Cusco, you buy another ticket.",
          "はい。リマまでは飛べます。でも、リマからクスコへは、別の切符を買います。",
          "Another ticket. So I pay more.", "別の切符。つまり、もっと払うのですね。"),
        T("With Star Alliance, Avianca can take you to Cusco. And one more thing: Machu Picchu needs a reservation.",
          "スターアライアンスなら、アビアンカ航空でクスコまで行けます。それからもう1つ。マチュピチュは予約が要ります。",
          "I'll book it early. I don't want to miss it.", "早めに予約します。見のがしたくないので。"),
    ])

    # ---------- 会話7：南の島とカナダ（Global Explorer は名前だけ） ----------
    scene(D, 'win_c7', [
        T("Do you like islands? Tahiti, for example.", "島は好きですか。たとえばタヒチ。",
          "I love the sea. Hawaii is on my map.", "海は大好きです。ハワイは地図にあります。"),
        T("Hawaii is easy. But Tahiti is different.", "ハワイは簡単です。でもタヒチは別です。",
          "Different? How?", "別？どうちがうのですか。"),
        T("Some flights use a partner's plane. oneworld Explorer cannot use those.",
          "仲間の会社の飛行機で飛ぶ便があります。oneworld Explorer では、それは使えません。",
          "So the same flight name, but a different plane?", "便の名前は同じでも、飛行機がちがうのですね。"),
        T("Exactly. For those islands, there is a third ticket: Global Explorer. It also works well in Canada.",
          "そのとおりです。そういう島のために、3つ目の券があります。Global Explorer です。カナダでも使いやすい券です。",
          "A third ticket! I didn't know that.", "3つ目の券！知りませんでした。"),
        OT("Do you want the far islands or Canada on this trip?", "この旅に、遠い島やカナダを入れたいですか。", [
            O('A', "No. Hawaii is enough for me.", "いいえ。ハワイで十分です。",
              rep=("Excellent. Hawaii is easy.", "よかった。ハワイは簡単です。")),
            O('B', "Yes. I want to go to Tahiti.", "はい。タヒチに行きたいです。", mt='star', why="You want to see Tahiti.", memo='Tahiti',
              rep=("Tahiti. I'll write it down for your next trip.", "タヒチ。次の旅のためにメモしておきます。")),
            O('C', "Yes. I want to travel across Canada.", "はい。カナダを横断したいです。", mt='star', why="You want to travel across Canada.", memo='Canada',
              rep=("Canada. I'll write it down for your next trip.", "カナダ。次の旅のためにメモしておきます。"))]),
    ])

    # ---------- 会話8：旅の長さ ----------
    scene(D, 'win_c8', [
        T("How long is your trip?", "旅はどのくらいの長さですか。",
          "About one month. Thirty days.", "約1か月。30日です。"),
        T("A month is good. With a very short trip, you are tired all the way.",
          "1か月はいいですね。とても短い旅だと、最後までずっと疲れたままです。",
          "I want to enjoy every city. So, one month.", "どの街も楽しみたいのです。だから1か月。"),
        T("Some people go around the world in five days.", "5日で世界を一周する人もいます。",
          "Five days? Is that possible?", "5日？そんなことができるのですか。"),
        T("With oneworld, yes. With Star Alliance business class, you need ten days or more.",
          "oneworld ならできます。スターアライアンスのビジネスクラスは、10日以上が必要です。",
          "Ten days or more. That's an important rule.", "10日以上。大事な決まりですね。"),
        OT("Is there any chance your trip gets shorter than ten days?", "旅が10日より短くなることは、ありそうですか。", [
            O('A', "No. I have one full month.", "いいえ。まる1か月あります。"),
            O('B', "Maybe. My work is busy.", "あるかもしれません。仕事が忙しいので。", mt='ow', why="You said your trip may be short.")]),
    ])

    # ---------- 地図とルール(089: win_route にルール説明を合体)。route=何本目の区間まで引くか(1〜16)、stp=寄港を何か所まで数えたか ----------
    # 区間: 1羽田→ナイロビ 2→ドーハ 3→ロヴァニエミ 4→アテネ 5→ローマ 6→チューリッヒ(鉄道) 7→フランクフルト(鉄道) 8→ロンドン(鉄道) 9→リスボン 10→ニューヨーク 11→ホノルル 12→シドニー 13→シンガポール 14→バンコク 15→グアム 16→羽田
    F = route_facts(); N = NUMW
    assert F['moves'] == 16 and F['rail'] == 3 and F['flights'] == 13 and F['stops'] == 15 and len(ROUTE_STOPS) == 15
    assert [c for c, _ in ROUTE_STOPS][:2] == ['Nairobi', 'Doha'] and ROUTE_RAIL[0] == ('Rome', 'Zurich')
    stops = [c for c, _ in ROUTE_STOPS]
    # ---- タスク180: 冒頭を半分にする。通常の流れの win_route は5往復。旧い19往復は win_route_full に残す(消さない。流れからは行かない)。
    #      089の決まり「係員の吹き出しは1文まで」を守る(5往復とも1文)。規則4(同じ国3回)・5(10日〜1年)は、直前の世界一周デスクのカード(desk_rows)に全文が出ているので、ここでは言わない。
    #      MOVES/STOPS の進行表示は残す: 航路は route=16 の1回で 1/16→16/16 と順に引く(1区間0.8秒)。寄港は stp=15。 ----
    scene(D, 'win_route_v180', [
        T("Rule one: you go the same way, and you come home to Japan.", "ルール1：同じ向きに進んで、日本に帰ってきます。",
          "The same way, and home to Japan.", "同じ向きに進んで、日本に帰ります。"),
        T("Rule two: a flight is one move, and a train ride is one move.", "ルール2：飛行機は1回、鉄道も1回と数えます。",
          "A flight is one move. A train is one move, too.", "飛行機で1回。鉄道も1回。"),
        T("Let's draw your trip around the world, and home to Japan.", "旅を地図に描きましょう。世界をまわって、日本へ。",
          "%s flights and %s trains. %s moves." % (N[F['flights']].capitalize(), N[F['rail']], N[F['moves']].capitalize()),
          "飛行機が%d回と鉄道が%d回。移動は%d回です。" % (F['flights'], F['rail'], F['moves']), route=16),
        T("Rule three: you can stop %s times at most." % N[RULE['stops']], "ルール3：寄港は%d回までです。" % RULE['stops'],
          "%s stops. That is the limit." % N[F['stops']].capitalize(), "寄港は%dか所。上限ぴったりです。" % F['stops'], stp=15),
        T("Your thirty-day trip fits every rule!", "あなたの旅は30日。すべてのルールに合っています！",
          "Everything fits. Thank you!", "すべて合っています。ありがとう！"),
    ], bg='rtmap', intro='Round-the-world ticket rules!')
    assert F['flights'] == 13 and F['rail'] == 3 and F['moves'] == 16 and F['stops'] == 15 and RULE['stops'] == 15 and RULE['trip_days'] == 30
    # ---- タスク188: 窓口は取引とルート数えだけ。ルールの説明(1〜5)と復唱を外し、地図に引いて数える遊びにする(4往復。係員の吹き出しは1文・089)。
    #      180の5往復は win_route_v180 に残す(消さない)。MOVES/STOPS の数え上げ表示(route=16・stp=15)は180のまま(判断待ちbは保留)。
    #      同じ国3回・10日〜1年・24時間の定義は、旅の途中の「初めて効く場面」でスタッフが1行で言う(RULE_JIT)。 ----
    # ---- タスク223(キング指摘 2026-12-14): 窓口のスタッフは日本語(文字+声。ja223.py が n を njp に置きかえる)。キングの確認は短い英語だけ。
    #      数字はルルが文字だけの合いの手(lu)で言う(声なし)。「上限」などの分かりにくいルールはここで言わず、羽田の各場面で少しずつ(ja223.LU_HND)。
    #      188 の4往復(数字の英語をキングが言う版)は win_route_v188 に残す(消さない。流れからは行かない)。MOVES/STOPS の数え上げ表示(route=16・stp=15)はそのまま ----
    scene(D, 'win_route', [
        T("Let me draw your trip on the map.", "旅のルートを、地図に描きますね。",
          "Thank you.", "ありがとう。", route=16,
          lu="飛行機%d回と鉄道%d回で、移動は%d回なんだね" % (F['flights'], F['rail'], F['moves'])),
        # 2026-12-21(羽田の短縮 候補1・キング決定): 3往復→2往復。「泊まる町を数える」と「この券で行けます」を1往復にまとめた。
        #   数え上げの表示(MOVES n/16・STOPS n/15)と、上限の数字はそのまま。3往復の版は win_route_v223 に残す(消さない・流れからは行かない)
        T("You will stay in fifteen cities, so your trip fits the ticket.", "泊まる町も数えると15か所なので、この旅は、この券で行けます。",
          "Great. Thank you!", "よかった。ありがとう！", stp=15,
          lu="泊まる町は%dか所なんだね" % F['stops']),
    ], bg='rtmap', intro='Round the World ticket. Your route.')
    scene(D, 'win_route_v223', [
        T("Let me draw your trip on the map.", "旅のルートを、地図に描きますね。",
          "Thank you.", "ありがとう。", route=16,
          lu="飛行機%d回と鉄道%d回で、移動は%d回なんだね" % (F['flights'], F['rail'], F['moves'])),
        T("Now I will count the cities where you stay.", "泊まる町も、数えますね。",
          "Okay.", "はい。", stp=15,
          lu="泊まる町は%dか所なんだね" % F['stops']),
        T("Your trip fits the ticket.", "この旅は、この券で行けます。",
          "Great. Thank you!", "よかった。ありがとう！"),
    ], bg='rtmap', intro='Round the World ticket. Your route.')
    scene(D, 'win_route_v188', [
        T("Let's draw your trip on the map.", "旅を地図に描きましょう。",
          "%s flights and %s trains. %s moves." % (N[F['flights']].capitalize(), N[F['rail']], N[F['moves']].capitalize()),
          "飛行機が%d回と鉄道が%d回。移動は%d回です。" % (F['flights'], F['rail'], F['moves']), route=16),
        T("%s moves is the limit, and you are right on it." % N[F['moves']].capitalize(), "移動は%d回まで。ちょうど上限です。" % RULE['moves'],
          "Right on the limit!", "ぴったり！"),
        T("Now let's count your stops.", "次は、寄港地を数えましょう。",
          "%s stops." % N[F['stops']].capitalize(), "寄港は%dか所。" % F['stops'], stp=15),
        T("%s stops is the limit too, so your trip fits!" % N[RULE['stops']].capitalize(), "寄港も%dか所まで。あなたの旅は、ぴったり合っています！" % RULE['stops'],
          "Everything fits. Thank you!", "すべて合っています。ありがとう！"),
    ], bg='rtmap', intro='Round the World ticket. Your route.')
    assert F['moves'] == RULE['moves'] and F['stops'] == RULE['stops']
    # ---- タスク188: oneworld Explorer を選んだ人のルート数え。数え方は2周目用の相談(win_c2)と同じ「大陸を数える」(値段が大陸の数で決まる券)。
    #      数字は旅の表(trip.js の LEGS.ow: 羽田→ナイロビ→ドーハ→ロヴァニエミ・ロンドン→ニューヨーク・ホノルル→シドニー→シンガポール・バンコク→羽田。owroute1228 で南米の代わりにオーストラリアへ行くので、大陸の数5と値段は前と同じ)と PRICE['ow5'] の Five。
    #      oneworld の公式の決まり(区間の上限など)は確認していないので言わない(報告の判断待ち)。壁の地図の航路はスターの絵しかないので、ow は航路を引かない(bg は窓口のまま) ----
    # タスク223: スタッフは日本語・キングは短い英語。大陸の数はルルの合いの手(文字だけ)。値段が大陸の数で決まるのは公式で確認済み(タスク221 pick221_data・確認日2026-12-14)。
    #      188 の4往復は win_route_ow_v188 に残す
    scene(D, 'win_route_ow', [
        T("Let's count your continents: Asia, Africa, Europe, North America with Hawaii, and Australia.",
          "大陸を数えますね。アジア、アフリカ、ヨーロッパ、ハワイのある北アメリカ、オーストラリア。",
          "Five continents.", "5大陸。",
          lu="日本のあるアジアも、1つに数えるんだね"),
        T("Five continents, so your ticket is the five-continent oneworld Explorer.", "5大陸なので、券は5大陸の oneworld Explorer です。",
          "Thank you.", "ありがとう。",
          lu="この券は、行く大陸の数で値段が決まるんだって"),
    ], intro='The Round the World desk. Your route.')
    scene(D, 'win_route_ow_v188', [
        T("Let's count your continents, and Asia is one, because you start in Japan.", "大陸を数えましょう。日本から出発するので、アジアで1つ。",
          "Asia is one.", "アジアで1つ。"),
        T("Then Africa, and Europe.", "それから、アフリカとヨーロッパ。",
          "Two, three.", "2つ、3つ。"),
        T("Then North America with Hawaii, and Australia.", "それからハワイのある北米と、オーストラリア。",
          "Four, five. Five continents!", "4つ、5つ。5大陸！"),
        T("Five continents, so your ticket is the five-continent oneworld Explorer.", "5大陸なので、券は5大陸の oneworld Explorer です。",
          "Five continents. Thank you!", "5大陸。ありがとう！"),
    ], intro='The Round the World desk. Your route.')
    assert PRICE['ow5'][2] == 'Five'
    scene(D, 'win_route_full', [
        T("Round-the-world ticket rules!", "世界一周券のルールです！",
          "Rules! I'm ready.", "ルール！ いいですよ。"),
        T("Rule one: you go the same way, and you come home to Japan.", "ルール1：同じ向きに進んで、日本に帰ってきます。",
          "The same way, and home to Japan.", "同じ向きに進んで、日本に帰ります。"),
        T("Rule two: a flight is one move, and a train ride is one move.", "ルール2：飛行機は1回、鉄道も1回と数えます。",
          "A flight is one move. A train is one move, too.", "飛行機で1回。鉄道も1回。"),
        # 134: 声に出すのは5回(Move one / two / three / eight / sixteen)。途中の移動(4〜7・9〜15)はルルが地図に航路を自動で描く(描く音とアニメつき・台詞は最小限)。MOVES のカウンターは全数(16)のまま、route=到達本数で正しく進む
        T("Let's draw your trip: west from Japan to Kenya.", "旅を地図に描きましょう。日本から西へ、ケニアへ。",
          "Move one.", "1回目。", route=1),
        T("Then Qatar.", "次はカタール。",
          "Move two.", "2回目。", route=2),
        T("Then Finland.", "次はフィンランド。",
          "Move three.", "3回目。", route=3),
        T("Lulu draws the rest of the map.", "続きはルルが地図に描きます。",
          "Move eight.", "8回目。", route=8),
        T("And on, around the world, and home to Japan!", "そのまま世界をまわって、日本へ！",
          "Move sixteen.", "16回目。", route=16),
        T("That is %s flights and %s train rides: %s moves." % (N[F['flights']], N[F['rail']], N[F['moves']]), "飛行機が%d回、鉄道が%d回。移動は%d回です。" % (F['flights'], F['rail'], F['moves']),
          "%s moves. That is the limit." % N[F['moves']].capitalize(), "移動は%d回。上限ぴったりです。" % F['moves']),
        T("Rule three: you can stop %s times at most." % N[RULE['stops']], "ルール3：寄港は%d回までです。" % RULE['stops'],
          "%s stops at most." % N[RULE['stops']].capitalize(), "寄港は%d回まで。" % RULE['stops']),
        T("A stop is a stay of twenty-four hours or more.", "寄港とは、24時間以上の滞在のことです。",
          "One day or more.", "1日以上ですね。"),
        T("Let's count your stops: %s." % ', '.join(stops[0:5]), "寄港を数えましょう。" + '、'.join(JPN[c] for c in stops[0:5]) + "。",
          "Five stops.", "5か所。", stp=5),
        T("%s." % ', '.join(stops[5:10]), '、'.join(JPN[c] for c in stops[5:10]) + "。",
          "Ten stops.", "10か所。", stp=10),
        T("%s." % ', '.join(stops[10:15]), '、'.join(JPN[c] for c in stops[10:15]) + "。",
          "%s stops!" % N[F['stops']].capitalize(), "%dか所！" % F['stops'], stp=15),
        T("%s stops is the limit, too." % N[F['stops']].capitalize(), "%d回。これも上限です。" % F['stops'],
          "Right on the limit!", "ぴったり！"),
        T("Rule four: you can visit the same country %s times at most." % N[RULE['same_country']],
          "ルール4：同じ国には%d回まで寄れます。" % RULE['same_country'],
          "%s times at most." % N[RULE['same_country']].capitalize(), "%d回まで。" % RULE['same_country']),
        T("You visit America %s times: %s, %s, and %s." % (N[F['max_same']], F['us'][0], F['us'][1], F['us'][2]),
          "アメリカには%d回。%s、%s、%s。" % (F['max_same'], JPN[F['us'][0]], JPN[F['us'][1]], JPN[F['us'][2]]),
          "%s times. That is the limit." % N[F['max_same']].capitalize(), "%d回。上限ぴったりです。" % F['max_same']),
        T("Rule five: the trip is ten days at least, and one year at most.", "ルール5：旅は10日以上、1年までです。",
          "Ten days to one year.", "10日から1年まで。"),
        T("Your thirty-day trip fits every rule!", "あなたの旅は30日。すべてルールに合っています！",
          "Everything fits. Thank you!", "すべて合っています。ありがとう！"),
    ], bg='rtmap', intro='Round-the-world ticket rules!')

    # ---------- 再訪の挨拶(089): 2回目に窓口へ来たとき。宣言・ルール・地図の説明は飛ばして、値段へ ----------
    scene(D, 'win_back', [
        T("Welcome back!", "おかえりなさい！", "Hello again.", "また来ました。"),
        T("Shall we finish your ticket?", "券の手続きを進めましょうか。", "Yes, please.", "はい、お願いします。"),
    ], intro='The Round the World desk.')

    # ---------- スターの決まり(088)。券のおすすめのあと・値段の前 ----------
    F = route_facts(); N = NUMW
    scene(D, 'win_rules', [
        T("Star Alliance has five simple rules. Rule one: you go the same way, and you come home to the country where you started.",
          "スターアライアンスの決まりは5つ。1つ目：同じ向きに進んで、出発した国に帰ってきます。",
          "The same way, and home to Japan.", "同じ向きに進んで、日本に帰ります。"),
        T("Rule two: you can stop in %s places at most. A stop is a stay of twenty-four hours or more." % N[RULE['stops']],
          "2つ目：寄港は%d回まで。寄港とは、24時間以上の滞在です。" % RULE['stops'],
          "%s stops at most." % N[RULE['stops']].capitalize(), "寄港は%d回までですね。" % RULE['stops']),
        T("Rule three: you can make %s moves at most. A flight is one move. A train ride is one move too." % N[RULE['moves']],
          "3つ目：移動は%d回まで。飛行機で1回。鉄道に乗るのも1回です。" % RULE['moves'],
          "%s moves. Trains count too." % N[RULE['moves']].capitalize(), "移動は%d回まで。鉄道も数えるのですね。" % RULE['moves']),
        T("Rule four: you can visit the same country %s times at most." % N[RULE['same_country']],
          "4つ目：同じ国には%d回まで寄れます。" % RULE['same_country'],
          "%s times for one country." % N[RULE['same_country']].capitalize(), "1つの国に%d回まで。" % RULE['same_country']),
        T("Rule five: the trip is ten days at least, and one year at most. Your trip is thirty days.",
          "5つ目：旅の長さは10日から1年まで。あなたの旅は30日です。",
          "Thirty days. That is fine.", "30日。大丈夫ですね。"),
    ], intro='The Round the World desk. Star Alliance rules.')

    # ---------- ルートを一緒に数える(088)。数字は route_facts() から ----------
    stops = [c for c, _ in ROUTE_STOPS]
    scene(D, 'win_count', [
        T("Let's check your route together. First, the stops. %s." % ', '.join(stops[0:5]),
          "あなたのルートをいっしょに確かめましょう。まず寄港地。" + '、'.join(JPN[c] for c in stops[0:5]) + "。",
          "That is five stops.", "5か所です。"),
        T("%s." % ', '.join(stops[5:10]), '、'.join(JPN[c] for c in stops[5:10]) + "。",
          "Five more. Ten stops.", "あと5か所。10か所です。"),
        T("%s." % ', '.join(stops[10:15]), '、'.join(JPN[c] for c in stops[10:15]) + "。",
          "Five more. %s stops!" % N[F['stops']].capitalize(), "あと5か所。%dか所！" % F['stops']),
        T("%s. That is the limit, and you are right on it. Now the moves. You have %s flights, and %s train rides: Rome to Zurich, Zurich to Frankfurt, and Frankfurt to London."
          % (N[F['stops']].capitalize(), N[F['flights']], N[F['rail']]),
          "%d回。ちょうど上限ですね。次は移動。飛行機が%d回、鉄道が%d回：ローマからチューリッヒ、チューリッヒからフランクフルト、フランクフルトからロンドン。" % (F['stops'], F['flights'], F['rail']),
          "%s flights and %s trains. %s moves." % (N[F['flights']].capitalize(), N[F['rail']], N[F['moves']].capitalize()),
          "飛行機%d回と鉄道%d回。移動は%d回です。" % (F['flights'], F['rail'], F['moves'])),
        T("%s. Right on the limit again. Now the countries. You visit the United States %s times: %s, %s, and %s."
          % (N[F['moves']].capitalize(), N[F['max_same']], F['us'][0], F['us'][1], F['us'][2]),
          "%d回。これもちょうど上限。次は国。アメリカには%d回寄ります。%s、%s、%s。" % (F['moves'], F['max_same'], JPN[F['us'][0]], JPN[F['us'][1]], JPN[F['us'][2]]),
          "%s times. That is the limit, too." % N[F['max_same']].capitalize(), "%d回。それも上限ですね。" % F['max_same']),
        T("Last, your trip goes west, one way, and home to Japan. It is thirty days. Everything fits the rules. It is a good route!",
          "最後に。旅は西へ、一方向に進んで、日本に帰ります。期間は30日。すべて決まりに合っています。いいルートです。",
          "Everything fits. Thank you!", "すべて合っています。ありがとう。"),
    ], intro='The Round the World desk. Your route.')

    # ---------- 値段（3通り。発券で使うのは star だけ。ow は2周目用に残す） ----------
    # タスク188: 値段は1往復(180の判断待ちaの候補)。2往復の版は win_price_<券>_v180 に残す
    for key in ('star', 'ow5', 'ow4'):
        words, num, _ = PRICE[key]
        # タスク223: 値段はスタッフが日本語で言い、キングは「I'll take it.」だけ(長い数字の英語は言わない)。ルルが数字を文字だけで言いなおす。
        #      188 の版(数字の英語全文をキングが言う)は win_price_<券>_v188 に残す
        scene(D, 'win_price_' + key, [
            T("The ticket is %s yen, and fuel and taxes are extra." % words, "お値段は%s円です。燃油サーチャージと税金は、別になります。" % ja223.man_jp(num),
              "I'll take it.", "これにします。",
              lu="%s円で、燃油と税金は別なんだね" % ja223.man_jp(num)),
        ])
        scene(D, 'win_price_' + key + '_v188', [
            T("The ticket is %s yen, and fuel and taxes are extra." % words, "券は%s円で、燃油と税は別です。" % num,
              (words[0].upper() + words[1:]) + " yen. I'll take it.", "%s円。これにします。" % num),
        ])
        scene(D, 'win_price_' + key + '_v180', [
            T("The ticket is %s yen." % words, "券は%s円です。" % num,
              (words[0].upper() + words[1:]) + " yen.", "%s円。" % num),
            T("Fuel and taxes are extra. Do you want to buy it?", "燃油と税は別です。買いますか。",
              "Okay. I'll take it.", "はい。これにします。"),
        ])

    # ---------- 読み上げ確認（004 の S3。3通り） ----------
    for key in ('star', 'ow5', 'ow4'):
        words, num, cont = PRICE[key]
        cont_jp = {'Five': '5', 'Four': '4'}[cont]
        # タスク223: 券の中身はスタッフが日本語で読み上げ、キングは短い英語で「合っています」と答えるだけ(34語の読み上げ readback はやめた)。
        #      中身(30日・大陸の数・5日に羽田・最初はナイロビ)は、旧い読み上げ readback() と同じ。旧い版は win_rb_<券>_v188 に残す
        # 2026-12-21(羽田の短縮 候補2・キング決定): 値段の往復(win_price_<券>)をやめ、券の中身の確認の1つ目で値段も言う。
        #   燃油と税金が別なのは、ルルの合いの手で残す。値段だけの往復の版(win_price_<券>)はデータに残す(流れからは行かない)。前の版は win_rb_<券>_v223
        scene(D, 'win_rb_' + key, [
            T("Let me check your ticket. Round the world, business class, %s continents in thirty days, for %s yen." % (cont.lower(), words),
              "券の中身を確認します。世界一周、ビジネスクラス、30日で%s大陸、お値段は%s円です。" % (cont_jp, ja223.man_jp(num)),
              "Yes. I'll take it.", "はい。これにします。",
              lu="%s円で、燃油と税金は別なんだね" % ja223.man_jp(num)),
            T("You leave Haneda on the fifth, and your first city is Nairobi.", "5日に羽田を出発して、最初の町はナイロビです。",
              "Yes. Please issue the ticket.", "はい。発券してください。",
              lu="5日に羽田を出て、最初はナイロビなんだね",
              rep=("Thank you. Everything is right.", "ありがとうございます。すべて合っています。")),
        ], intro='The Round the World desk. Your ticket is ready.')
        scene(D, 'win_rb_' + key + '_v223', [
            T("Let me check your ticket. Round the world, business class, %s continents in thirty days." % cont.lower(),
              "券の中身を確認します。世界一周、ビジネスクラス、30日で%s大陸です。" % cont_jp,
              "Yes, that's right.", "はい、合っています。",
              lu="30日で%s大陸、ビジネスクラスだね" % cont_jp),
            T("You leave Haneda on the fifth, and your first city is Nairobi.", "5日に羽田を出発して、最初の町はナイロビです。",
              "Yes. Please issue the ticket.", "はい。発券してください。",
              lu="5日に羽田を出て、最初はナイロビなんだね",
              rep=("Thank you. Everything is right.", "ありがとうございます。すべて合っています。")),
        ], intro='The Round the World desk. Your ticket is ready.')
        scene(D, 'win_rb_' + key + '_v188', [
            T("Please read the ticket back to me. We must be sure everything is right.",
              "券の控えを読み上げてください。すべて合っているか、確かめましょう。",
              readback(words, cont), readback_jp(num, cont_jp), diag='readback',
              rep=("Perfect. Everything is right.", "完璧です。すべて合っています。")),
        ], intro='The Round the World desk. Your ticket is ready.')

    # ---------- 名前の確認（003 フロー10の1往復） ----------
    scene(D, 'win_name', [
        T("Last check. Your name must match your passport, letter by letter. One wrong letter, and you cannot fly.",
          "最後の確認です。お名前がパスポートと1文字でもちがうと、飛行機に乗れません。",
          "Yes, it matches.", "はい、同じです。",
          lu="名前が1文字でもちがうと、乗れないんだね",
          rep=("Good. Please go to the airline desk for your boarding pass.", "ありがとうございます。搭乗券は、航空会社のカウンターでお受け取りください。")),
    ])
