# -*- coding: utf-8 -*-
"""oneworld の券のときだけ言いかえる台詞(2026-12-24)。

ホノルルの出発の2場面は、スター券では「オークランド乗り継ぎでシドニーへ」。oneworld では、ホノルルの次は羽田(旅の最後の便)なので、行き先を言う行だけを差しかえる。
スター券の台詞(hon_data.py)は1文字も変えない。ホノルルのページが開いたとき、券が oneworld なら DLG の行に上書きする(build.py)。
行の番号は、できあがった場面の lines の番号(0から。相手・自分の行を1つずつ数える)。n/y=英語、jp=日本語の訳。o0/o1=選択肢の1つめ・2つめ。
新しい場面・絵・声の人は足していない(同じ係員が同じ声で言う)。金額・便名・会社名は出さない。
"""
OWDLG = {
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
# 場所の札の下の1行(地図の案内)。行き先を言うもの
OWTIP = {'hnboard': '東京行きのゲートを探す'}


def js(J):
    """ホノルルのページに足す1行。券が oneworld のときだけ上書きする"""
    return ("/* 2026-12-24: oneworld の券のときだけ言いかえる台詞(ow1224_data.py) */\n"
            "window.OW1224={d:" + J(OWDLG) + ",t:" + J(OWTIP) + ",on:0,apply:function(){try{if(OW1224.on||TRIP.state().tk!=='ow')return false;OW1224.on=1;"
            "Object.keys(OW1224.d).forEach(function(v){var o=OW1224.d[v],D=DLG[v];if(!D)return;if(o.fin)D.fin=o.fin;if(o.intro)D.intro=o.intro;"
            "Object.keys(o.lines||{}).forEach(function(i){var a=o.lines[i],L=D.lines[i];if(!L)return;['n','y','jp'].forEach(function(k){if(a[k])L[k]=a[k]});"
            "['o0','o1'].forEach(function(k,j){if(a[k]&&L.opts&&L.opts[j]){L.opts[j].y=a[k].y;L.opts[j].jp=a[k].jp}})})});"
            "Object.keys(OW1224.t).forEach(function(p){if(PBY[p]&&PBY[p].tip)PBY[p].tip[1]=OW1224.t[p]});return true}catch(e){return false}}};OW1224.apply();\n")


def rows():
    """報告・テスト用: (場面, 行, 前, 後) は test_owstay1224.py が hon_data と突き合わせて作る"""
    return [(v, int(i), a) for v, o in OWDLG.items() for i, a in o.get('lines', {}).items()]
