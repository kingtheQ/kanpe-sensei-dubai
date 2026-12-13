# -*- coding: utf-8 -*-
"""タスク196: 滞在日に出発しようとすると、スタッフに断られる場面(24時間ルールの受け皿)。台詞と、断る役の絵・声の対応。

出し方(trip.js の stayRefusal / refuseTab)
  ・出す場所: 各都市の「出発」タブ(滞在日・到着日に押したとき) と、世界マップの搭乗ゲート。本当の出発日には出ない。
  ・断るのは、その都市の出発まわりにいる既存のスタッフ(絵=tour/assets/art/npc の既存の絵、声=AZV_MAP の既存の話者キー)。新しい絵・声は作らない。
    絵が無い都市(ドーハ・ロヴァニエミ)は、本編の場面と同じドット絵(SP の話者)で描く。
  ・台詞は都市のスタッフの話し方に合わせて1都市ずつ書いた(決まり文句は作らない)。英語だけ。日本語・数字・場所名の看板は画面に出さない。
    arr=到着した日に、もう一度出発しようとした／tom=滞在日で、出発が明日／later=滞在日で、出発がもっと先／again=同じ日に繰り返したときの短い1行(日にちは言わない)。
  ・ルルの一言は1行まで。旅で初めて断られたときだけ、24時間ルールの言葉(first)。それ以降は、その場に合う短い一言(下の LULU)。
  ・保存: 繰り返しの数だけ別のキー kanpe-stay196-v1 に持つ。旅の記録(kanpe-trip-v1)・場面の記録(kanpe-tour-save-v1)・お金には書かない。
"""
# 都市(3文字コード) → ページ名(trip.js の PAGE)。出発まわりのスタッフは、各都市の出発の最初の場面に出る人(art.js の npcS・build の話者)
CITIES = {
    'NBO': dict(pg='tour', sp='nbo:qr_checkin', img='n139h114-qr_checkin', spid='qr_checkin', how='flight'),
    'DOH': dict(pg='doha', sp='doh:d_ck', img=None, spid='d_ck', how='flight'),
    'RVN': dict(pg='rovaniemi', sp='rvn:r_ck1', img=None, spid='r_ck1', how='flight'),
    'ATH': dict(pg='athens', sp='ath:a_ck', img='hexit-officer', spid='a_ck', how='flight'),
    'FCO': dict(pg='rome', sp='rom:m_tk', img='hexit-officer', spid='m_tk', how='train'),
    'ZRH': dict(pg='zurich', sp='zur:z_window', img='n145h114-z_window', spid='z_window', how='train'),
    'FRA': dict(pg='frankfurt', sp='fra:f_ticket', img='n145h56-f_ticket', spid='f_ticket', how='train'),
    'LON': dict(pg='london', sp='lon:l_ck', img='n146h56-lon_ck', spid='l_ck', how='flight'),
    'LIS': dict(pg='lisbon', sp='lis:l_ck', img='n146h56-lis_ck', spid='l_ck', how='flight'),
    'JFK': dict(pg='newyork', sp='nyc:n_ticket', img='n147h114-ticket', spid='n_ticket', how='flight'),
    'HNL': dict(pg='honolulu', sp='hnl:h_ticket', img='n150h56-h_ticket', spid='h_ticket', how='flight'),
    'SYD': dict(pg='sydney', sp='syd:s_check', img='n151h114-check', spid='s_check', how='flight'),
    'SIN': dict(pg='singapore', sp='sin:sg_check', img='n153h114-check', spid='sg_check', how='flight'),
    'BKK': dict(pg='bangkok', sp='bkk:b_ck', img='n152h56-ck', spid='b_ck', how='flight'),
}

# 都市ごとの台詞。口調: ナイロビ=あたたかい／ドーハ=ていねいで静か／ロヴァニエミ=少ない言葉で正直／アテネ=おしゃべりでのんびり／ローマ=身ぶりが大きく陽気／
# チューリッヒ=正確でていねい／フランクフルト=きっぱり・決まりどおり／ロンドン=控えめで申しわけなさそう／リスボン=やさしくゆっくり／ニューヨーク=早口でせっかち／
# ホノルル=のんびり／シドニー=気さく／シンガポール=てきぱき・正確／バンコク=にこやかでゆったり(docs/materials/event-materials.md の「スタッフの口調」・国柄の決定に沿う。進むほど冷たくはしない)
LINES = {
    'NBO': dict(t24='Your ticket says twenty-four hours here, my friend. You can go after {T}.',
                arr="Welcome to Nairobi! But you have just landed. Your ticket needs one full day here.",
                tom="Not today, my friend! Your flight is tomorrow. Please enjoy Nairobi first.",
                later="Too early, my friend! Your flight is not today. Enjoy Nairobi!",
                again="Not yet, my friend. Another day!"),
    'DOH': dict(t24='This ticket needs twenty-four hours in Doha, sir. You may leave after {T}.',
                arr="Welcome to Doha, sir. You arrived today. Your ticket needs one full day here.",
                tom="I am sorry, sir. Your flight is tomorrow. Today, please enjoy Doha.",
                later="I am sorry, sir. Today is not your flight day. Please enjoy Doha.",
                again="Not today, sir. Thank you for waiting."),
    'RVN': dict(t24='Twenty-four hours here first. Not before {T}.',
                arr="You just arrived. One full day here first. That is your ticket.",
                tom="Not today. Your flight is tomorrow. Go and see the snow.",
                later="Not today. It is too early for your flight. Enjoy Lapland.",
                again="Still no. Another day."),
    'ATH': dict(t24='Twenty-four hours in Athens first, my friend! Come back after {T}.',
                arr="Welcome to Athens! Already leaving? No, no. Your ticket needs one full day first.",
                tom="Ah, not today, my friend! Your flight is tomorrow. Go and see the old temple!",
                later="Not yet, my friend! This is not your flight day. Take it slowly!",
                again="Again? Ha! Not today, my friend."),
    'FCO': dict(t24='Twenty-four hours in Rome first! Your train can wait. Come back after {T}!',
                arr="Eh, you just arrived! Your ticket needs one full day in Rome, my friend.",
                tom="Not today! Your train is tomorrow. Today, gelato!",
                later="Not today! This is not your train day. Enjoy Rome first!",
                again="Again? No, no, no. Not today!"),
    'ZRH': dict(t24='This ticket needs twenty-four hours here. You can travel after {T}.',
                arr="Welcome to Zurich. You arrived today. Your ticket needs one full day here.",
                tom="Sorry, not today. Your train is tomorrow. Please come back then.",
                later="Sorry, it is too early. This is not your train day.",
                again="Not today. Thank you."),
    'FRA': dict(t24='The rule is twenty-four hours. You can travel after {T}. Not before.',
                arr="You just arrived. The rule is clear: one full day here first.",
                tom="No. Your train is tomorrow. Please come back tomorrow.",
                later="No. This is not your train day. Please check your ticket.",
                again="Same answer. Not today."),
    'LON': dict(t24='I am afraid this ticket needs twenty-four hours here. You can go after {T}.',
                arr="Sorry, I am afraid you have only just arrived. Your ticket needs one full day in London.",
                tom="Sorry, not today, I am afraid. Your flight is tomorrow. A lovely day for a walk, though.",
                later="Sorry, I am afraid it is too early. This is not your flight day.",
                again="Sorry, still not today. Thank you for understanding."),
    'LIS': dict(t24='Twenty-four hours here first, my dear. You can go after {T}.',
                arr="Welcome to Lisbon! Please, slowly. Your ticket needs one full day here first.",
                tom="Not today, my dear. Your flight is tomorrow. Today, enjoy the city.",
                later="Not yet. This is not your flight day. Lisbon is waiting for you!",
                again="Slowly, slowly. Not today."),
    'JFK': dict(t24='Twenty-four hours here, buddy. That is the ticket. Come back after {T}!',
                arr="Whoa, you just landed! One full day in New York first. That is the ticket.",
                tom="Not today! Your flight is tomorrow. Go see the city!",
                later="Not today, buddy! Wrong day. Go see the city!",
                again="Still not today, buddy. Next!"),
    'HNL': dict(t24='Twenty-four hours here first, friend. Come back after {T}. No hurry!',
                arr="Aloha! You just arrived. Your ticket needs one full day here. Relax!",
                tom="Not today, friend. Your flight is tomorrow. Go enjoy the beach!",
                later="Not today, friend. Too early for your flight. Beach time!",
                again="Not today, friend. No hurry!"),
    'SYD': dict(t24='Twenty-four hours here first, mate. Come back after {T}. No worries!',
                arr="G'day! You only just landed. Your ticket needs one full day here, mate.",
                tom="Not today, mate. Your flight is tomorrow. No worries!",
                later="Not today, mate. Too early for your flight. Take it easy!",
                again="Still not today, mate."),
    'SIN': dict(t24='This ticket needs twenty-four hours here. You can go after {T}. Please check the time.',
                arr="You have just arrived. The rule: this ticket needs one full day here.",
                tom="Not today. Your flight is tomorrow. Please check your ticket.",
                later="Sorry, too early. This is not your flight day. Please check the date on your ticket.",
                again="Not today. Please check the date again."),
    'BKK': dict(t24='Please stay twenty-four hours first, sir. You can go after {T}.',
                arr="Welcome to Bangkok! Please stay one full day first. That is your ticket.",
                tom="Not today, sir. Your flight is tomorrow. Please enjoy Bangkok!",
                later="Not yet, sir. This is not your flight day. Please enjoy Bangkok!",
                again="Not yet, sir. No hurry. Please enjoy Bangkok."),
}

# ルルの一言(1行まで)。first=旅で初めて断られたときだけ(24時間ルールの言葉。窓口の決まり「寄港=24時間以上」と同じ言い方)。
# それ以降は、場合ごとの短い一言から日にちと都市で1つ選ぶ(毎回おなじにしない)。
LULU = dict(
    first="A stop is a stay of twenty-four hours or more. That is our ticket's rule.",
    arr=["Oops! We just got here.", "Oh! Let's look around first."],
    tom=["Okay, tomorrow, then!", "One more night here."],
    later=["We have time. Let's look around.", "Not yet. Let's explore!"],
    # タスク210: 着いた次の日で、まだ24時間たっていないとき／24時間はたったが、街の必須が残っているとき(スタッフでなくルルが言う)
    t24=["Almost! Let's wait a little.", "Not yet. Let's look around!"],
    todo=["We are not done here yet. Let's see everything first!", "Wait, King. We still have places to see here!"],
)
# タスク210(キング決定 2026-12-13): 断る場面で、スタッフが「到着から24時間(◯時◯分まで)」と具体的な時刻を言う。{T}=出発できる時刻(例 3:25 PM tomorrow。trip.js が都市の時計で入れる)。
# AFTER=同じ日に繰り返したときの短い版に足す1文。TODO_GATE=世界マップのゲートで、24時間はたったが街の必須が残っているとき。
AFTER = "After {T}."
TODO_GATE = "Not yet. You still have places to see in this city."

# 世界マップの搭乗ゲート用(ゲートの係員。絵は世界マップのゲートの係員のまま・声はブラウザの読み上げ)。都市のスタッフの台詞(LINES)を、そのまま使う。


def payload():
    out = {}
    for code, c in CITIES.items():
        l = LINES[code]
        for k in ('arr', 'tom', 'later', 'again'): assert l[k] and not any(ch.isdigit() for ch in l[k]) and len(l[k].split()) <= 17, (code, k)
        assert l['t24'].count('{T}') == 1 and 'twenty-four hours' in l['t24'].lower() and not any(ch.isdigit() for ch in l['t24']), code
        out[code] = dict(sp=c['sp'], img=c['img'], spid=c['spid'], pg=c['pg'], how=c['how'], **l)
    for k, v in LULU.items():
        for t in ([v] if isinstance(v, str) else v): assert t and not any(ch.isdigit() for ch in t), k
    return dict(c=out, lulu=LULU, after=AFTER, todoGate=TODO_GATE)
