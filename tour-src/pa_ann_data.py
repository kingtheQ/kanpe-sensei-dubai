# -*- coding: utf-8 -*-
"""空港アナウンスの台本表(環境音に入れる、現地語＋英語の場内放送)。

- 空港の場面の環境音(amb236_data の terminal 系 13 本)と、空港のかわりに駅が到着・出発の場面になる都市の駅の環境音(station 系 4 本)の
  合わせて 17 本が対象。どの場面にどの音が当たるかは amb236_data.py の表(PLACE)で決まっていて、ここは音の名前ごとの台本だけ。
- 1周(60秒)に放送が 2 回: 1回目=搭乗・乗車の案内(boarding)、2回目=最終案内(final)。放送のたびに チャイム → 現地語 → 英語 の順。
  英語圏の空港(ロンドン・シドニー・シンガポール・ニューヨーク・ホノルル)は英語だけ(現地語の行は None)。
- 便名: 実在の便名は使わない。航空会社の名前も記号(2文字+数字)も入れず、数字だけの架空の便(例 217 / 305)にする。
  現地語と英語は同じ数字(便・ゲート・ホーム)を言う(恒常テスト test_pa_ann.py が見る)。
- 合成の声は espeak-ng(tour-src/pa_tts.py)。声の名前はそこの espeak の声。台本の言い回しは、ネイティブの人の確認はまだ(実機・耳での確認は未)。
- 音の作り方(帯域・残響・音量)は amb236_gen.py の announce_layer。ここには台本と声だけ。
"""

# 声(espeak)。女性の声は +f3 など(変種)。現地語は言語ごとに 1 つ、英語は空港ごとに少し変える
V_EN_UK = 'en-gb-x-rp'
V_EN_US = 'en-us'

# 音の名前 → {'city': 都市, 'kind': 'air'(空港)|'rail'(駅), 'events': [{...}, {...}]}
# event: {'t': 'boarding'|'final', 'loc': (声, 文) か None, 'en': (声, 文), 'at': 放送の始まる時刻(秒, 1周60秒の中)}
ANN = {
    'hnd-terminal': {'city': '羽田', 'kind': 'air', 'lang': 'ja', 'events': [
        {'t': 'boarding', 'at': 6.0,
         'loc': ('ja+f3', '217びん ローマゆきは、ただいま 12ばんゲートで ごとうじょうを おうけしています。'),
         'en': (V_EN_UK + '+f3', 'Flight 217 to Rome is now boarding at gate 12.')},
        {'t': 'final', 'at': 35.0,
         'loc': ('ja+f3', '305びん ロンドンゆきの さいしゅうの ごあんないです。ごとうじょうの おきゃくさまは、7ばんゲートまで おいそぎください。'),
         'en': (V_EN_UK + '+f3', 'This is the final call for flight 305 to London. Please proceed to gate 7 immediately.')},
    ]},
    'nbo-terminal': {'city': 'ナイロビ', 'kind': 'air', 'lang': 'sw', 'events': [
        {'t': 'boarding', 'at': 5.0,
         'loc': ('sw+f3', 'Abiria wa ndege namba 217 kwenda Roma, tafadhali panda ndege sasa kupitia lango la 12.'),
         'en': (V_EN_UK + '+f2', 'Passengers for flight 217 to Rome, please board now through gate 12.')},
        {'t': 'final', 'at': 34.0,
         'loc': ('sw+f3', 'Huu ni mwito wa mwisho kwa abiria wa ndege namba 305 kwenda Dar es Salaam. Tafadhali nenda lango la 7 mara moja.'),
         'en': (V_EN_UK + '+f2', 'This is the final call for flight 305 to Dar es Salaam. Please go to gate 7 immediately.')},
    ]},
    'doh-terminal': {'city': 'ドーハ', 'kind': 'air', 'lang': 'ar', 'events': [
        {'t': 'boarding', 'at': 4.0,
         'loc': ('ar+f3', 'بدأ الآن صعود الركاب إلى الرحلة رقم 217 المتجهة إلى روما عند البوابة 12.'),
         'en': (V_EN_UK + '+f4', 'Boarding has now begun for flight 217 to Rome at gate 12.')},
        {'t': 'final', 'at': 33.0,
         'loc': ('ar+f3', 'النداء الأخير لركاب الرحلة رقم 305 المتجهة إلى لندن. يرجى التوجه فورا إلى البوابة 7.'),
         'en': (V_EN_UK + '+f4', 'This is the final call for flight 305 to London. Please proceed to gate 7 immediately.')},
    ]},
    'rvn-terminal': {'city': 'ロヴァニエミ', 'kind': 'air', 'lang': 'fi', 'events': [
        {'t': 'boarding', 'at': 8.0,
         'loc': ('fi+f3', 'Lennon 217 Helsinkiin portti on nyt avattu. Matkustajat pyydetään siirtymään portille 3.'),
         'en': (V_EN_UK + '+f3', 'The gate for flight 217 to Helsinki is now open. Passengers are requested to proceed to gate 3.')},
        {'t': 'final', 'at': 37.0,
         'loc': ('fi+f3', 'Viimeinen kuulutus lennolle 305 Helsinkiin. Matkustajia pyydetään saapumaan välittömästi portille 2.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for flight 305 to Helsinki. Please proceed to gate 2 immediately.')},
    ]},
    'ath-terminal': {'city': 'アテネ', 'kind': 'air', 'lang': 'el', 'events': [
        {'t': 'boarding', 'at': 6.0,
         'loc': ('el+f3', 'Η επιβίβαση για την πτήση 217 προς Ρώμη ξεκίνησε στην πύλη 12.'),
         'en': (V_EN_UK + '+f3', 'Boarding for flight 217 to Rome has started at gate 12.')},
        {'t': 'final', 'at': 35.0,
         'loc': ('el+f3', 'Τελευταία κλήση για την πτήση 305 προς Λισαβόνα. Παρακαλούμε προσέλθετε αμέσως στην πύλη 7.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for flight 305 to Lisbon. Please proceed to gate 7 immediately.')},
    ]},
    'rom-terminal': {'city': 'ローマ', 'kind': 'air', 'lang': 'it', 'events': [
        {'t': 'boarding', 'at': 5.0,
         'loc': ('it+f3', "L'imbarco del volo 217 per Londra è iniziato al gate 12."),
         'en': (V_EN_UK + '+f3', 'Boarding for flight 217 to London has started at gate 12.')},
        {'t': 'final', 'at': 34.0,
         'loc': ('it+f3', 'Ultima chiamata per il volo 305 per Lisbona. I passeggeri sono pregati di recarsi subito al gate 7.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for flight 305 to Lisbon. Please proceed to gate 7 immediately.')},
    ]},
    'lis-terminal': {'city': 'リスボン', 'kind': 'air', 'lang': 'pt', 'events': [
        {'t': 'boarding', 'at': 7.0,
         'loc': ('pt+f3', 'O embarque do voo 217 para Londres começou na porta 12.'),
         'en': (V_EN_UK + '+f3', 'Boarding for flight 217 to London has started at gate 12.')},
        {'t': 'final', 'at': 36.0,
         'loc': ('pt+f3', 'Última chamada para o voo 305 para Madrid. Os passageiros devem dirigir-se imediatamente à porta 7.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for flight 305 to Madrid. Please proceed to gate 7 immediately.')},
    ]},
    'bkk-terminal': {'city': 'バンコク', 'kind': 'air', 'lang': 'th', 'events': [
        {'t': 'boarding', 'at': 3.0,
         'loc': ('th+f3', 'เที่ยวบิน 217 ไปสิงคโปร์ เปิดให้ขึ้นเครื่องแล้ว ที่ประตู 12'),
         'en': (V_EN_UK + '+f3', 'Flight 217 to Singapore is now open for boarding at gate 12.')},
        {'t': 'final', 'at': 33.0,
         'loc': ('th+f3', 'ประกาศเรียกผู้โดยสารครั้งสุดท้าย เที่ยวบิน 305 ไปโตเกียว กรุณามาที่ประตู 7 ทันที'),
         'en': (V_EN_UK + '+f3', 'This is the final call for flight 305 to Tokyo. Please proceed to gate 7 immediately.')},
    ]},
    # --- 英語の空港(英語だけ。現地語の行は None) ---
    'lon-terminal': {'city': 'ロンドン', 'kind': 'air', 'lang': 'en', 'events': [
        {'t': 'boarding', 'at': 6.0, 'loc': None,
         'en': (V_EN_UK + '+f3', 'Flight 217 to Edinburgh is now boarding at gate 12. Please have your boarding pass ready.')},
        {'t': 'final', 'at': 35.0, 'loc': None,
         'en': (V_EN_UK + '+m3', 'This is the final call for flight 305 to Dublin. Please proceed to gate 7 immediately.')},
    ]},
    'syd-terminal': {'city': 'シドニー', 'kind': 'air', 'lang': 'en', 'events': [
        {'t': 'boarding', 'at': 5.0, 'loc': None,
         'en': (V_EN_UK + '+f2', 'Flight 217 to Melbourne is now boarding at gate 12. Please have your boarding pass ready.')},
        {'t': 'final', 'at': 34.0, 'loc': None,
         'en': (V_EN_UK + '+m2', 'This is the final call for flight 305 to Perth. Please proceed to gate 7 immediately.')},
    ]},
    'sin-terminal': {'city': 'シンガポール', 'kind': 'air', 'lang': 'en', 'events': [
        {'t': 'boarding', 'at': 7.0, 'loc': None,
         'en': (V_EN_UK + '+f4', 'Flight 217 to Kuala Lumpur is now boarding at gate 12. Please have your boarding pass ready.')},
        {'t': 'final', 'at': 36.0, 'loc': None,
         'en': (V_EN_UK + '+f4', 'This is the final call for flight 305 to Bali. Please proceed to gate 7 immediately.')},
    ]},
    'nyc-terminal': {'city': 'ニューヨーク', 'kind': 'air', 'lang': 'en', 'events': [
        {'t': 'boarding', 'at': 4.0, 'loc': None,
         'en': (V_EN_US + '+f3', 'Flight 217 to Chicago is now boarding at gate 12. Please have your boarding pass ready.')},
        {'t': 'final', 'at': 33.0, 'loc': None,
         'en': (V_EN_US + '+m3', 'This is the final call for flight 305 to Miami. Please proceed to gate 7 immediately.')},
    ]},
    'hnl-terminal': {'city': 'ホノルル', 'kind': 'air', 'lang': 'en', 'events': [
        {'t': 'boarding', 'at': 6.0, 'loc': None,
         'en': (V_EN_US + '+f2', 'Flight 217 to Los Angeles is now boarding at gate 12. Please have your boarding pass ready.')},
        {'t': 'final', 'at': 35.0, 'loc': None,
         'en': (V_EN_US + '+m2', 'This is the final call for flight 305 to Maui. Please proceed to gate 7 immediately.')},
    ]},
    # --- 空港のかわりに駅が到着・出発の場面になる都市(ローマ・チューリッヒ・フランクフルト・ロンドン)の駅。乗車の案内と最終案内 ---
    'rom-station': {'city': 'ローマ', 'kind': 'rail', 'lang': 'it', 'events': [
        {'t': 'boarding', 'at': 5.0,
         'loc': ('it+f3', 'Il treno per Napoli è in arrivo al binario 12. Si prega di stare lontani dal bordo del marciapiede.'),
         'en': (V_EN_UK + '+f3', 'The train to Naples is now arriving at platform 12. Please stand clear of the platform edge.')},
        {'t': 'final', 'at': 34.0,
         'loc': ('it+f3', 'Ultima chiamata per il treno per Firenze in partenza dal binario 7. I passeggeri sono pregati di salire subito.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for the train to Florence, departing from platform 7. Please board now.')},
    ]},
    'zur-station': {'city': 'チューリッヒ', 'kind': 'rail', 'lang': 'de', 'events': [
        {'t': 'boarding', 'at': 6.0,
         'loc': ('de+f3', 'Achtung auf Gleis 12: Der Zug nach Bern fährt in Kürze ein. Bitte zurücktreten.'),
         'en': (V_EN_UK + '+f3', 'Attention on platform 12: the train to Bern is arriving shortly. Please stand back.')},
        {'t': 'final', 'at': 35.0,
         'loc': ('de+f3', 'Letzter Aufruf: Der Zug nach Basel fährt in Kürze auf Gleis 7 ab. Bitte einsteigen.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for the train to Basel, departing shortly from platform 7. Please board now.')},
    ]},
    'fra-station': {'city': 'フランクフルト', 'kind': 'rail', 'lang': 'de', 'events': [
        {'t': 'boarding', 'at': 4.0,
         'loc': ('de+f3', 'Achtung auf Gleis 9: Der Zug nach München fährt in Kürze ein. Bitte zurücktreten.'),
         'en': (V_EN_UK + '+f3', 'Attention on platform 9: the train to Munich is arriving shortly. Please stand back.')},
        {'t': 'final', 'at': 33.0,
         'loc': ('de+f3', 'Letzter Aufruf: Der Zug nach Köln fährt in Kürze auf Gleis 5 ab. Bitte einsteigen.'),
         'en': (V_EN_UK + '+f3', 'This is the final call for the train to Cologne, departing shortly from platform 5. Please board now.')},
    ]},
    'lon-station': {'city': 'ロンドン', 'kind': 'rail', 'lang': 'en', 'events': [
        {'t': 'boarding', 'at': 7.0, 'loc': None,
         'en': (V_EN_UK + '+f3', 'The train to Leeds is now arriving at platform 3. Please stand behind the yellow line.')},
        {'t': 'final', 'at': 36.0, 'loc': None,
         'en': (V_EN_UK + '+m3', 'This is the final call for the train to Brussels, departing from platform 5. Please board now.')},
    ]},
}

# 放送の言語 → 台本に出てほしい文字(恒常テスト用。現地語の行が、その言語の文字で書かれているか)
SCRIPT_RE = {
    'ja': r'[぀-ヿ]', 'sw': r'[A-Za-z]', 'ar': r'[؀-ۿ]', 'fi': r'[A-Za-z]', 'el': r'[Ͱ-Ͽ]',
    'it': r'[A-Za-z]', 'pt': r'[A-Za-z]', 'th': r'[฀-๿]', 'de': r'[A-Za-z]', 'en': r'[A-Za-z]',
}

# 放送の大きさ: 1周の中のざわめきに対する相対 dB(小さめ。会話の声より十分に小さい)と、放送のあいだの間(秒)
LAYER_DB = -3.0
GAP_LOC_EN = 0.6
