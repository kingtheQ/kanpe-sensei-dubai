# -*- coding: utf-8 -*-
"""oneworld の券のときだけ言いかえる台詞(2026-12-24。2026-12-28 owroute1228 で新しい道順に合わせて広げた)。

町ごとの「次の町」「着き方」が、スター券と oneworld でちがう所だけを差しかえる。スター券の台詞(各都市の *_data.py)は1文字も変えない。
  ロンドン  : スター=ブリュッセルからユーロスター→次はリスボン(第2ターミナル・TAP) / oneworld=ヒースローに飛行機で着く→次はニューヨーク(第5ターミナル・ブリティッシュ・エアウェイズ)
  ニューヨーク: 次はどちらもホノルル。スターの券の決まり(1つの国で3回まで)を言う1行だけ替える
  ホノルル  : 次はどちらもシドニー。スター=オークランドで乗り継ぎ / oneworld=乗り継ぎなし
  シンガポール: 次はどちらもバンコク。スター=直行 / oneworld=クアラルンプールで乗り継ぎ
ほかの町(ナイロビ・ドーハ・ロヴァニエミ・シドニー・バンコク)は、行き先の言葉が両方の券で合っているので替えない(恒常テスト test_owroute1228.py が、全部の台詞を数えて確かめる)。
都市のページが開いたとき、券が oneworld なら DLG の行に上書きする(build.py)。
行の番号は、できあがった場面の lines の番号(0から。相手・自分の行を1つずつ数える)。n/y=英語、jp=日本語の訳。o0/o1=選択肢の1つめ・2つめ(y・jp・card・en を替えられる)。
新しい場面・絵・声の人は足していない(同じ係員が同じ声で言う)。金額・便名は出さない。会社名は、スター券の台詞が会社名を言う1か所(ロンドンの案内所)だけ。
"""
OWDLG = {'london': {
    'lon_arr1': {
        'intro': 'ヒースロー空港で入国審査を終えて、列車を乗りついでセントパンクラス駅へ。青い鉄の大屋根の下に大きな丸時計。案内係の女性は早口で、列車が着くたびに押しよせる人の波を、手ぶりで前へ流している。',
        'lines': {
            1: {'y': "*Thank* *you*. *We* *showed* our *passports* at *Heathrow* *Airport*. *Can* *we* *go* *straight* *out*?",
                'jp': 'ありがとう。ヒースロー空港でパスポートを見せました。そのまま出てもいいですか。'},
            2: {'n': "That's right. The border checks were done at the airport, so there's nothing more to do here. Walk to the end of the platform.",
                'jp': 'そうです。入国の確認は空港で済んでいるので、ここでやることはもうありません。ホームの端まで歩いて。'}}},
    'lon_info1': {
        'intro': '駅の案内所。明日はニューヨークへ、ヒースローから飛ぶ。係の女性は、うしろの列をちらりと見てから、早口でてきぱきと答える。',
        'lines': {
            1: {'y': "*Hello*. *We* *fly* to *New* *York* *tomorrow* from *Heathrow*. *How* *can* *we* *check* the *flight*?",
                'jp': 'こんにちは。明日、ヒースローからニューヨークへ飛びます。便の確認はどうすればいいですか。'},
            3: {'y': "*British* *Airways*. *Which* *terminal* is that?", 'jp': 'ブリティッシュ・エアウェイズです。どのターミナルですか。'},
            4: {'n': "British Airways to New York? That's Terminal Five at Heathrow. Anything else?",
                'jp': 'ブリティッシュ・エアウェイズのニューヨーク行きなら、ヒースローの第5ターミナル。ほかには？'}}},
    'lon_dep_board1': {
        'intro': 'ヒースロー第5ターミナルの出発ホール。右の案内板に、行き先の列が並んでいる。ニューヨーク行きの行を探すと、ゲートの欄は「Wait in lounge」。案内係の男性は、その欄の前で止まる人を毎日たくさん見ている。',
        'lines': {
            1: {'y': "*Yes*. *We* are *flying* to *New* *York*. *How* *do* *we* *read* this *board*?", 'jp': 'はい。ニューヨークへ飛びます。この案内板は、どう見ればいいですか。'},
            2: {'n': "Sure. Time on the left, city in the middle, gate on the right. Go on, find New York.", 'jp': 'ええ。左が時刻、まん中が都市、右が搭乗口。さあ、ニューヨークを探して。'},
            3: {'y': "*I* *found* *New* *York*, *but* *I* *cannot* *see* the *gate*.", 'jp': 'ニューヨークを見つけました。でも、ゲートが見つかりません。'},
            5: {'o0': {'y': "*Which* *gate* is *New* *York*, *please*?", 'jp': 'ニューヨーク行きは何番ゲートですか。'}}}},
    'lon_dep_ticket1': {
        'intro': 'ヒースロー第5ターミナルのチェックイン。世界一周の航空券を見せる。係員はてきぱきと進め、聞かれることを先に答える。',
        'fin': 'Enjoy New York.',
        'lines': {
            2: {'n': "Lovely. A world ticket. Let me find the booking. New York today?", 'jp': 'いいですね、世界一周の航空券。予約を探しますね。今日はニューヨーク？'},
            3: {'y': "*Yes*, *New* *York* *today*. *We* are *going* *around* the *world*.", 'jp': 'はい、今日はニューヨークです。世界を一周しています。'},
            7: {'y': "*Does* the *bag* *go* *all* the *way* to *New* *York*?", 'jp': '荷物はニューヨークまで行きますか。'},
            8: {'n': "That's right. Straight to New York, on this one ticket. You pick it up there. Here are your boarding passes. Security's next. Have a good flight.",
                'jp': 'そうです。この1枚でニューヨークまで直行。受け取りは向こうで。こちら搭乗券。次は保安検査です。よい空の旅を。'}}},
    'lon_hotel_checkout': {'lines': {
        7: {'y': "*New* *York*, *by* *plane*. *But* *first*, *one* *more* *walk* in *London*.", 'jp': '飛行機でニューヨークへ。でもその前に、もう一度ロンドンを歩きます。'}}},
    'lon_rv_out_b': {'lines': {
        8: {'n': "Excellent. Follow the signs, and keep your passports close. Safe trip to New York.",
            'jp': 'それはいいですね。表示のとおりに、パスポートは手元に。ニューヨークまで、どうぞお気をつけて。'}}},
    'lon_rv_cab_d': {'lines': {
        1: {'y': "*Yes*. *We* *fly* to *New* *York* *soon*.", 'jp': 'はい。もうすぐニューヨークへ飛びます。'},
        2: {'n': "New York, eh? Lots of tall buildings there, I hear. Where to now?", 'jp': 'ニューヨークか。高い建物が多いらしいね。で、今はどちらまで？'}}},
    'lon_rv_night_d': {'lines': {
        3: {'y': "*Yes*. *New* *York* is our *next* *stop*.", 'jp': 'はい。次はニューヨークです。'},
        4: {'n': "New York. Then please don't pack our adapter by mistake.", 'jp': 'ニューヨークですか。では、うちの変換プラグを、まちがえて荷物に入れないでくださいね。'}}},
    # 空港の駅員との寄り道: フィンエアーは第3ターミナルに着く(スターのユーロスターの旅では、どちらの答えも空港の中の話)
    'lon_x_apt_express': {'lines': {
        5: {'o0': {'y': "*We* are in *Terminal* *Three*.", 'jp': 'ターミナルスリーにいます。', 'card': 'Terminal Three', 'en': 'Terminal Three'}}}},
}, 'newyork': {
    'nyc_dep_ticket1': {'lines': {
        2: {'n': "Round the world? Wow. And Hawaii is your second stop in America. Nice trip.", 'jp': '世界一周？わあ。ハワイは、アメリカで2か所目の寄港ね。いい旅だわ。'}}},
}, 'honolulu': {
    'hnl_dep_board1': {'lines': {
        3: {'y': "*We* are *going* to *Sydney*. So *I* *find* *Sydney* in the *list*.", 'jp': 'シドニーへ行きます。だから、リストの中からシドニーを探します。'},
        5: {'o0': {'y': "The *gate* is on the *same* *line* as *Sydney*.", 'jp': 'ゲートは、シドニーと同じ行にあります。'}}}},
    'hnl_dep_ticket1': {'lines': {
        2: {'n': "Great, you're in the right place. This is the Australia counter. No change of planes today.",
            'jp': 'はい、ちょうどいいところに。ここはオーストラリア行きのカウンターです。今日は乗り継ぎなしですね。'},
        4: {'n': "Sure, your ticket's fine. One flight, all the way to Sydney. Window seat or aisle seat?",
            'jp': '大丈夫、切符はそのまま使えます。1つの便で、シドニーまで。窓側と通路側、どちらにしますか。'}}},
}, 'singapore': {
    'sin_dep_checkin1': {'lines': {
        2: {'n': "Let me check... Yes, Bangkok, and you change planes in Kuala Lumpur. You're all set.",
            'jp': '確認しますね…はい、バンコクですね。クアラルンプールで乗り継ぎです。大丈夫です。'}}},
    'sin_dep_board1': {
        'intro': '大きな出発案内板の前。バンコクへは、クアラルンプールで乗り継ぐ。クアラルンプール行きの行を探すが、ゲートが出ていない。案内係は、こちらの顔を見ただけで、困っていることを先に言い当てる。',
        'lines': {
            1: {'y': "*Yes*, *exactly*! *Which* *gate* is the *flight* to *Kuala* *Lumpur*? *I* *cannot* *see* it.", 'jp': 'はい、そのとおりです！クアラルンプール行きは何番ゲートですか。見つかりません。'},
            2: {'n': "Don't worry, that's normal. Find Kuala Lumpur in the list. The gate will appear on the same line, closer to the time.",
                'jp': '心配いりません、よくあることです。リストでクアラルンプールを探して。時間が近づくと、同じ行にゲートが出ます。'},
            3: {'y': "*I* *found* *Kuala* *Lumpur*. So *we* *check* the *board* *again* *later*, *right*?", 'jp': 'クアラルンプールを見つけました。じゃあ、あとでもう一度案内板を見ればいいんですね。'},
            8: {'n': "No problem. Change planes in Kuala Lumpur, and have a great trip to Bangkok.", 'jp': 'どういたしまして。クアラルンプールで乗り継いで、バンコクまで、いい旅を。'}}},
}}
# 場所の札(地図の丸を押したときの2行)と、画面の見出し。行き先・着き方を言うもの。[札の1行目(None=そのまま), 2行目]
OWTIP = {'london': {'uarr': [None, '空港から列車で着いて・大きな時計と案内表示'], 'udboard': ['ヒースロー第5ターミナルの出発案内', 'ニューヨーク行きを案内板で確かめる'],
                    'udtick': [None, '世界一周の航空券・荷物はニューヨークまで']},
         'honolulu': {'hnboard': [None, 'シドニー行きのゲートを探す']},
         'singapore': {'sgboard': [None, 'クアラルンプール行きのゲートを探す']}}
OWHEAD = {'london': {'dep': 'ロンドンから出発<small>ヒースロー第5ターミナルからニューヨークへ</small>'}}
CITIES = sorted(OWDLG)

# 前の道順(ホノルルの次が羽田)のまま帰る記録だけが使う、ホノルルの出発の台詞(TRIP.owOld1228)
OLDHNL = {
    'hnl_dep_board1': {'lines': {
        3: {'y': "*We* are *going* *home* to *Tokyo*. So *I* *find* *Tokyo* in the *list*.",
            'jp': '東京へ帰ります。だから、リストの中から東京を探します。'},
        5: {'o0': {'y': "The *gate* is on the *same* *line* as *Tokyo*.", 'jp': 'ゲートは、東京と同じ行にあります。'}}}},
    'hnl_dep_ticket1': {
        'intro': '出発ロビーのチェックイン・カウンター。世界一周航空券の、最後の1枚を見せてチェックインする。係員はてきぱき明るい。',
        'fin': 'Safe trip home. Aloha.',
        'lines': {
            1: {'y': "*Aloha*. *We* are *flying* *home* to *Tokyo*. *Here* is our *round* the *world* *ticket*.", 'jp': 'アロハ。東京へ帰ります。世界一周航空券です。'},
            2: {'n': "Great, you're in the right place. Tokyo, the last flight on your ticket. No change of planes today.",
                'jp': 'はい、ちょうどいいところに。東京、この切符の最後の便ですね。今日は乗り継ぎなしです。'},
            4: {'n': "Sure, your ticket's fine. All the way around the world, and now home! Window seat or aisle seat?",
                'jp': '大丈夫、切符はそのまま使えます。世界をぐるっと一周して、いよいよおうちですね！窓側と通路側、どちらにしますか。'},
            7: {'y': "*Yes*, *we* *do*. *Will* *they* *go* *all* the *way* to *Tokyo*?", 'jp': 'はい、あります。荷物は東京まで行きますか。'},
            8: {'n': "Sure thing, all the way. I'll tag them for Tokyo. Keep the claim stickers. Here are your boarding passes. Have a good trip.",
                'jp': 'はい、東京まで行きます。東京行きのタグをつけますね。引き換えのシールはなくさないで。搭乗券です。いい旅を。'}}},
}
OLDTIP = {'hnboard': [None, '東京行きのゲートを探す']}


def js(J, city):
    """都市のページに足す1行。券が oneworld のときだけ上書きする"""
    d, t, h = J(OWDLG[city]), J(OWTIP.get(city, {})), J(OWHEAD.get(city, {}))
    if city == 'honolulu':
        d, t = '(TRIP.owOld1228()?' + J(OLDHNL) + ':' + d + ')', '(TRIP.owOld1228()?' + J(OLDTIP) + ':' + t + ')'
    # ロンドンの案内板の動く札(絵)は LISBON の行が光っているので、oneworld では重ねない(下の絵の、文字のない案内板だけになる)。ニューヨーク行きの札の絵は「必要な絵の一覧」に入れた
    x = "try{ART.londboard.dep.fx=[]}catch(e){}" if city == 'london' else ''
    return ("/* 2026-12-24・owroute1228: oneworld の券のときだけ言いかえる台詞(ow1224_data.py) */\n"
            "window.OW1224={d:" + d + ",t:" + t + ",h:" + h + ",on:0,apply:function(){try{if(OW1224.on||TRIP.state().tk!=='ow')return false;OW1224.on=1;"
            "Object.keys(OW1224.d).forEach(function(v){var o=OW1224.d[v],D=DLG[v];if(!D)return;if(o.fin)D.fin=o.fin;if(o.intro)D.intro=o.intro;"
            "Object.keys(o.lines||{}).forEach(function(i){var a=o.lines[i],L=D.lines[i];if(!L)return;['n','y','jp'].forEach(function(k){if(a[k])L[k]=a[k]});"
            "['o0','o1'].forEach(function(k,j){if(a[k]&&L.opts&&L.opts[j])Object.keys(a[k]).forEach(function(q){L.opts[j][q]=a[k][q]})})})});"
            "Object.keys(OW1224.t).forEach(function(p){if(PBY[p]&&PBY[p].tip)OW1224.t[p].forEach(function(x,i){if(x)PBY[p].tip[i]=x})});"
            "Object.keys(OW1224.h).forEach(function(m){if(MODES[m])MODES[m].h=OW1224.h[m]});" + x + "return true}catch(e){return false}}};OW1224.apply();\n")


def rows():
    """報告・テスト用: (都市, 場面, 行, 替える中身)"""
    return [(c, v, int(i), a) for c, D in OWDLG.items() for v, o in D.items() for i, a in o.get('lines', {}).items()]
