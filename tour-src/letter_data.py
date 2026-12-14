# -*- coding: utf-8 -*-
# タスク148 友達からの手紙(全モード共通の旅の出来事。PREF.silent に依存しない)。
#
# 条件: 友達A(kanpe-friends-v1 の met 成立)の host 国の「次の国」C に着いて、C のホテルの場所に初めて入ったとき、1人1通。
#   「次の国」は ROUTE(旅の順)で host の1つ後ろ。この間隔は LETTER_GAP の1か所だけ。
#   最後の2人(sin: host=bkk の次は羽田・bkk: host=羽田)は、次の国にホテルの場所が無いので手紙の置き場が無い(報告で PM に質問)。
# データ: 性格メモ(PERSONA)は fr_data.py の CHAT(友達の台詞)にある口ぐせ・誘い方だけから英語1〜2文にした。
#   pm-kit/friend-characters-v2-2026-11-29.md はリポジトリの外で、今回は取得できなかった。→ CHAT に無い性格(年齢・職業・過去・家族など)は作っていない。
# 国の事実は country_facts.py。個人名・店名・値段・時刻は入れない。日本語は画面に出さない(訳は場面データにだけ置く)。
import fr_data
from window_data import OT, O
from event_data import ev
import country_facts

LETTER_GAP = 1
ROUTE = ['doh'] + [h for h in fr_data.HOSTS if h != 'doh']   # タスク242: HOSTS の先頭にドーハ(ナイロビの歌手のチャット)が入ったので重ねない。 旅の順(友達の町コード＝そのページ。最後は羽田)

CITY = {'doh': 'Doha', 'rvn': 'Rovaniemi', 'ath': 'Athens', 'rom': 'Rome', 'zur': 'Zurich', 'fra': 'Frankfurt', 'lon': 'London',
        'lis': 'Lisbon', 'nyc': 'New York', 'hon': 'Honolulu', 'syd': 'Sydney', 'sin': 'Singapore', 'bkk': 'Bangkok', 'hnd': 'Haneda'}

# 友達13人の性格メモ(英語1〜2文)。CHAT の台詞にある口ぐせ・誘い・話し方だけ。
PERSONA = {
 'doh': "Warm and generous. Loves making hot karak tea and inviting friends to get warm. Calls people 'my friend'.",
 'rvn': "Gentle and hopeful. Loves lighting little lanterns and making wishes. Cares about friends in a crowd.",
 'ath': "Jolly and food-loving. Loves sharing little plates and says 'Opa!'. Gives friendly practical tips.",
 'rom': "Sweet and upbeat. Loves gelato by the lake and picking flavors. Says 'Ciao' and 'Bellissimo'.",
 'zur': "Calm and cozy. Loves hot chocolate and long talks. Saves seats for friends and gives careful tips.",
 'fra': "Friendly and cheerful. Loves warm pretzels and polite manners. Likes to bring extra for friends.",
 'lon': "Easygoing and kind. Plays the guitar for people and says 'Brilliant!'. Always ready to help.",
 'lis': "Sweet and kind. Loves little custard tarts in the park. Says 'Ola' and 'Obrigado'.",
 'nyc': "Laid-back and cool. Plays the saxophone at sunset and loves to chill. Says 'Hey' a lot.",
 'hon': "Calm and gentle. Teaches slow outdoor yoga and loves deep breaths. Says 'Aloha'.",
 'syd': "Easygoing and playful. Loves making coffee hearts. Says \"G'day\" and 'No worries'.",
 'sin': "Hearty and hospitable. Loves chicken rice and eating together. Always says 'Come hungry!'.",
 'bkk': "Kind and a little sentimental. Makes flower garlands and says goodbye with a big smile.",
 'nbo': "Bright and musical. Sings by the hotel pool at night and loves it when people sing along. Says 'Karibu' and 'Asante'.",
}

# タスク183: 友達ごとの決め台詞(fr_data.SIG)を性格メモの最後に足す。手紙(中継のAI)がこの一文を1回だけ入れる材料。上限(worker の LETTER_MAX_PERSONA=300字)の内側。
for _c in PERSONA:
    PERSONA[_c] += ' Signature line, to say once: "%s"' % fr_data.SIG[_c][0]

# 手紙を受け取る国C(ページ)のホテル: (場所の鍵, ホテルの場面ID, フロントの話者)。build.py の place(...,'hotel',...) と各国の data にある実物。
HOTEL = {
 'ath': ('ahotel', 'ath_hotel1', 'a_front'), 'rom': ('mhotel', 'rom_hotel1', 'm_front'), 'zur': ('zhotel', 'zur_hotel1', 'z_front'),
 'fra': ('fhotel', 'fra_hotel1', 'f_front'), 'lon': ('uhotel', 'lon_hotel1', 'l_front'), 'lis': ('lhotel', 'lis_hotel1', 'l_front'),
 'nyc': ('nyhotel', 'nyc_hotel1', 'n_front'), 'hon': ('hnhotel', 'hnl_hotel1', 'h_front'), 'syd': ('shotel', 'syd_hotel1', 's_front'),
 'sin': ('sghotel', 'sin_hotel1', 'sg_front'), 'bkk': ('khotel', 'bkk_hotel1', 'b_front'),
}


def letter_page(c):
    """友達 c の手紙を受け取るページ(国C)。ホテルの場所が無い国は None。"""
    host = fr_data.chat_host(c)   # タスク242: チャットが届く国(ナイロビの歌手=ドーハ。手紙はその次のロヴァニエミで、ホテルの場所が無いので無し)
    i = ROUTE.index(host) + LETTER_GAP
    pg = ROUTE[i] if i < len(ROUTE) else None
    return pg if pg in HOTEL else None


PAGES = dict((c, letter_page(c)) for c in PERSONA)   # c -> ページ or None
BY_PAGE = dict((pg, c) for c, pg in PAGES.items() if pg)


def vid(pg):
    return HOTEL[pg][1].split('_')[0] + '_ltfront'   # 国コード(ホテルの場面IDと同じ)＋_ltfront。声の割り当て・絵・色が、その国のホテルのフロントと同じになる


def add(D):
    # フロント場面(固定の1行)。手紙の画面は、この場面が終わったあと letters.js が開く(build.py の evFinish パッチ)
    for pg, (key, hv, sp) in HOTEL.items():
        if pg not in BY_PAGE:
            continue
        ev(D, vid(pg), 'Front desk', key, sp, [
            OT("A letter has come for you.", "お手紙が届いていますよ。", [
                O('thanks', "Thank you!", "ありがとう！", rep=("You are welcome. Here you are.", "どういたしまして。どうぞ。"))])],
            kind='short', fx='ding')


# 割りこみの置き場(evGate)。lt=友達コード。手紙が保存されていて、まだ渡していないときだけ LT.ok が通す
SLOTS = []
for _c, _pg in sorted(PAGES.items()):
    if _pg:
        SLOTS.append(dict(id='lt_' + _c, vid=vid(_pg), at='enter', key=HOTEL[_pg][0], sign=0, lt=_c))


def page_scenes(dl, code):
    return dict((vid(code), dl[vid(code)]) for _ in [0] if code in BY_PAGE and vid(code) in dl)


SEEN_LABEL = {'nbo': 'nairobi', 'doh': 'doha', 'rvn': 'rovaniemi', 'ath': 'athens', 'rom': 'rome', 'zur': 'zurich', 'fra': 'frankfurt', 'lon': 'london',
              'lis': 'lisbon', 'nyc': 'new_york', 'hnl': 'honolulu', 'syd': 'sydney', 'sin': 'singapore', 'bkk': 'bangkok', 'hnd': 'haneda'}


def payload():
    """letters.js に渡す英文データ(日本語は渡さない)。"""
    pages = {}
    for c, pg in PAGES.items():
        pages[c] = dict(pg=pg, key=HOTEL[pg][0] if pg else '')
    return dict(
        route=ROUTE, city=CITY, persona=PERSONA, pages=pages,
        facts=dict((c, v['facts']) for c, v in country_facts.FACTS.items()),
        seenLabel=SEEN_LABEL, max_try=3)
