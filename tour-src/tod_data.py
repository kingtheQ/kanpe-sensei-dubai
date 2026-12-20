# -*- coding: utf-8 -*-
# タスク117: 場所×時間帯 と 台詞の時間帯バリエーション(全ハブ・全場面共通)。データだけをここに置く。判定の仕組みは tod.js。
#
# 時間帯は4つ(現地の時 hourNow から): m=朝(5〜10時) / d=昼(11〜16時) / e=夕(17〜20時) / n=夜(21〜4時)
# 背景は昼版・夜版の2版。朝・昼 → 昼版、夕・夜 → 夜版(DAY_SLOTS)。2版そろわない場所は「1版のみ」(下の PLACE_TABLE に明記)。
SLOTS = ['m', 'd', 'e', 'n']
SLOT_JP = {'m': '朝(5-10時)', 'd': '昼(11-16時)', 'e': '夕(17-20時)', 'n': '夜(21-4時)'}
DAY_SLOTS = ['m', 'd']   # 昼版の背景を使う時間帯

# ---- 場所×時間帯の表(ハブ型の場所だけ)。key = ハブの選択肢の「場所」。値 = 時間帯ごとの行き先の場面 id ----
# 選択肢に出るのは場所の名前(英文)だけで、イベント名は出さない。ない時間帯は「静かな版」へ(入れないのではなく、短い一幕を見せて戻れる)。
# 会話・場面が1つしかない場所は、全時間帯で同じ場面(内容を失わない)。
def _all(v): return dict((s, v) for s in SLOTS)
HUB_TABLES = {
    # ナイロビ・ホテルのロビー(hsong)。プール: 朝・昼=静かなプール(nbo_pool1)、夕・夜=ショータイム(nbo_song)
    # Balcony Bar: 夕・夜=107の会話(nbo_bar1)、朝・昼=静かな版(nbo_bar_q・閉まっている)
    'hsong': {
        'nbo_pool': {'m': 'nbo_pool', 'd': 'nbo_pool', 'e': 'nbo_show', 'n': 'nbo_show'},
        'nbo_bbar': {'m': 'nbo_bar_q', 'd': 'nbo_bar_q', 'e': 'nbo_bbar', 'n': 'nbo_bbar'},
        'nbo_room': _all('nbo_room'),   # タスク241: 部屋(nbo_room)は全時間帯で同じ
    },
    # 達人賢者の広間(sage): 3つの話は全時間帯で同じ(会話しかない場所)
    'sage': {'sage_1': _all('sage_1'), 'sage_2': _all('sage_2'), 'sage_3': _all('sage_3')},
    # ドーハ到着のタクシー・メトロ(dride): どちらも本編の移動。全時間帯で同じ
    'dride': {'doh_taxi': _all('doh_taxi'), 'doh_metro': _all('doh_metro')},
    # アテネ・ローマ・バンコク到着のタクシーと電車(ataxi・mtaxi・ktaxi。2026-12-16: 選べる形に戻した): どちらも本編の移動。全時間帯で同じ
    'ataxi': {'ath_taxi1': _all('ath_taxi1'), 'ath_transit1': _all(['ath_transit1', 'ath_transit2'])},   # 2026-12-16 アテネ増量: 地下鉄は2回目から券売機で困る旅行者(差替。1回目は今のまま)
    'mtaxi': {'rom_taxi1': _all('rom_taxi1'), 'rom_train1': _all(['rom_train1', 'rom_metro_validate'])},   # 2026-12-16 ローマ増量: 空港電車は2回目からテルミニ駅で地下鉄の切符(差替。1回目は今のまま)
    'ktaxi': {'bkk_arr_bus': _all('bkk_arr_bus')},   # 2026-12-20 パタヤ行きバスだけ(タクシーと空港電車はキング「外して」。ktaxi は▶の選択の場所ではなくなった)
    # 2026-12-18 ニューヨーク増量: 自由の女神(nyliberty。寄り道)は「船で近くを通る／島に上陸する」を▶で選ぶ。全時間帯で同じ
    'nyliberty': {'nyc_x_liberty_ferry': _all('nyc_x_liberty_ferry'), 'nyc_x_liberty_island': _all('nyc_x_liberty_island')},
    # 2026-12-21 バンコク: パタヤ(kpattaya。寄り道)は行き先を▶で選ぶ(キング「入るとパタヤの寄り道7件とホテルへ行ける形」)。場面は1つずつで、時間帯で中身は変わらない。
    # その時間に出ない場面(朝と昼だけ・夕方だけ = bkk_vol_data.TODONLY)は、選択肢に出さない(build.py の todHide)。ホテルの行('@khotel')は表に入れない(ホテルの場所の次の場面へ)
    'kpattaya': dict((v, _all(v)) for v in ['bkk_x_pty_exchange', 'bkk_x_pty_tiger', 'bkk_x_pty_elephant', 'bkk_x_pty_cafe', 'bkk_x_pty_larn', 'bkk_x_pty_truth', 'bkk_x_pty_sunset']),
    # ドーハ出発のゲート・機内(dgate): 本編の進行場面。全時間帯で同じ(時刻で止めない)
    'dgate': {'doh_dep_gate': _all('doh_dep_gate'), 'doh_dep_plane': _all('doh_dep_plane')},
}

# ---- 背景の昼夜(場所のあるハブの背景 id → 昼版/夜版。片方しかないものは「1版のみ」と明記) ----
BG_TABLE = [
    # (場面, 昼版の素材, 夜版の素材, 備考)
    ('nbo_pool1(静かなプール)', 'nairobi-pool-day-v1.png', 'nairobi-pool-v2.png', '2版'),
    ('nbo_song(ショータイム)', None, 'nairobi-pool-v2.png', '1版のみ(夜版。夕・夜にしか出ない場面)'),
    ('nbo_bar1(Balcony Bar)', None, 'nairobi-balcony-bar-v1.png', '1版のみ(夜版。夕・夜にしか出ない場面)'),
    ('nbo_bar_q(閉まっているバー)', 'nairobi-balcony-bar-v1.png(照明の動きなし)', None, '1版のみ(昼用に同じ背景を使い、明かりの動きと人を外す)'),
    ('ホテルのロビー(案内の場面)', 'nairobi-hotel-lobby-v1.png', None, '1版のみ(室内。窓の明かりだけの違いは絵が未着手)'),
]

# ---- ロビーの案内の挨拶(時間帯別)。hubEn の言い替え ----
LOBBY_GREET = {
    'm': 'Good morning. Welcome to the Villa Rosa Kempinski. Where would you like to go?',
    'd': 'Good afternoon. Welcome to the Villa Rosa Kempinski. Where would you like to go?',
    'e': 'Good evening. Welcome to the Villa Rosa Kempinski. Where would you like to go?',
    'n': 'Good evening. Welcome to the Villa Rosa Kempinski. Where would you like to go?',
}

# ---- 挨拶のバリエーションの規則(全場面共通) ----
# 台詞の中の「Good morning / afternoon / evening」(と日本語訳のおはよう・こんにちは・こんばんは)は、時間帯に合わせて出し分ける。
# 台本の挨拶が、その時間帯の挨拶と同じなら何も変えない。「Good night」(別れの挨拶)は触らない。
GREET_EN = {'m': 'morning', 'd': 'afternoon', 'e': 'evening', 'n': 'evening'}
GREET_JP = {'m': 'おはようございます', 'd': 'こんにちは', 'e': 'こんばんは', 'n': 'こんばんは'}
import re
_EN = re.compile(r'(\*?Good\*? \*?)(morning|afternoon|evening)(\*?)')
_JP = re.compile(r'おはようございます|こんにちは|こんばんは')


def _swap(text, jp, slot):
    if jp:
        return _JP.sub(GREET_JP[slot], text)
    return _EN.sub(lambda m: m.group(1) + GREET_EN[slot] + m.group(3), text)


def greeting_variants(text, jp):
    """text(英)と jp(訳)から、台本と違う時間帯だけの {slot: (英, 訳)}。挨拶がなければ空"""
    if not _EN.search(text): return {}
    out = {}
    for s in SLOTS:
        e2 = _swap(text, False, s); j2 = _swap(jp, True, s)
        if e2 != text or j2 != jp: out[s] = (e2, j2)
    return out


def apply(dl):
    """会話データ dl(build.py の dl)の台詞に、挨拶の時間帯バリエーションを付ける。ない台詞は現行のまま。戻り値 = 付けた行の数と一覧"""
    rows = []
    for sid, sc in dl.items():
        L = sc['lines']
        for i, ln in enumerate(L):
            if 'n' in ln:
                v = greeting_variants(ln['n'], ln['jp'])
                if v:
                    ln['tod'] = dict((s, {'n': a, 'jp': b}) for s, (a, b) in v.items()); rows.append((sid, i, 'npc', ln['n']))
            elif 'y' in ln and ln['y']:
                v = greeting_variants(ln['y'], ln['jp'])
                if v:
                    ln['tod'] = dict((s, {'y': a, 'jp': b}) for s, (a, b) in v.items()); rows.append((sid, i, 'cue', ln['y']))
    return rows
