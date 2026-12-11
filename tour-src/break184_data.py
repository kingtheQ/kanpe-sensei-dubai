# -*- coding: utf-8 -*-
# タスク184(後半10都市の型破り): 同じ型の場面(ホテル・みやげ屋・出発)に「条件を1つずつ」つける表。
#
# ねらい(177レビュー 優先4位・12位): アテネ以降は ホテル・みやげ屋・出発 が同じ問答のくり返しで、難しさも横ばいだった。
#   台本の文はなるべく残し、場面ごとに条件を1つだけ変えて、くり返しを「上達の確認」に変える。
#
# 条件の種類(kind):
#   city    = その街でしかできないこと(街の場面を1つ差し替えた。台本は各都市の *_data.py)
#   ahead   = 相手が先回りして言う(台本で表す)
#   lead    = 自分が先に言う・まとめて言う(台本で表す。相手が聞く前に、こちらから確かめる)
#   swap    = 立場の入れかえ(台本で表す。自分が店の人・案内する人になる)
#   fast    = 早口の相手(仕組み: その場面の相手の番を fast の速さで読む。ふつうは .95。吹き出しを押して聞き直すと、ふつうの速さ)
#   nokanpe = カンペが見えない番(仕組み: nk に書いた番(0始まり)だけ、耳学のカードと同じ見た目にする。
#             お手本の声が流れてから言う。1回つまずくとカンペが出る。「こえを ださない モード」では使わない)
#
# 同じ型の1回目(原型)は変えない: ホテル=アテネ / みやげ屋=アテネ・ローマ / 鉄道の出発3場面=ローマ / 飛行機の出発=アテネ。
# 街でしかできないことが元からある場面(シンガポールのマーライオンの写真 sin_street1・バンコクの渡し船 bkk_street1)は差し替えていない。
#
# 外したいとき・変えたいとき: この表の1行を消す(または fast / nk の値を変える)だけでよい。台本の文は各都市のファイルにある。
ORDER = ['rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hnl', 'syd', 'sin', 'bkk']   # 旅の順(アテネの次から)。場面IDの頭3文字
CITYJP = {'rom': 'ローマ', 'zur': 'チューリッヒ', 'fra': 'フランクフルト', 'lon': 'ロンドン', 'lis': 'リスボン', 'nyc': 'ニューヨーク',
          'hnl': 'ホノルル', 'syd': 'シドニー', 'sin': 'シンガポール', 'bkk': 'バンコク'}
KINDJP = {'city': 'その街でしかできないこと', 'ahead': '相手が先回りして言う', 'lead': '自分が先に言う', 'swap': '立場の入れかえ',
          'fast': '早口の相手', 'nokanpe': 'カンペが見えない番'}
FAST_LON, FAST_NYC, FAST_SIN = 1.12, 1.2, 1.12   # 早口の速さ(ふつうは .95)。実機の耳で合わせる前提の仮の値


def C(id, kind, fast=None, nk=(), note=''):
    return dict(id=id, kind=kind, fast=fast, nk=list(nk), note=note)


COND = [
    # ---- ローマ(同じ型の2回目。ホテルだけ) ----
    C('rom_cafe1', 'city', note='コロッセオの入場券は時間指定・名前入り(入口でパスポートと照らす)。通りで売る券は断る'),
    C('rom_hotel1', 'ahead', note='フロントが「次は朝食のことを聞くんでしょう？」と先に言う'),
    # ---- チューリッヒ ----
    C('zur_cafe1', 'city', note='街の噴水の水は飲める・無料。ボトルに入れる(「高いですね」のやりとりは残した)'),
    C('zur_shop1', 'ahead', note='店員が「次は値段を聞くでしょう。タグにあります」と先に言い、「スイスの時計だから安くない」を自分が言う'),
    C('zur_hotel1', 'nokanpe', nk=[2], note='朝食の質問(3回目)'),
    C('zur_dep_board1', 'nokanpe', nk=[0], note='「何番ホームですか」(ローマで言った文)'),
    C('zur_dep_ticket1', 'ahead', note='係員が「ご質問はもうわかっています」と先に言う'),
    C('zur_dep_train1', 'nokanpe', nk=[0], note='「ここは私たちの席ですか」(ローマで言った文)'),
    # ---- フランクフルト ----
    C('fra_cafe1', 'city', note='レーマー広場の正義の女神の像(目かくしが無い)と、建て直された木組みの家'),
    C('fra_shop1', 'nokanpe', nk=[1], note='「いくらですか」'),
    C('fra_hotel1', 'ahead', note='フロントが「3つめは朝食。みなさん聞かれるので先に言います」。自分は新しい質問(荷物を預ける)をする'),
    C('fra_dep_board1', 'ahead', note='案内係が「ロンドンを探していますね」と先に言う'),
    C('fra_dep_ticket1', 'nokanpe', nk=[1], note='「この切符で乗れますか」'),
    C('fra_dep_train1', 'nokanpe', nk=[0], note='「ここは私たちの席ですか」(3回目)'),
    # ---- ロンドン(事務的で早口) ----
    C('lon_cafe1', 'city', note='コヴェント・ガーデンの大道芸(見るのは無料・終わりに帽子へ硬貨)'),
    C('lon_shop1', 'nokanpe', nk=[3], note='「もう少し小さいのはありますか」'),
    C('lon_hotel1', 'fast', fast=FAST_LON),
    C('lon_dep_board1', 'fast', fast=FAST_LON),
    C('lon_dep_ticket1', 'ahead', note='係員が「聞かれる前に言いますね。この航空券で乗れます」と先に言う。自分は新しい質問(となり同士の席・定刻か)をする'),
    C('lon_dep_gate1', 'fast', fast=FAST_LON),
    # ---- リスボン(おだやか。急がせない) ----
    C('lis_cafe1', 'city', note='黄色い路面電車(28番)の乗り方: 運転手に現金か、地下鉄のカード。かばんは前に'),
    C('lis_shop1', 'ahead', note='店員が「贈りもので、包んでほしいんでしょう」と当てる'),
    C('lis_hotel1', 'nokanpe', nk=[0, 2], note='予約とパスポート・朝食の質問'),
    C('lis_dep_checkin1', 'nokanpe', nk=[0], note='「この世界一周の航空券で乗れますか」'),
    # ---- ニューヨーク(早口でせっかち。ただし冷たくはしない) ----
    C('nyc_cafe1', 'city', note='タイムズスクエアの赤い階段の下の売り場で、当日の安い券を買う'),
    C('nyc_shop1', 'fast', fast=FAST_NYC),
    C('nyc_hotel1', 'fast', fast=FAST_NYC),
    C('nyc_dep_board1', 'fast', fast=FAST_NYC),
    C('nyc_dep_ticket1', 'nokanpe', nk=[1], note='「この航空券で乗れますか」'),
    C('nyc_dep_gate1', 'fast', fast=FAST_NYC),
    # ---- ホノルル(のんびり。こちらにまかせてくれる) ----
    C('hnl_cafe1', 'city', note='ダイヤモンドヘッドに登るには、観光客は予約が要る'),
    C('hnl_shop1', 'ahead', note='店員が「値段が知りたいでしょう？タグにあります」と先に言う'),
    C('hnl_hotel1', 'lead', note='予約・チェックイン・パスポート・カードを、聞かれる前にまとめて言う'),
    C('hnl_dep_board1', 'swap', note='自分が案内する側。案内板の読み方を、係員に説明する'),
    C('hnl_dep_ticket1', 'nokanpe', nk=[1, 3], note='「この航空券で乗れますか」「荷物はシドニーまで行きますか」'),
    C('hnl_dep_gate1', 'lead', note='靴・パソコンのことを、聞かれる前にこちらから確かめる'),
    # ---- シドニー(気さく。遊んでくれる) ----
    C('syd_cafe1', 'city', note='港のフェリー: オペラハウスの横を通る・入口でカードをタッチ'),
    C('syd_shop1', 'swap', note='自分が店の人。「値段は小さなタグに書いてあります」を自分が言う'),
    C('syd_hotel1', 'nokanpe', nk=[0], note='「チェックインをお願いします」'),
    C('syd_dep_checkin1', 'lead', note='行き先・パスポート・荷物・席を、聞かれる前に自分から言う'),
    C('syd_dep_exit1', 'nokanpe', nk=[3], note='「シンガポールへ行って、それからバンコクへ」'),
    C('syd_dep_gate1', 'nokanpe', nk=[3], note='「歩く前に、もう一度案内板を見ます」'),
    # ---- シンガポール(てきぱき・正確) ----
    C('sin_hotel1', 'fast', fast=FAST_SIN),
    C('sin_dep_checkin1', 'nokanpe', nk=[0, 1], note='「この航空券で乗れますか」「荷物はバンコクまで行きますか」'),
    C('sin_dep_board1', 'ahead', note='案内係が「ゲートがまだ出ていない。そうですね？」と先に言う'),
    C('sin_dep_gate1', 'lead', note='パソコン・水筒のことを、聞かれる前にこちらから確かめる'),
    # ---- バンコク(旅の最後。カンペなしで言う) ----
    C('bkk_hotel1', 'nokanpe', nk=[0, 3], note='チェックイン・タクシーを頼む。「この旅で最後のホテル」の1行を足した'),
    C('bkk_dep_checkin1', 'nokanpe', nk=[0], note='パスポート・世界一周の航空券・「乗れますか」を1回で'),
    C('bkk_dep_gate1', 'nokanpe', nk=[3], note='「ゲートは変わることがある。もう一度確かめます」'),
]
BY_ID = dict((c['id'], c) for c in COND)
assert len(BY_ID) == len(COND), 'break184: 同じ場面が2回ある'


def apply(D):
    """台本(data.D)に、早口(fast)とカンペなし(nk)の印をつける。台本の文は変えない。"""
    by = dict((x['id'], x) for x in D)
    for c in COND:
        x = by.get(c['id'])
        assert x is not None, 'break184: 場面がない %s' % c['id']
        ps = x['pairs']
        if c['fast']:
            for p in ps: p['fast'] = c['fast']
        for i in c['nk']:
            assert 0 <= i < len(ps) and not ps[i].get('opts'), 'break184: カンペなしはカードの番に使えない %s[%d]' % (c['id'], i)
            ps[i]['nk'] = 1
        assert (c['kind'] == 'fast') == bool(c['fast']) and (c['kind'] == 'nokanpe') == bool(c['nk']), 'break184: 種類と印が合わない %s' % c['id']
