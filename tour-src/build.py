# -*- coding: utf-8 -*-
import json, re, sys, os
sys.path.insert(0, os.path.dirname(__file__))
import ipa, data, song_data, pa_data, camp_data, phocard_data, tod_data, box_data, cardlabel_data
import rule1226   # 2026-12-26: 場面の終わりに日本語で1つ見せる、その国の決まり
import who_en   # タスク186: 話者の札を英語にそろえる(177報告 UI #10)
import mapmusic231_data as MM231   # タスク231: マップの音楽(全都市同じメロディ・都市ごとに楽器だけ変える)
import mapmusic1218_data as MM1218   # タスク1218: キングがOKした都市は国ごとのオリジナル曲(ファイル)を地図で鳴らす
MM1218.install()
MM231.k = MM1218.wrap(MM231.k)
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAP244_SVG = open(os.path.join(ROOT, 'tour-src', 'map244.svg'), encoding='utf-8').read().strip()   # タスク244: 「マップにもどる」の地図の絵(場面の左上のボタンとメニューで同じ絵)
import names1228_gen; names1228_gen.inject()   # 2026-12-28: 人名・固有名詞を発音判定から外す一覧を、元のページ(dubai/)とグアム編に入れる。下で dubai/ を読む前に呼ぶ
src = open(os.path.join(ROOT, 'dubai', 'index.html'), encoding='utf-8').read()

# ---------- DLG ----------
missing = []
def wd(en, jp):
    p = ipa.phrase(en)
    if p is None:
        missing.append(en); p = '/' + en + '/'
    return [en, p, jp]
def bgfor(x):
    if x['id'].startswith('nbo_java'): return 'javaK'
    if x['id'].startswith('nbo_art'): return 'artK'
    if x['id'].startswith('nbo_eikaiwa'): return 'eikaiK'
    return x['bg']
def repo(v):   # 会話のあとの一言 (n, jp[, 話す人])
    r = {'n': v[0], 'jp': v[1]}
    if len(v) > 2: r['who'] = v[2]
    return r
import wplane228_data; wplane228_data.apply(data.D)   # タスク228: 羽田の出発ゲートで木の飛行機を拾う場面(最後の会話のあとに inter を1つ)
cardlabel_data.apply(data.D)   # タスク192: カードの種類(ck)と英語ラベル(en)を足す。足りなければここで止まる
import grow1222_data; grow1222_data.apply(data.D)   # 2026-12-22: キングの成長と気持ち・行動の選択(feel)。cardlabel のあとに重ねる(カードをやめた番の ck・en を外す)
dl = {}
for x in data.D:
    lines = []
    for p in x['pairs']:
        if isinstance(p, dict):   # 窓口の台本（window_data.py）: 分かれ目・相手の言い分け・長いカンペ
            nl = {'n': p['n'], 'jp': p['njp']}
            if 'by' in p: nl['by'] = dict((k, {'n': v[0], 'jp': v[1]}) for k, v in p['by'].items())
            if 'route' in p: nl['route'] = p['route']
            if 'stp' in p: nl['stp'] = p['stp']   # 窓口の地図: 寄港を何か所まで数えたか(タスク089)
            if 'cx' in p:   # この番だけ話す人を替える(宣言のルルのお手本。タスク089)。札は英語(タスク186)
                nl['cx'] = dict(p['cx'])
                if 'who' in nl['cx']: nl['cx']['who'] = who_en.en(nl['cx']['who'])
            yl = {'y': p.get('y', ''), 'jp': p.get('yjp', '')}
            if 'opts' in p: yl['opts'] = [dict((k2, v2) if k2 != 'rep' else (k2, repo(v2)) for k2, v2 in o.items()) for o in p['opts']]
            if 'cueBy' in p: yl['cueBy'] = dict((k, {'y': v[0], 'jp': v[1]}) for k, v in p['cueBy'].items())
            if 'diag' in p: yl['diag'] = p['diag']
            for _k in ('dp', 'df', 'dl', 'di'):   # 宣言を文ごとに区切る印(タスク089): dp=区切りの1文 / df=最初 / dl=最後 / di=何文目か(タスク116。声を文ごとに端末へ残す番号)
                if _k in p: yl[_k] = p[_k]
            if 'fork' in p: yl['fork'] = p['fork']   # 分かれ目(タスク053): 選ぶまでの時間を測る語
            if p.get('feel'): yl['feel'] = 1   # 2026-12-22: 気持ち・行動の選択(grow1222.js の feelOpts)
            if p.get('kj'): yl['kj'] = p['kj']   # 2026-12-22: キングの心の声(日本語の文字だけ・声なし)
            if p.get('rl'): yl['rl'] = p['rl']   # 2026-12-24(task-5): この番のあとのルルの一言(わざとのおっちょこちょい)。[英語, 話す人]
            if 'cards' in p: yl['cards'] = 1; yl['ck'] = p['ck']   # 単語カードで選ぶ分かれ目(タスク061)。タスク192: カードの文字は英語(opts の en)、初めての種類(ck)だけカードを出す
            if 'rep' in p:
                yl['rep'] = {'n': p['rep'][0], 'jp': p['rep'][1]}
                if len(p['rep']) > 2: yl['rep']['who'] = p['rep'][2]   # 反応を言う人が別のとき(店番イベント120: ルルの一言)
            if 'slow' in p: nl['slow'] = p['slow']   # 詰まったとき客がゆっくり言い直す(タスク120): [1回目, 2回目, 3回目で「わかりました」]
            if p.get('nh'): nl['nh'] = 1   # この番はルルがいない=ヘルプボタンなし(タスク120)
            if p.get('fast'): nl['fast'] = p['fast']   # タスク184: この番の相手は早口(読み上げの速さ。ふつうは .95)。吹き出しを押して聞き直すと、ふつうの速さ
            if 'lu' in p: nl['lu'] = p['lu']   # タスク223: ルルの合いの手(文字だけ・声なし)。スタッフの台詞を読み終わったら出す
            if p.get('nk'): yl['nk'] = 1   # タスク184: この番はカンペを出さない(耳学のカードと同じ見た目。1回つまずくとカンペが出る)
            lines.append(nl); lines.append(yl)
        else:
            (n, njp, y, yjp) = p
            lines.append({'n': n, 'jp': njp}); lines.append({'y': y, 'jp': yjp})
    dl[x['id']] = {'who': who_en.en(x['who']), 'story': 1, 'bg': bgfor(x), 'sp': x['sp'], 'hero': 'blue', 'lulu': 'plain', 'nogold': 1,
                   'inter': x.get('inter', []), 'intro': x['intro'], 'lines': lines, 'words': [wd(a, b) for a, b in x['words']]}
    if x.get('win'): dl[x['id']]['win'] = 1; dl[x['id']]['auto'] = x.get('auto', 1)
    if x.get('ev'):   # 割りこみ・ひとこと場面(タスク014)。自動で始まり、単語バトルに入らず、終わると元の流れにもどる
        dl[x['id']]['ev'] = 1; dl[x['id']]['auto'] = 1
        for k in ('lvis', 'nohelp', 'fx', 'pre', 'mr', 'frmus'):   # mr=1: 商人(タスク124)。pre='own': 食事の場面の始まりに、自分の声の放送を流す(タスク048)
            if x.get(k) is not None: dl[x['id']][k] = x[k]
    elif x.get('lvis') is not None or x.get('nohelp'):   # ふつうの5往復でも、ルルがいない始まり(タスク023 doh_city_t3)
        for k in ('lvis', 'nohelp'):
            if x.get(k) is not None: dl[x['id']][k] = x[k]
    if x.get('kind'): dl[x['id']]['kind'] = x['kind']
    if x.get('gst') is not None: dl[x['id']]['gst'] = x['gst']   # 2026-12-22: 成長の段階をこの場面だけ決める(帰りの羽田=後半)
    if x.get('box'): dl[x['id']]['box'] = 1   # タスク176: カラオケボックス。startScene が box.js(__boxStart)へ渡す(会話の台本なし)
    if x.get('shop'): dl[x['id']]['shop'] = 1   # 店番イベント(タスク120): ルルがいない間は、失敗の3回目を客が受ける
    if x.get('reveal'): dl[x['id']]['reveal'] = 1   # タスク085-E: Word Battle を挟まず Meaning!(日本語訳つき答え合わせ)だけ出す(賢者・チケット窓口の5場面)
    if x.get('conv'): dl[x['id']]['conv'] = 1   # 会話に溶かした場面(タスク053): Word Battle と Meaning! を出さない
    if x['id'] in rule1226.RULE: dl[x['id']]['rule'] = rule1226.RULE[x['id']]   # 2026-12-26: 会話の終わりに見せる、その国の決まり1つ(rule1226.js)
    if x.get('freetalk'): dl[x['id']]['freetalk'] = 1   # タスク073: 台本パートのあとに、先生が5分の自由会話に誘う(freetalk.js)
    if x.get('camp78'): dl[x['id']]['camp78'] = x['camp78']   # 合宿デモ(タスク078): カード・単語・短文・ルルの台詞(camp_data.py)
    if x.get('cafe242'): dl[x['id']]['cafe242'] = 1   # タスク242: 英会話カフェ(あいさつのあとメニュー)・その国のカフェ(cafe242.js)
    if x.get('les242'): dl[x['id']]['les242'] = 1
    if x.get('stalk'): dl[x['id']]['stalk'] = 1   # 知らない人との雑談・再訪の任意会話(stalk.js)。寄り道なので日付・お金・進み具合に何も足さない
    if x.get('rv'): dl[x['id']]['rv'] = 1   # タスク242: レッスンの台本(先生の場面の中で cafe242.js が読む。単独では始めない)
    if x.get('school'): dl[x['id']]['school'] = 1   # タスク213: 英語スクールの先生との会話。選択肢は読み上げず、選んだらすぐ先生の一言へ(cards.js sch213)
    if x.get('flow2'): dl[x['id']]['flow2'] = 1   # 新しい会話の流れ(タスク061): おてほんボタンなし・自動おてほん・発音の数値なし・日本語カード・支払いの演出
    if x.get('echo'): dl[x['id']]['echo'] = x['echo']   # タスク116: 賢者の水晶が、プレイヤーの直前の声を残響つきで返す(at=何番目の自分の番のあとか / line=賢者の一言)
    if x.get('keep'): dl[x['id']]['keep'] = x['keep']
    for _k in ('sage1221', 'oath'):   # 2026-12-21: 賢者の広間で読む旅立ちの誓い(sage_decl)。sage1221=冒頭の流れの場面(◀を出さない) / oath=誓いの巻物の見た目
        if x.get(_k): dl[x['id']][_k] = 1   # 秘密イベントの下地(タスク043): この場面を遊び終えたらルルが拾い物をする(画面には出さない)
print('who_en missing (日本語のまま残る札):', who_en.MISSING)
# ---------- 持ち越し(005案B): 相手のセリフの差しかえ。種の場面(save.seen)を遊んでいたときだけ返る ----------
import event_data, window_data, doha_data, shop_data, merchant_data, lost_bag_data
import amb236_data; amb236_data.check()   # タスク236: 場面ごとの環境音(表と作り方)
import pick221_data   # タスク221: チケット選びの比較(公式で確認した数字だけ)
for (sc, ti, seed, nn, njp, yy, yjp) in event_data.VARIANTS + doha_data.VARIANTS + merchant_data.VARIANTS + lost_bag_data.VARIANTS:   # タスク183: 商人(チューリッヒの「You again!」)も持ち越し／タスク182: 荷物ロストの手がかり
    ln = dl[sc]['lines'][2 * ti]
    assert 'n' in ln, (sc, ti)
    v = {'s': seed, 'n': nn, 'jp': njp}
    if yy: v['y'] = window_data.star(yy); v['yjp'] = yjp
    ln.setdefault('vr', []).append(v)
# ---------- 台詞の時間帯バリエーション(タスク117): 挨拶(Good morning/afternoon/evening)を時間帯で出し分ける。ない台詞は現行のまま ----------
# ---------- タスク223: 羽田(日本)とチケット窓口は、スタッフの台詞を日本語に(文字+日本語の声)。英語の挨拶の時間帯バリエーションより前に置きかえる ----------
import ja223
JA223_DONE = ja223.apply(dl)
TOD_ROWS = tod_data.apply(dl)
import fin1222_data; FIN1222 = fin1222_data.apply(dl)   # 2026-12-22夜: 会話の最後の、相手の締めの一言(人物とキングの最後の台詞から。硬い「Got it.」「Understood.」をやめる)
import ack1223_data; ACK1223 = ack1223_data.apply(dl)   # 2026-12-23: ドーハの途中の相づちから硬い4語(Understood./Very well./Noted./Certainly.)を外す。審査官などは残す
J = lambda o: json.dumps(o, ensure_ascii=False)

def place(id, name, snd, x, y, ico, tip, v, **kw):
    p = dict(id=id, name=name, snd=snd, x=x, y=y, ico=ico, tip=tip, v=v); p.update(kw); return p
SAGE = [
 place('sage', '賢者の広間', 'sage', 30, 28, '🧙', ['達人賢者', '旅のはじまりを聞く'], ['sage_1', 'sage_2', 'sage_3'],
       hub=True, hubBg='sage', hubHero='blue', hubEn='Welcome, travelers. What would you like to ask?',
       hubMsg='達人賢者の広間。', menu=[['Why go around the world?', 'sage_1'], ['Tips for travel English', 'sage_3']], tbl=tod_data.HUB_TABLES['sage']),   # タスク180: sage_2(Which ticket should we choose?)は通常の流れから外した。v には残す＝チェックモードの一覧には出る。台本は data.py に残っている
 place('ticket', 'チケット窓口', 'tdesk', 70, 72, '🎫', ['航空券の窓口', '世界一周の窓口で相談して、券をえらぶ'], ['ticket_star'],
       hubMap=1, win=1)]   # 窓口フロー(winStart)へ。088: 券はスターに統一(ticket_ow のデータは2周目用に残し、ここからは行かない)
ARR = [
 place('immig', '入国審査', 'info', 69, 18, '🛂', ['入国審査(Immigration)', 'eTA・目的・滞在日数・ホテル'], ['nbo_immig1', 'nbo_immig2']),
 place('bag', '手荷物受け取り', 'hall', 69, 39, '🧳', ['バゲージクレーム', 'スーツケース・レジ袋'], ['nbo_bag1', 'nbo_bag2']),
 place('sim', 'Safaricomの店', 'info', 69, 65, '📱', ['Safaricom', 'SIMの登録とデータ'], ['nbo_sim1', 'nbo_sim2']),
 place('taxi', 'タクシー乗り場', 'hall', 69, 86, '🚕', ['タクシー乗り場とライドシェア', '市内へ・料金は架空'], ['nbo_taxi1', 'nbo_taxi2']),
# ホテルのロビー(タスク066: 通常版=スタッフの案内の3択 hub。ショータイムを選ぶとプールサイドの歌場面 nbo_song へ。049/060では歌場面そのものだった): 聴くだけの場面。v は空 = 到着の完了条件・場面の数・保存の記録(save.seen)に入らない(任意)。到着の場所を上から順に開く決まりで、タクシーのあとに開く
 place('hsong', 'ホテルのロビー', 'hotel', 27, 46, '🏨', ['Villa Rosa Kempinski', 'スタッフの案内で、ショータイムへ'], [],
       hub=True, hubBg='nlobby', hubHero='blue', hubEn=song_data.LOBBY_HUB['en'], hubEnBy=tod_data.LOBBY_GREET, hubMsg=song_data.LOBBY_HUB['msg'], menu=song_data.LOBBY_HUB['menu'], hubBack=song_data.LOBBY_HUB['back'],
       tbl=tod_data.HUB_TABLES['hsong']),   # タスク117: 場所×時間帯(プール=朝昼 静か/夕夜 ショー、Balcony Bar=夕夜 会話/朝昼 閉まっている)
# ホテルの部屋(タスク051): 到着の夜、部屋で休む場面。hsong と同じホテル。v は空 = 到着の完了条件・場面の数・保存の記録(save.seen)に入らない(任意・休憩)。hsong の次に開く(下の lockedPlace の補正)
]
# タスク241(キング 2026-12-15「部屋はロビーの選択肢の中に入れる」): ホテルの部屋は地図の場所から外し、ロビー(hsong)の選択肢「Our room」から入る。
# 場面 nbo_room(roomRest)は今のまま使うので、場所の定義 hroom は PBY(場所の索引)にだけ残す(地図・タブ・一覧・MODES には出さない)
NROOM = [place('hroom', 'ホテルの部屋', 'hotel', 27, 25, '🛏️', ['Villa Rosa Kempinski', '部屋で休む'], [], rest='nbo_room')]
# ナイロビの滞在(観光。タスク058): サファリ・マサイマーケット。滞在3日の3日目(市場)・4日目(サファリ)。trip.js の ROWS / GROUPS で日に置く。タブは「滞在」。
# どちらも nbo_ の場面で conv=1(053の分かれ目の型)。空港の完了条件(PLACES_AIR)には入らない(世界マップのクリアの印は今までどおり空港の場所だけ)
STAY = [
 place('market', 'マサイマーケット', 'souk', 50, 41, '🧺', ['Maasai Market', '布・かご・お面。値段は架空'], ['nbo_market']),
 place('safari', '国立公園', 'safari', 54, 76, '🦒', ['Nairobi National Park', 'ガイドと動物を見る'], ['nbo_safari'])]
# 英会話カフェ(タスク068・試作): ナイロビの小さな英会話カフェで、先生と短い予行練習。タスク203(キング決定 2026-12-13)で通常プレイの地図にも出る「寄り道」になった(onemap_data.py の branch。チェックモードも同じ見た目)。
# TOUR_IDS・到着/空港の完了条件・旅の骨組み(trip.js)・セーブの進行には入れない(寄り道=行かなくても進行に影響なし・日付も進まない)
EIKAI = [
 place('eikai', '英会話カフェ', 'cafe', 50, 50, '☕', ['英会話カフェ', '先生と、ごあいさつと飲み物の注文'], ['nbo_eikaiwa1'])]
# 合宿(マッチョルル教室)デモ版(タスク078): チェックモード(?check=1)からだけ入る独立場面。TOUR_IDS・到着/空港の完了条件・旅の骨組み(trip.js)・セーブの進行には入れない。
# 入口の仕組み(失敗ポイントが尽きると強制的に発音教室へ=案B第4項)は未決定なので作らない
CAMP = [
 place('camp', '合宿(マッチョルル教室)', 'hall', 50, 50, '💪', ['合宿', 'マッチョルルの教室(デモ)'], ['camp_demo1'])]
AIR = [
 place('java', 'Java House', 'cafe', 71, 39, '☕', ['Java House', 'ラテとケーキ・値段は架空'], ['nbo_java1', 'nbo_java2']),
 place('art', 'Artcaffe', 'cafe', 31, 55, '🥐', ['Artcaffe', 'パンとジュース・値段は架空'], ['nbo_art1', 'nbo_art2'], seq=1),   # 2026-12-15: 2回目は「How was everything today?」で始まるので、1回目(art1)から順に出す
 ]
# キングの決定(2026-12-14): ナイロビの遊ぶ順は チェックイン→保安検査→ラウンジ・免税店。ラウンジと免税店は保安検査の先(制限エリア)なので、空港の日(AIR)から出発(NDEP)の保安検査のあとへ移した。
# x,y はタブ式の古い画面の座標(198 で1枚の地図 onemap_data.py に置きかわった)。ラウンジ・免税店は、出発の画面で空いていた左側に置いた
NDEP = [
 place('qcheckin', 'Qatar Airways', 'info', 69, 39, '🎫', ['Qatar Airways チェックイン', '荷物の重さ・席・搭乗券'], ['nbo_checkin1', 'nbo_checkin2']),
 place('nsec', '保安検査', 'info', 69, 65, '🔍', ['保安検査', '荷物・上着・液体'], ['nbo_sec1', 'nbo_sec2']),
 place('lounge', 'Pride Lounge', 'ahlan', 31, 55, '🛋️', ['Pride Lounge', 'ラウンジの受付と、となりの人'], ['nbo_lounge1', 'nbo_lounge2']),
 place('duty', 'Duty Free', 'cafe', 31, 78, '🛍️', ['免税店', 'コーヒーと紅茶・値段は架空'], ['nbo_duty1', 'nbo_duty2']),
 place('gate', '搭乗ゲート', 'hall', 69, 86, '🚪', ['搭乗ゲート', '搭乗のアナウンス'], ['nbo_gate1', 'nbo_gate2']),
 place('qplane', '機内(Qatar Airways)', 'atop', 62, 18, '✈️', ['機内', '客室乗務員との会話。終わるとドーハへ飛ぶ'], ['nbo_plane1', 'nbo_plane2'])]
# 1日目 羽田から出発(タスク043)。券を買ったあと、ナイロビ到着の前。場面は上から順(seq=1)。tkv = 券ごとの場面(oneworld=Qatar Airways / Star Alliance=Turkish Airlines)。v は両方の券の場面を並べる(進み具合・鍵の数え用)
HDEP = [
 place('hcheckin', 'チェックイン', 'info', 44, 36, '🎫', ['羽田空港 チェックイン', '荷物を預けて、搭乗券をもらう'], ['hnd_checkin_ow', 'hnd_checkin_star'], seq=1,
       tkv={'ow': ['hnd_checkin_ow'], 'star': ['hnd_checkin_star']}),
 place('hsec', '保安検査', 'info', 83, 50, '🔍', ['保安検査', '荷物・上着・液体'], ['hnd_sec'], seq=1),
 place('hexit', '出国審査', 'info', 50, 57, '🛂', ['出国審査', 'パスポートと搭乗券'], ['hnd_exit'], seq=1),
 place('hgate', '出発ゲート', 'hall', 17, 60, '🚪', ['出発ゲート', '夜の静かなゲートで待つ'], ['hnd_gate_ow', 'hnd_gate_star'], seq=1,
       tkv={'ow': ['hnd_gate_ow'], 'star': ['hnd_gate_star']}),
 place('hboard', '搭乗口', 'hall', 40, 82, '🛫', ['搭乗', '搭乗券を見せて、ブリッジへ'], ['hnd_board_ow', 'hnd_board_star'], seq=1,
       tkv={'ow': ['hnd_board_ow'], 'star': ['hnd_board_star']}),
 place('hplane', '機内(深夜便)', 'atop', 79, 80, '✈️', ['機内', '終わるとナイロビへ飛ぶ'], ['hnd_plane_ow', 'hnd_plane_star'], seq=1,
       tkv={'ow': ['hnd_plane_ow'], 'star': ['hnd_plane_star']})]
# 28日目の羽田に戻った場面(タスク059): 持ち主に落とし物を返す。keep.hnd1 のあるセーブだけに出る(trip.js の GCOND)。
# 場所は1つ(hreturn)。v は場面の記録(save.seen)に使うが、TOUR_IDS(「かいわ n / 全部」の数え)には入れない = 出ない人の分母を変えないため
HRET = [
 place('hreturn', '出発ゲート', 'hall', 40, 74, '🚪', ['羽田空港 出発ゲート', 'もどってきた羽田'], ['hnd_return'])]
TOUR_IDS = [i for p in HDEP + ARR + STAY + AIR + NDEP for i in p['v']]
ORDER_GROUPS = {'hnd': [('ticket', SAGE), ('hdep', HDEP)], 'nbo': [('arr', ARR), ('stay', STAY), ('air', AIR), ('ndep', NDEP)]}   # タスク135: 場面の登場順(play_order.py)。羽田の出発(HDEP)は、あとでホノルルの HDEP に上書きされるのでここで控える
HND_DEP = HDEP   # タスク126: 下のホノルル(タスク101)が同じ名前 HDEP を作り直すため、羽田の出発の場所はここで別名にしておく(これがないと tour/ の羽田タブがホノルルの場所になる)
DARR = [
 place('dimmig', '入国審査', 'info', 46, 20, '🛂', ['入国審査(Passport Control)', '滞在日数・次の航空券・ホテル'], ['doh_immig1', 'doh_immig2']),
 place('dbag', '手荷物受け取り', 'hall', 36, 41, '🧳', ['バゲージクレーム', 'ベルト・カート・そっくりなスーツケース'], ['doh_bag1', 'doh_bag2']),
 place('dsim', 'Ooredooの店', 'info', 62, 62, '📱', ['Ooredoo', '旅行者用SIM・値段は架空'], ['doh_sim1', 'doh_sim2']),
 place('dride', 'タクシー・Doha Metro', 'hall', 65, 84, '🚕', ['Karwaタクシーと Doha Metro', 'どちらで街へ行く？'], ['doh_taxi', 'doh_metro'],
       hub=True, hubMap=1, hubBg='dtaxi', hubHero='blue', hubEn='Would you like a taxi, or the metro?', hubMsg='タクシー乗り場と Doha Metro の案内。',
       menu=[['Karwa Taxi', 'doh_taxi'], ['Doha Metro', 'doh_metro']], tbl=tod_data.HUB_TABLES['dride'])]
# ドーハ後半(タスク023・018案A)。出発は「2つの広場＋列車」の八の字、市内は「湾の弧」。seq=1 は場面を上から順に出す
DDEP = [
 place('dcounter', 'カウンター・出国審査', 'info', 56, 29, '🎫', ['出発カウンターと出国審査', '荷物を預けて、出国へ'], ['doh_dep_checkin', 'doh_dep_passport'], seq=1),
 place('dsouth', '南の広場', 'hall', 37, 52, '🧸', ['南の広場', '大きなクマの前で'], ['doh_dep_bear']),
 place('dtrain', '空港の列車', 'info', 29, 73, '🚝', ['空港の中の列車', '南から北の広場へ'], ['doh_dep_train']),
 place('dnorth', '北の広場', 'ahlan', 65, 84, '🌳', ['北の広場', '木のある広場とラウンジの入口'], ['doh_dep_orchard', 'doh_dep_lounge']),
 place('dgate', 'ゲート・機内', 'atop', 74, 62, '✈️', ['ヘルシンキ行きのゲート', '機内の会話が終わると、ドーハを出発'], ['doh_dep_gate', 'doh_dep_plane'],
       hub=True, hubMap=1, hubBg='dgate', hubHero='blue', hubEn='The gate for Helsinki. Where would you like to go?', hubMsg='ヘルシンキ行きのゲート。',
       menu=[['Gate desk', 'doh_dep_gate'], ['Board the plane', 'doh_dep_plane']], tbl=tod_data.HUB_TABLES['dgate'])]
DCITY = [
 place('calley', 'スークの路地', 'souk', 24, 50, '🏮', ['スーク・ワキーフの路地', '夜・道をきく・お茶'], ['doh_city_t2', 'doh_city_t1', 'doh_city_t3'], seq=1),
 place('chotel', 'ホテル', 'hotel', 24, 30, '🏨', ['ホテル(夜)', 'チェックインと夕食の相談'], ['doh_city_h1', 'doh_city_h2'], seq=1),
 place('csouq', 'スークの店', 'souk', 50, 44, '🧺', ['スーク・ワキーフの店', '香辛料・布・みやげ。値段は架空'], ['doh_city_s1', 'doh_city_s2', 'doh_city_s3']),
 place('crest', 'レストラン', 'cafe', 30, 68, '🍽️', ['スークの中のレストラン', '注文・となりの家族・会計'], ['doh_city_r1', 'doh_city_r2', 'doh_city_r3'], seq=1),
 place('cbreak', 'ホテルの食堂', 'hotel', 50, 22, '☕', ['ホテル(朝)', '朝ごはんとチェックアウト'], ['doh_city_h3', 'doh_city_h4'], seq=1),
 place('ccorn', 'コルニーシュ', 'beach', 61, 64, '⛵', ['コルニーシュ(湾ぞいの遊歩道)', '写真・木の舟・学生。値段は架空'], ['doh_city_c1', 'doh_city_c2', 'doh_city_c3'])]
DOH_IDS = [i for p in DARR + DCITY + DDEP for i in p['v']]
ORDER_GROUPS['doh'] = [('arr', DARR), ('city', DCITY), ('dep', DDEP)]

# ロヴァニエミの到着まわり(タスク065): 5場所×2場面。場所は上から順に開く(trip.js の lockedPlace)。到着ロビーだけ実画(art.js の rvnlobby)。
# 場所の説明(tip)・名前は日本語(今までと同じ)。看板・店名・料金は確認できたものだけ(rvn_data.py の冒頭)。
RARR = [
 place('rimmig', '入国審査', 'info', 80, 15, '🛂', ['入国審査', '口数の少ない係官と、パスポート'], ['rvn_immig1', 'rvn_immig2']),
 place('rbag', '手荷物受け取り', 'hall', 43, 15, '🧳', ['バゲージクレーム', '雪の国の荷物とコート'], ['rvn_bag1', 'rvn_bag2']),
 place('rlobby', '到着ロビー', 'hall', 32, 43, '🌌', ['到着ロビー', '床に光の線・北極圏ライン'], ['rvn_lobby1', 'rvn_lobby2']),
 place('rwifi', '案内カウンター', 'info', 64, 36, '📶', ['Rovaniemi Airport Free Wi-Fi', 'ネットにつなぐ'], ['rvn_wifi1', 'rvn_wifi2']),
 place('rbus', 'バス乗り場', 'hall', 80, 57, '🚌', ['バス乗り場', 'サンタクロース村へ・8番かAirport Express'], ['rvn_bus1', 'rvn_bus2'])]
# ロヴァニエミの滞在・夜・出発(タスク072)。座標は到着(RARR)と同じジグザグ(x=24〜28/72, y=14〜84)で、同じ画面の中では重ならない。並びは動線順。
# 村の広場・郵便局だけ実画(art.js の rvillage / rpostoffice)。ほかはコード描画(BGS)。村のカフェの場面は作らない。
RSTAY = [
 place('rvil', '村の広場', 'hall', 83, 19, '🎄', ['サンタクロース村の広場', '北極圏のラインをまたぐ'], ['rvn_village1', 'rvn_village2']),
 place('rpost', '郵便局', 'info', 53, 40, '✉️', ['サンタクロース村の郵便局', 'はがきと特別な消印'], ['rvn_post1', 'rvn_post2']),
 place('rsanta', 'サンタのオフィス', 'hotel', 82, 49, '🎅', ['サンタクロース・オフィス', '毎日会える・入場無料'], ['rvn_santa1', 'rvn_santa2'], seq=1),   # 2026-12-15: 2回目は「Back again?」で始まるので、1回目(santa1)から順に出す
 place('rrein', 'トナカイぞりの道', 'beach', 53, 61, '🦌', ['トナカイにあいにいく', '雪の道とそり'], ['rvn_reindeer1', 'rvn_reindeer2']),
 place('rhotel', 'ホテル', 'hotel', 78, 70, '🌌', ['ホテル(夜)', 'オーロラを待つ。出るとは限らない'], ['rvn_hotel1', 'rvn_hotel2'])]
RDEP = [
 place('rchk', 'チェックイン', 'hall', 80, 15, '🧳', ['チェックイン', '新しい広い出発ホール'], ['rvn_checkin1', 'rvn_checkin2']),
 place('rsec', '保安検査', 'info', 43, 15, '🛃', ['保安検査', 'トレイとコートとベルト'], ['rvn_sec1', 'rvn_sec2']),
 place('rshop', 'ギフトショップ', 'souk', 32, 43, '🎁', ['Napapiirin Lahja', '検査の前にも後にもある'], ['rvn_shop1', 'rvn_shop2']),
 place('rahk', 'Ahkio', 'cafe', 64, 36, '🍲', ['Ahkio Kitchen and Bar', '検査のあと・サーモンスープとトナカイバーガー'], ['rvn_ahkio1', 'rvn_ahkio2']),
 place('rgate', 'ゲート', 'hall', 80, 57, '🛫', ['出発ゲート', '雪の窓の前で'], ['rvn_gate1', 'rvn_gate2'])]
RVN_IDS = [i for p in RARR + RSTAY + RDEP for i in p['v']]
ORDER_GROUPS['rvn'] = [('arr', RARR), ('stay', RSTAY), ('dep', RDEP)]

# アテネ(タスク090 到着・タスク091 街と出発)。到着は3か所(入国審査は2場面を順に=seq)、街は3か所、出発は3か所(順に開く=seq)。
# 背景はどれも実画(art.js の athimm1 ほか。到着=athens-arrival / 街=athens-street・athens-hotel / 出発=athens-departure)。
# ホテル・店の名前は指示書に無いので出さない(PM確認の点)。値段・便の時刻・ゲート番号は台詞にも説明にも出さない。
AARR = [
 place('aimmig', '入国審査', 'info', 80, 52, '🛂', ['入国審査', '窓口に並ぶ・帽子とサングラスをとる・顔と指'], ['ath_immig1', 'ath_immig2'], seq=1),
 place('ataxi', 'タクシー・地下鉄', 'hall', 49, 68, '🚕', ['タクシーか地下鉄か', 'どちらで街へ行く？'], ['ath_taxi1', 'ath_transit1', 'ath_transit2'],
       hub=True, hubMap=1, hubBg='ataxi', hubHero='blue', hubEn='Would you like a taxi, or the metro?', hubMsg='タクシー乗り場と地下鉄の案内。',
       menu=[['Taxi', 'ath_taxi1'], ['Metro', 'ath_transit1']], tbl=tod_data.HUB_TABLES['ataxi'])]   # 2026-12-16: 選べる形に戻した(ドーハの dride と同じ)。選んだ手段の場面だけ流れ、ホテルまでは選んだ乗り物で行く
ACITY = [
 place('acafe', 'タベルナ', 'cafe', 22, 49, '🥙', ['タベルナ(ギリシャの食堂)', 'ギロを注文・持ち帰り。通うたびに別の人'], ['ath_cafe1', 'ath_cafe2', 'ath_cafe3', 'ath_cafe4'], seq=1),   # 2026-12-16 ボリューム増量: 2回目以降は別の店員・となりの家族・会計(1回目は今のまま。必須はどれか1本で終わり)
 place('ashop', 'おみやげ屋', 'souk', 60, 58, '🛍️', ['おみやげ屋', '革のサンダルとマスティハ'], ['ath_shop1']),
 place('ahotel', 'ホテル', 'hotel', 30, 74, '🏨', ['ホテル', 'チェックイン・朝食・チェックアウト'], ['ath_hotel1', 'ath_hotel2', 'ath_hotel3'], seq=1)]   # 2026-12-16 ボリューム増量: 2回目=朝食・3回目=チェックアウト(1回目は今のまま)
ADEP = [
 place('acheck', 'チェックイン', 'info', 82, 51, '🎫', ['チェックイン', '荷物と席・早めに審査へ'], ['ath_checkin1'], seq=1),
 place('adepimm', '保安検査', 'info', 53, 70, '🛃', ['保安検査の列', '出発30分前・優先をたのむ'], ['ath_depimmig1'], seq=1),
 place('agate', '搭乗口', 'hall', 83, 80, '🛫', ['搭乗口', '時刻と搭乗口の変更を確かめる'], ['ath_gate1'], seq=1)]
ATH_IDS = [i for p in AARR + ACITY + ADEP for i in p['v']]
# 2026-12-16 ボリューム増量(+13件): 地図の寄り道(onemap_data の branch)。ATH_IDS(「n / 全部」の数え)・到着/街/出発の完了条件・旅の骨組み(trip.js の GROUPS・REQ210)には入れない。
# 行かなくても進行に影響なし・日付もお金も動かない(trip.js の afterScene が ath_x_ を寄り道として素通しにする)。場面の絵は既存の背景を借りる(足りない背景は報告書に一覧)。
AOPT = [
 place('aacro', 'アクロポリス', 'hall', 25, 67, '🏛️', ['アクロポリスの丘と博物館', '入口・係員・見晴らし台・博物館の受付とカフェ'], ['ath_x_acro_ticket', 'ath_x_acro_guard', 'ath_x_acro_view', 'ath_x_museum_desk', 'ath_x_museum_cafe'], seq=1),
 place('aplaka', 'プラカ', 'hall', 39, 59, '🐈', ['プラカの路地とアナフィオティカ', '道をたずねる旅行者・白い壁の小さな道'], ['ath_x_plaka_walk', 'ath_x_anafi_cat'], seq=1),
 place('alyca', 'リカヴィトス', 'beach', 45, 55, '🌇', ['リカヴィトスの丘', '夕景の街とアクロポリス'], ['ath_x_lyca_sunset']),
 place('amarket', '市場', 'souk', 16, 53, '🫒', ['中央市場と蚤の市', 'オリーブ屋・魚屋・古いランプ'], ['ath_x_market_olive', 'ath_x_market_fish', 'ath_x_mona_flea'], seq=1),
 place('afredo', '通りのカフェ', 'cafe', 46, 62, '🧊', ['通りのカフェ', 'フレド(冷たいコーヒー)'], ['ath_x_coffee_freddo']),
 place('aroof', '屋上', 'hotel', 43, 69, '🌃', ['ホテルの屋上', 'ライトアップされた丘をながめる夜'], ['ath_x_hotel_roof'])]
ORDER_GROUPS['ath'] = [('arr', AARR), ('city', ACITY), ('dep', ADEP)]

# ローマ(タスク094 到着4・街3・出発3)。到着は4か所(入国審査なし=シェンゲン圏内)、街は3か所、出発は3か所(鉄道。順に開く=seq)。
# 背景はどれも実画(art.js の romXXX。到着=rome-arrival / 街=rome-street・rome-hotel / 出発=rome-departure。発車標の中身は別素材)。
# ホテル・店の名前は指示書に無いので出さない(PM確認の点)。運賃・時刻・ホーム番号・商品の値段は台詞にも説明にも出さない。
MARR = [
 place('mbag', '手荷物の窓口', 'hall', 19, 49, '🧳', ['バゲージクレーム', 'ベルトの番号が急に変わる'], ['rom_bag1']),
 place('minfo', '到着ロビー', 'info', 56, 62, '🙅', ['到着ロビー', '客引きを断って、案内所へ'], ['rom_info1']),
 place('mtaxi', 'タクシー・空港電車', 'hall', 55, 84, '🚕', ['タクシーか空港電車か', 'どちらで街へ行く？'], ['rom_taxi1', 'rom_train1', 'rom_metro_validate'],
       hub=True, hubMap=1, hubBg='mtaxi', hubHero='blue', hubEn='Would you like a taxi, or the train?', hubMsg='タクシー乗り場と空港電車の案内。',
       menu=[['Taxi', 'rom_taxi1'], ['Train', 'rom_train1']], tbl=tod_data.HUB_TABLES['mtaxi'])]   # 2026-12-16: 選べる形に戻した(アテネ・バンコクと同じ)
MCITY = [
 place('mcafe', 'ジェラテリア', 'cafe', 44, 38, '🍦', ['ジェラテリアとトラットリア', 'コロッセオの入場券・パスタ・バール。通うたびに別の人'], ['rom_cafe1', 'rom_trat_1', 'rom_trat_neighbor', 'rom_trat_bill', 'rom_bar_standing', 'rom_bar_coperto', 'rom_trevi_gelato'], seq=1),   # 2026-12-16 ボリューム増量: 2回目以降はトラットリア(パスタ)・バール・別のジェラート(1回目は今のまま。必須はどれか1本で終わり)
 place('mshop', 'おみやげ屋', 'souk', 36, 55, '🛍️', ['おみやげ屋', '値段と大きさを聞く・ガイドの客引きを断る'], ['rom_shop1', 'rom_colo_guide'], seq=1),   # 2026-12-16 ボリューム増量: 2回目=コロッセオの前のガイドの客引き
 place('mhotel', 'ホテル', 'hotel', 68, 50, '🏨', ['ホテル', 'チェックイン・朝食・チェックアウト'], ['rom_hotel1', 'rom_hotel_breakfast', 'rom_hotel_checkout'], seq=1)]   # 2026-12-16 ボリューム増量: 2回目=朝食・3回目=チェックアウト(1回目は今のまま)
MDEP = [
 place('mdtick', '切符の窓口', 'info', 40, 36, '🎫', ['テルミニ駅の切符の窓口', 'チューリッヒ行き・ミラノで乗り換え'], ['rom_dep_ticket1'], seq=1),
 place('mdplat', '発車標とホーム', 'hall', 71, 51, '📟', ['発車標とホーム', '発車標の見方・ホームの番号'], ['rom_dep_platform1'], seq=1),
 place('mdtrain', '車内', 'hall', 39, 60, '🚄', ['ミラノ行きの電車の中', '席を探す・荷物・車掌'], ['rom_dep_train1'], seq=1)]
ROM_IDS = [i for p in MARR + MCITY + MDEP for i in p['v']]
# 2026-12-16 ボリューム増量(+9件): 地図の寄り道(onemap_data の branch)。到着/街/出発の完了条件・旅の骨組み(trip.js の GROUPS・REQ210)には入れない。
# 行かなくても進行に影響なし・日付もお金も動かない(trip.js の afterScene が rom_x_ を寄り道として素通しにする)。場面の絵は既存の背景を借りる(足りない背景は報告書に一覧)。
MOPT = [
 place('mforum', '夕日の遺跡', 'hall', 30, 70, '🌇', ['夕方の遺跡', '柱の影に夕日が当たる・夕方の散歩'], ['rom_x_forum_view', 'rom_x_evening_walk'], seq=1),
 place('mmouth', '真実の口', 'hall', 24, 78, '🗿', ['真実の口', '手を入れる小さな勇気'], ['rom_x_mouth_truth']),
 place('munder', '地下の古い場所', 'hall', 58, 78, '🕯️', ['街の下の古い場所', 'ひんやりした地下を歩く'], ['rom_x_underground']),
 place('mtrevi', 'トレヴィの泉', 'hall', 30, 30, '⛲', ['トレヴィの泉', 'コインを肩ごしに投げる'], ['rom_x_trevi_coin', 'rom_x_ev_lulu_coin'], seq=1),
 place('mkey', '鍵穴の扉', 'hall', 22, 40, '🔑', ['丘の上の扉', '小さな鍵穴をのぞく列'], ['rom_x_keyhole']),
 place('mmarket', '地元の市場', 'souk', 14, 48, '🍅', ['屋根つきの市場', 'トマトとチーズ・お昼のサンドイッチ'], ['rom_x_market_testaccio']),
 place('mterrace', '屋上テラス', 'hotel', 80, 60, '🌙', ['ホテルの屋上テラス', '夜のドームをながめる'], ['rom_x_hotel_terrace'])]
ORDER_GROUPS['rom'] = [('arr', MARR), ('city', MCITY), ('dep', MDEP)]
# チューリッヒ(タスク096)。到着4か所・街3か所・出発3か所。到着も出発も鉄道(Zürich HB)なので入国審査・出国審査・搭乗口は無い。
# 背景はどれも実画(art.js の zurarr1 ほか。到着=zurich-arrival / 街=zurich-street・zurich-hotel / 出発=zurich-departure)。発車標の中身は別素材(zurich-board-fra-v1.png)。
# ホテル・店の名前は指示書に無いので出さない(PM確認の点)。値段・ホームの番号・正確な発車時刻は台詞にも説明にも出さない。
ZARR = [
 place('zarr', '中央駅', 'info', 36, 43, '🚉', ['チューリッヒ中央駅', '大ホールで大時計と発車標を見る'], ['zur_arr1']),
 place('zlock', 'コインロッカー', 'hall', 67, 54, '🧳', ['コインロッカー', '大きい荷物を預ける'], ['zur_locker1']),
 place('ztram', 'トラム乗り場', 'hall', 31, 64, '🚋', ['トラム乗り場', '切符の買い方と、ホテルへ行くトラム。通うたびに別の人'], ['zur_tram1', 'zur_tram_ticket', 'zur_tram_lost'], seq=1),
 place('zinfo', '案内所', 'info', 62, 77, 'ℹ️', ['案内所', '明日のホームと駅の出口をたずねる'], ['zur_info1'])]
ZCITY = [
 place('zcafe', 'カフェ', 'cafe', 69, 60, '☕', ['バンホフ通りのカフェ', '高さにびっくり・噴水の水は無料・フォンデュ。通うたびに別の人'], ['zur_cafe1', 'zur_fondue_1', 'zur_fondue_neighbor', 'zur_fondue_bill'], seq=1),
 place('zshop', 'おみやげ屋', 'souk', 47, 66, '🍫', ['おみやげ屋', 'スイスチョコと小さい時計。通うたびに別の店'], ['zur_shop1', 'zur_bahnhofstrasse', 'zur_bahnhofstrasse_choc'], seq=1),
 place('zhotel', 'ホテル', 'hotel', 25, 60, '🏨', ['ホテル', 'チェックインと朝食・チェックアウト'], ['zur_hotel1', 'zur_hotel_breakfast', 'zur_hotel_checkout'], seq=1)]
ZDEP = [
 place('zboard', '発車標', 'info', 67, 59, '📋', ['大きな発車標', 'フランクフルト行きのホームを読む'], ['zur_dep_board1']),
 place('zticket', '切符の窓口', 'info', 32, 59, '🎫', ['切符の窓口', '時刻と席・直通かどうか'], ['zur_dep_ticket1']),
 place('ztrain', 'ホームと車内', 'hall', 48, 80, '🚆', ['ホームと車内', '席を探して、車掌に切符を見せる'], ['zur_dep_train1'])]
# 2026-12-16 チューリッヒ増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は zur_vol_data.py の zur_x_*
ZOPT = [
 place('zlinden', '丘の上の広場', 'hall', 30, 40, '🌳', ['旧市街の丘の上の広場', '川と古い屋根をながめる'], ['zur_x_lindenhof']),
 place('zgross', '塔が2本の教会', 'hall', 50, 30, '⛪', ['川のそばの大きな教会', '塔に上るか、下で見るか'], ['zur_x_grossmunster']),
 place('zfrau', 'シャガールの窓', 'hall', 70, 30, '🪟', ['細い塔の教会', 'シャガールの色の窓'], ['zur_x_fraumunster']),
 place('zalley', '旧市街の路地', 'souk', 20, 52, '🏘️', ['石だたみの細い路地', '角の噴水の水'], ['zur_x_altstadt_alley']),
 place('zlake', '湖', 'cafe', 40, 78, '⛴️', ['湖の船着き場と湖畔のカフェ', '船のデッキ・白鳥のそばでひと休み'], ['zur_x_lake_boat', 'zur_x_lake_swim'], seq=1),
 place('zlindt', 'チョコの博物館', 'souk', 62, 78, '🍫', ['湖ぞいのチョコレートの博物館', 'チョコレートの泉・ルルが夢中'], ['zur_x_lindt_museum', 'zur_x_ev_lulu_choc'], seq=1),
 place('zmarket', '朝の市場', 'souk', 80, 52, '🧀', ['朝の市場のチーズ屋', '山のチーズを量ってもらう'], ['zur_x_market_cheese']),
 place('znight', 'ホテルの廊下', 'hotel', 82, 72, '🌙', ['ホテルの夜の廊下', 'となりの部屋の人と小さなやり取り'], ['zur_x_hotel_night_quiet'])]
ZUR_IDS = [i for p in ZARR + ZCITY + ZDEP for i in p['v']]
ORDER_GROUPS['zur'] = [('arr', ZARR), ('city', ZCITY), ('dep', ZDEP)]
# フランクフルト(タスク097 到着4場面＋街3場面＋出発3場面)。鉄道の旅(到着=チューリッヒからのICE・出発=ブリュッセル乗りかえでロンドンへ)。入国審査の場面は作らない。
# 背景は実画4枚(art.js の frafarr ほか)。到着=frankfurt-arrival-v1(ベーカリー・案内所・トラム乗り場・案内係。出発の発車標の場面も同じ背景) / 街=frankfurt-street-v1・frankfurt-hotel-v1 / 出発=frankfurt-departure-v1。
# ホテル・店の名前は出さない。値段・正確な発車時刻・ホーム番号・トラムの路線番号は台詞にも説明にも出さない。
FARR = [
 place('farr', '中央駅', 'hall', 32, 41, '🚉', ['フランクフルト中央駅', '大きな発車標と時計・ホテルへの行き方'], ['fra_arr1'], seq=1),
 place('fbakery', 'ベーカリー', 'cafe', 59, 49, '🥨', ['駅のベーカリー', 'プレッツェルとコーヒー・持ち帰り。通うたびに別の人'], ['fra_bakery1', 'fra_bakery_2'], seq=1),   # 2026-12-17 ボリューム増量: 2回目=朝の別の店員(1回目は今のまま。必須はどれか1本で終わり)
 place('ftram', 'トラム乗り場', 'info', 63, 71, '🚋', ['トラム乗り場', '市内切符の買い方と、トラムの選び方。通うたびに別の人'], ['fra_tram1', 'fra_tram_ticket', 'fra_tram_lost'], seq=1),   # 2026-12-17 ボリューム増量: 2回目=券売機・3回目=反対方向
 place('finfo', '案内所', 'info', 32, 65, 'ℹ️', ['案内所(Reisezentrum)', 'ロンドン行きの確かめ方・出口の場所'], ['fra_info1'])]
FCITY = [
 place('fcafe', 'カフェ', 'cafe', 20, 55, '🍎', ['レーマー広場のカフェと川の南の酒場', '正義の女神の像・りんごジュース・緑のソース。通うたびに別の人'], ['fra_cafe1', 'fra_sachs_apple', 'fra_sachs_gruene', 'fra_sachs_neighbor', 'fra_sachs_bill'], seq=1),   # 2026-12-17 ボリューム増量: 2回目以降はザクセンハウゼンの酒場(相席・りんごジュース)
 place('fshop', 'おみやげ屋', 'souk', 48, 55, '🏺', ['おみやげ屋と屋根つきの市場', '水差し「ベンペル」・市場の量り売り。通うたびに別の店'], ['fra_shop1', 'fra_kleinmarkt_1', 'fra_kleinmarkt_wurst', 'fra_kleinmarkt_cheese'], seq=1),   # 2026-12-17 ボリューム増量: 2回目以降は市場(クラインマルクトハレ)
 place('fhotel', 'ホテル', 'hotel', 38, 71, '🏨', ['ホテル', 'チェックイン・朝食・チェックアウト'], ['fra_hotel1', 'fra_hotel_breakfast', 'fra_hotel_checkout'], seq=1)]   # 2026-12-17 ボリューム増量: 2回目=朝食・3回目=チェックアウト
FDEP = [
 place('fboard', '発車標', 'hall', 34, 41, '🪧', ['大きな発車標', 'ブリュッセル行きのICEを探す'], ['fra_dep_board1'], seq=1),
 place('fticket', '窓口', 'info', 63, 56, '🎫', ['窓口(Reisezentrum)', '切符の鉄道区間・座席・乗りかえ'], ['fra_dep_ticket1'], seq=1),
 place('ftrain', 'ホームと車内', 'hall', 34, 65, '🚆', ['ホームと車内', '席を探す・荷物・車掌に切符を見せる'], ['fra_dep_train1'], seq=1)]
# 2026-12-17 フランクフルト増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は fra_vol_data.py の fra_x_*
FOPT = [
 place('froemer', '広場', 'hall', 30, 40, '🏛️', ['段々の屋根の3つの家', '市役所の話・ソーセージの屋台'], ['fra_x_roemer_square', 'fra_x_ev_lulu_wurst'], seq=1),
 place('fsteg', '鉄の橋', 'hall', 50, 30, '🔒', ['川にかかる歩く人の橋', '手すりの鍵と、高いビルの景色'], ['fra_x_eisernersteg']),
 place('fgoethe', 'ゲーテの家', 'hall', 70, 30, '📖', ['作家が生まれた家', '台所・食堂・音楽の部屋'], ['fra_x_goethe_house']),
 place('fmuseum', '博物館', 'hall', 20, 52, '🖼️', ['川ぞいに並ぶ博物館', '1か所か、2日の券か'], ['fra_x_museum_embankment']),
 place('ftower', '展望台', 'hall', 62, 78, '🏙️', ['高いビルの展望台', '切符売り場・上からのながめ'], ['fra_x_main_tower_ticket', 'fra_x_main_tower_deck'], seq=1),
 place('fnight', 'ホテルの部屋', 'hotel', 82, 72, '🌙', ['ホテルの部屋の夜', '窓の向こうの高いビルの明かり'], ['fra_x_hotel_night_skyline'])]
FRA_IDS = [i for p in FARR + FCITY + FDEP for i in p['v']]
ORDER_GROUPS['fra'] = [('arr', FARR), ('city', FCITY), ('dep', FDEP)]
# ホノルル(タスク101 到着4場面＋街3場面＋出発3場面)。到着=ニューヨークからの国内線(入国審査なし・中心は農産物申告書)。出発=シドニー行き国際線(米国の出国審査なし)。
# 背景は実画4枚(art.js の hon〜)。場所の id は羽田(hboard・hgate など)とぶつからないよう hn〜 にする。店名・ホテル名・航空会社名・便名は出さない。値段・番号・時刻の数字は台詞にも説明にも出さない。
HARR = [
 place('hnform', '農業検査', 'hall', 64, 19, '📝', ['農業検査のカウンター', '申告書と、果物・植物のチェック'], ['hnl_form1'], seq=1),
 place('hnbag', '荷物受取', 'hall', 21, 27, '🧳', ['荷物受取エリア', 'ベルトと、荷物が出てこないとき'], ['hnl_bag1']),
 place('hnlei', 'レイスタンド', 'cafe', 50, 40, '🌺', ['レイスタンド', '生花のレイを買う'], ['hnl_lei1']),
 place('hntrolley', 'バス乗り場', 'info', 83, 43, '🚌', ['乗り場', 'バスとシャトルでワイキキへ'], ['hnl_trolley1'])]
HCITY = [
 place('hncafe', 'シェイブアイス', 'cafe', 30, 40, '🍧', ['シェイブアイスの店', 'ダイヤモンドヘッドの予約・レインボー'], ['hnl_cafe1', 'hnl_malasada', 'hnl_poke'], seq=1),   # 2026-12-18 増量: 2回目はマラサダ・3回目はポケ
 place('hnshop', 'おみやげ屋', 'souk', 72, 40, '🎁', ['おみやげ屋', 'マカダミアナッツと小さいウクレレ'], ['hnl_shop1', 'hnl_super_snorkel', 'hnl_super_breakfast'], seq=1),   # 2026-12-18 増量: 2回目はスーパーで足ひれとマスク・3回目は浜辺の朝ごはん(朝だけ)
 place('hnhotel', 'ホテル', 'hotel', 52, 58, '🏨', ['ホテル', 'チェックインとラナイ'], ['hnl_hotel1', 'hnl_hotel_parking', 'hnl_hotel_checkout'], seq=1)]   # 2026-12-18 増量: 2回目はレンタカーで戻る・3回目はチェックアウト
HDEP = [
 place('hnboard', '出発案内', 'hall', 21, 27, '📋', ['大きな案内板', 'オークランド行きのゲートを探す'], ['hnl_dep_board1'], seq=1),
 place('hnticket', 'チェックイン', 'info', 50, 40, '🎫', ['チェックイン・カウンター', '世界一周航空券と、預ける荷物'], ['hnl_dep_ticket1'], seq=1),
 place('hngate', '保安検査', 'hall', 83, 43, '🛃', ['保安検査(TSA)', '靴・パソコン・ポケット'], ['hnl_dep_gate1'], seq=1)]
# 崖のトランポリン(タスク205・キング決定 2026-12-13): ホノルルの海辺の寄り道ミニゲーム(tour-src/cliff.js)。場面(台本)ではない: v は空・cliff=1。
# TOUR_IDS・到着/街/出発の完了条件・旅の骨組み(trip.js)・セーブの進行には入れない(行かなくても進行に影響なし・日付もお金も動かない)。地図には寄り道(branch)として出る
HCLIFF = [
 place('hncliff', '崖のトランポリン', 'hon', 80, 62, '🪂', ['崖の上のトランポリン', 'ルルと、ジャンプ'], [], cliff=1)]
# 2026-12-18 ホノルル増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は hnl_vol_data.py の hnl_x_*
HXOPT = [
 place('hnrental', 'レンタカー', 'info', 82, 60, '🚗', ['空港のレンタカーの建物', '第2ターミナルの向かい・返すときの看板'], ['hnl_x_arr_rental']),
 place('hnbeach', '東の浜辺', 'hall', 30, 30, '🏖️', ['レンタカーで行く東側の浜辺', 'のんびり・シュノーケル・外のシャワー'], ['hnl_x_beach_relax', 'hnl_x_snorkel', 'hnl_x_shower'], seq=1),
 place('hnwaikiki', 'ワイキキの浜辺', 'hall', 50, 30, '🌅', ['ワイキキの浜辺', '朝ごはん・夕日・フラ・デュークの像'], ['hnl_x_beach_breakfast', 'hnl_x_sunset', 'hnl_x_hula', 'hnl_x_duke'], seq=1),
 place('hndiamond', 'ダイヤモンドヘッド', 'hall', 70, 30, '⛰️', ['ダイヤモンドヘッドとハナウマ湾', '頂上への階段・サンゴの湾(全員がビデオを見る)'], ['hnl_x_diamond', 'hnl_x_hanauma'], seq=1),
 place('hnpearl', '真珠湾', 'info', 45, 52, '⚓', ['真珠湾の記念館', '静かに・カバンの決まり'], ['hnl_x_pearl']),
 place('hnreturn', 'レンタカー返却所', 'info', 82, 72, '🚙', ['空港へ向かう道', '返す場所が見つからない！'], ['hnl_x_dep_rental_return'])]
HON_IDS = [i for p in HARR + HCITY + HDEP for i in p['v']]
ORDER_GROUPS['hon'] = [('arr', HARR), ('city', HCITY), ('dep', HDEP)]
# シドニー(タスク102 到着4場面＋街3場面＋出発3場面)。到着は入国(SmartGate→ゲートと窓口)→検疫→空港の駅。出発は保安→出国の順(実際のT1国際線の並びに合わせた)。
# 背景は実画4枚(art.js の sydimm1 ほか)。ホテル・店の名前は出さない。値段・時刻・搭乗口の番号は台詞にも説明にも出さない。出発案内板の中身は別素材(sydney-board-sin-strip.png)。探知犬は別素材 sydney-dog-strip.png(タスク129で sydquar に組み込み済み。場面は係員との会話だけでも成立)。
SARR = [
 place('simmig1', 'SmartGate', 'info', 72, 53, '🛂', ['SmartGate', 'キオスクでパスポートを読み取り、チケットでゲートへ'], ['syd_immig1'], seq=1),
 place('simmig2', 'ゲートと窓口', 'info', 63, 76, '🚪', ['ゲートと窓口', 'ゲートが開かないとき・入国の質問'], ['syd_immig2']),
 place('squar', '検疫', 'hall', 24, 83, '🧳', ['検疫の申告', '食べ物は全部ことばで伝える'], ['syd_quarantine1']),
 place('strain', '空港の駅', 'info', 29, 60, '🚆', ['空港の駅', '街への電車・カードでタッチ'], ['syd_train1'])]
SCITY = [
 place('scafe', 'カフェ', 'cafe', 74, 56, '☕', ['港のカフェ', 'フェリーの乗り方・フラット・ホワイト'], ['syd_cafe1', 'syd_cafe_coffee', 'syd_cafe_pie'], seq=1),   # 2026-12-18 増量: 2回目はコーヒーの呼び名(朝だけ)・3回目はミートパイ(昼だけ)
 place('sshop', 'おみやげ屋', 'souk', 52, 63, '🐨', ['おみやげ屋', 'コアラとカンガルーのぬいぐるみ'], ['syd_shop1', 'syd_shop_hat', 'syd_shop_post'], seq=1),   # 2026-12-18 増量: 2回目はつばの広い帽子と日焼け止め・3回目は絵はがきと切手
 place('shotel', 'ホテル', 'hotel', 29, 57, '🏨', ['ホテル', 'チェックインと部屋えらび'], ['syd_hotel1', 'syd_hotel_breakfast', 'syd_hotel_checkout'], seq=1)]   # 2026-12-18 増量: 2回目は部屋の朝食(朝だけ)・3回目はチェックアウト(朝と昼)
SDEP = [
 place('scheck', 'チェックイン', 'info', 33, 59, '🎫', ['チェックイン', '荷物と席・シンガポール行き'], ['syd_dep_checkin1'], seq=1),
 place('sexit', '保安と出国', 'info', 25, 80, '🛂', ['保安検査と出国の確認', 'トレイ・液体・パスポート'], ['syd_dep_exit1'], seq=1),
 place('sgate', '搭乗口', 'hall', 62, 75, '🛫', ['出発案内板と搭乗口', 'シンガポール行きの行を探す'], ['syd_dep_gate1'], seq=1)]
# 2026-12-18 シドニー増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は syd_vol_data.py の syd_x_*
SXOPT = [
 place('slounge', '到着ラウンジ', 'info', 82, 60, '🚿', ['到着ロビーのラウンジ', '長い飛行のあとのシャワー'], ['syd_x_arr_lounge']),
 place('sharbour', 'オペラハウスと港', 'hall', 30, 30, '🎭', ['オペラハウスと港', '桟橋のタッチ・英語のツアー・岬の写真・マンリーへのフェリー・夜の帆'], ['syd_x_wharf_tap', 'syd_x_opera_tour', 'syd_x_chair', 'syd_x_manly', 'syd_x_opera_night'], seq=1),
 place('sbridge', 'ハーバーブリッジ', 'hall', 50, 30, '🌉', ['ハーバーブリッジとザ・ロックス', '橋を歩いて渡る・ザ・ロックスの市場・天文台の丘の星'], ['syd_x_bridgewalk', 'syd_x_market', 'syd_x_observatory'], seq=1),
 place('sbondi', 'ボンダイ', 'hall', 70, 30, '🏄', ['ボンダイの浜辺', '赤と黄色の旗・海ぞいの道・フィッシュ・アンド・チップス'], ['syd_x_flags', 'syd_x_coastwalk', 'syd_x_chips'], seq=1),
 place('strs', '払い戻しの窓口', 'info', 82, 72, '🧾', ['出国のあとの払い戻しの窓口', '品物・レシート・アプリのコード'], ['syd_x_dep_trs'])]
SYD_IDS = [i for p in SARR + SCITY + SDEP for i in p['v']]
ORDER_GROUPS['syd'] = [('arr', SARR), ('city', SCITY), ('dep', SDEP)]
# シンガポール(タスク103 到着4場面＋街3場面＋出発3場面)。到着は飛行機(チャンギ)。SG Arrival Card→自動ゲート→税関→空港の駅(MRT)。出発はバンコク行き(保安検査は搭乗口)。
# 背景は実画4枚(art.js の sin〜)。到着=singapore-arrival-v1・街=singapore-street-v1(マリーナベイ。ホーカーも同じ背景) / singapore-hotel-v2(Mandarin Oriental, Singapore)・出発=singapore-departure-v1(案内板は別素材 singapore-board-bkk-strip.png)。
# 場所の id は他の都市(シドニーの sgate など)とぶつからないよう sg〜(sgimm1 ほか)にする。店名・航空会社名・便名・ターミナル名は出さない。値段・罰金・時刻・搭乗口の番号は台詞にも説明にも出さない。
SGARR = [
 place('sgimm1', '入国審査場', 'info', 24, 16, '📱', ['SG Arrival Card', 'カードを出さずに来てしまったとき'], ['sin_immig1'], seq=1),
 place('sgimm2', '自動ゲートの列', 'info', 72, 30, '🚪', ['自動ゲートの列', 'All Passports の列でいいか聞く'], ['sin_immig2']),
 place('sgcust', '税関', 'hall', 28, 56, '🛃', ['税関の検査台', '電子タバコとガムのこと。正直に答える'], ['sin_customs1']),
 place('sgmrt', '空港の駅', 'info', 72, 78, '🚆', ['空港の駅(MRT)', '市内への電車と、交通カード'], ['sin_mrt1', 'sin_arr_tickets'], seq=1)]   # 2026-12-19 増量: 2回目は到着ロビーの旅行カウンター(到着の再訪)
SGCITY = [
 place('sghawk', 'ホーカーセンター', 'cafe', 24, 18, '🍗', ['ホーカーセンター', 'チキンライスを頼む'], ['sin_hawker1', 'sin_hawker_laksa', 'sin_hawker_kopi', 'sin_hawker_tray'], seq=1),   # 2026-12-19 増量: 2回目はラクサ・3回目はコピとカヤトースト(朝だけ)・4回目は席取りとトレーの返却
 place('sgstreet', 'マリーナベイ', 'souk', 72, 46, '📸', ['マリーナベイの遊歩道', 'マーライオンの前で写真を頼む'], ['sin_street1', 'sin_bay_pose', 'sin_bay_night'], seq=1),   # 2026-12-19 増量: 2回目はマーライオンで決めポーズ(朝昼夕)・3回目は夜景(夕方と夜)
 place('sghotel', 'ホテル', 'hotel', 28, 76, '🏨', ['ホテルのフロント', 'チェックインと、明日の朝食'], ['sin_hotel1', 'sin_hotel_rooms', 'sin_hotel_fridge', 'sin_hotel_checkout'], seq=1),   # 2026-12-19 増量: 2回目は部屋を3つ見て選ぶ・3回目は無料の冷蔵庫・4回目はチェックアウト(朝と昼)
 place('sgktv', 'カラオケ', 'hall', 72, 78, '🎤', ['カラオケの受付', '部屋を頼んで、ルルと歌う'], ['sin_ktv1'])]
# タスク178: カラオケの入口は受付(sgktv / sin_ktv1)ひとつだけ。タスク176 の部屋 sin_box1 は、地図のスポットを持たず、受付の会話が終わったあとにだけ進む先(finishScene → startVid)。
# 旧プレイヤー(タスク132 の ktv.js)は撤去した。sin_box1 は SGCITY に入れない(地図・チェックモードの場所・SIN_IDS・保存・進行・日に入らない)。登場順(play_order)にだけ、受付のすぐ後ろに置く
SGROOM = [dict(id='sgktv_room', v=['sin_box1'])]
SGDEP = [
 place('sgcheck', 'チェックイン', 'info', 24, 16, '🎫', ['チェックイン・カウンター', '世界一周航空券と、預ける荷物'], ['sin_dep_checkin1'], seq=1),
 place('sgboard', '出発案内', 'hall', 72, 46, '📋', ['出発案内板', 'バンコク行きのゲートを探す'], ['sin_dep_board1'], seq=1),
 place('sggate', '搭乗口の保安検査', 'info', 28, 78, '🛃', ['搭乗口の保安検査', 'パソコン・水筒・ポケット'], ['sin_dep_gate1'], seq=1)]
# 2026-12-19 シンガポール増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は sin_vol_data.py の sin_x_*
SGXOPT = [
 place('sggarden', '巨大な木', 'hall', 30, 30, '🌳', ['ガーデンズ・バイ・ザ・ベイ', '巨大な木・霧のドーム・光と音楽のショー'], ['sin_x_supertree', 'sin_x_cloud', 'sin_x_rhapsody'], seq=1),
 place('sgsentosa', 'セントーサ', 'hall', 50, 30, '🚡', ['セントーサ島', 'ロープウェイで渡る・ゴンドラの中・浜辺のシャトル'], ['sin_x_cable_ticket', 'sin_x_cable_ride', 'sin_x_sentosa_beach'], seq=1),
 place('sgkatong', 'カトン', 'hall', 70, 30, '🏘️', ['カトンの色とりどりの家', 'MRTで行く・家の写真・スプーンで食べるラクサ'], ['sin_x_mrt_ride', 'sin_x_katong'], seq=1),
 place('sgjewel', '蝶と滝', 'info', 82, 72, '💧', ['空港の蝶の庭と、ジュエルの滝', '出発の前に、花と蝶、そして滝を見に行く'], ['sin_x_dep_butterfly', 'sin_x_dep_jewel'], seq=1)]   # 滝は出発の締め(2回目)
SIN_IDS = [i for p in SGARR + SGCITY + SGDEP for i in p['v']]   # sin_box1 は場所に入っていないので、「かいわ n / N」の数・保存の記録に入らない(タスク176・178)
ORDER_GROUPS['sin'] = [('arr', SGARR), ('city', SGCITY + SGROOM), ('dep', SGDEP)]   # 登場順だけ: 受付(sin_ktv1)のすぐ後ろに部屋(sin_box1)
# ニューヨーク(タスク100 到着4場面＋街3場面＋出発3場面)。到着は飛行機(JFK)で米国の入国審査(CBP)あり。出発はホノルル行きの国内線(出国審査なし)。
# 背景は実画4枚(art.js の nyc〜)。到着=newyork-arrival-v1(入国審査ホール)・街=newyork-street-v1(タイムズスクエア。タクシー乗り場もこの背景) / newyork-hotel-v1・出発=newyork-departure-v1(案内板の中身は別素材 newyork-board-hnl-strip.png)。
# 場所の id は他の都市とぶつからないよう ny〜 にする。店名・ホテル名・航空会社名・便名・ターミナル名は出さない。運賃・タクシー定額・チップの割合・値段・時刻・番号は台詞にも説明にも出さない。
NYARR = [
 place('nyimmig', '入国審査', 'info', 24, 16, '🛂', ['入国審査(Passport Control)', '目的と期間を答え、指紋と顔写真をとる'], ['nyc_immig1'], seq=1),
 place('nybag', '荷物受取', 'hall', 72, 32, '🧳', ['荷物受取エリア', 'ベルトと、荷物が出てこないとき'], ['nyc_bag1']),
 place('nycust', '税関', 'info', 28, 56, '🛃', ['税関の出口', '申告と、日本のお菓子'], ['nyc_customs1']),
 place('nytaxi', 'タクシー乗り場', 'info', 72, 78, '🚕', ['タクシー乗り場', '黄色いタクシーと、定額かどうか。2回目は車内'], ['nyc_taxi1', 'nyc_taxi_ride'], seq=1)]   # 2026-12-18 ボリューム増量: 2回目=タクシーの車内(差替)
NYCITY = [
 place('nycafe', 'デリ', 'cafe', 24, 18, '🥪', ['デリと街の食べ物', 'ショーの当日券とパストラミ・ベーグル・1切れのピザ。通うたびに別の店'], ['nyc_cafe1', 'nyc_bagel', 'nyc_pizza'], seq=1),   # 2026-12-18 ボリューム増量: 2回目以降はベーグル屋・ピザ屋(差替)
 place('nyshop', 'おみやげ屋', 'souk', 72, 46, '🗽', ['おみやげ屋', '小さい自由の女神とマグネット'], ['nyc_shop1']),
 place('nyhotel', 'ホテル', 'hotel', 28, 76, '🏨', ['ホテル', 'チェックイン・ロビー・朝食・チェックアウト'], ['nyc_hotel1', 'nyc_hotel_edison', 'nyc_hotel_breakfast', 'nyc_hotel_checkout'], seq=1)]   # 2026-12-18 ボリューム増量: 2回目=ホテル・エジソンのロビー・3回目=朝食(朝だけ)・4回目=チェックアウト
NYDEP = [
 place('nyboard', '出発案内', 'hall', 24, 16, '📋', ['大きな出発案内板', 'ホノルル行きのゲートを探す'], ['nyc_dep_board1'], seq=1),
 place('nyticket', 'チェックイン', 'info', 72, 46, '🎫', ['チェックイン・カウンター', '世界一周航空券と、預ける荷物'], ['nyc_dep_ticket1'], seq=1),
 place('nygate', '保安検査', 'hall', 28, 78, '🛃', ['保安検査(TSA)', '靴・パソコン・ボトル'], ['nyc_dep_gate1'], seq=1)]
# 2026-12-18 ニューヨーク増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は nyc_vol_data.py の nyc_x_*
# 自由の女神(nyliberty)は▶で選ぶ(キングの依頼「船で近くまで行くか、上陸するか選べる形」。アテネの ataxi と同じ仕組み)
NYXOPT = [
 place('nybway', '劇場', 'hall', 30, 30, '🎭', ['ブロードウェイの劇場', '「アラジン」の抽選・当たった券の受け取り'], ['nyc_x_aladdin_lottery', 'nyc_x_aladdin_win'], seq=1),
 place('nygospel', '教会', 'hall', 50, 30, '🎶', ['ハーレムの教会', 'ゴスペルの聖歌隊'], ['nyc_x_gospel']),
 place('nylib', '図書館', 'info', 70, 30, '🦁', ['五番街の図書館', 'ライオン像・本物のくまのプーさん'], ['nyc_x_library_lions', 'nyc_x_library_pooh'], seq=1),
 place('nyliberty', '自由の女神', 'hall', 20, 52, '🗽', ['自由の女神', '船で近くを通る？島に上陸する？'], ['nyc_x_liberty_ferry', 'nyc_x_liberty_island'],
       hub=True, hubMap=1, hubBg='nyliberty', hubHero='blue', hubEn='Sail past the statue, or land on the island?', hubMsg='自由の女神への行き方。',
       menu=[['Sail past the statue', 'nyc_x_liberty_ferry'], ['Land on the island', 'nyc_x_liberty_island']], tbl=tod_data.HUB_TABLES['nyliberty']),
 place('nybridge', '橋と夜景', 'hall', 40, 72, '🌉', ['ブルックリン橋', '橋を歩く・対岸からの夜景(夕方と夜)'], ['nyc_x_brooklyn_bridge', 'nyc_x_night_skyline'], seq=1),
 place('nypark', '公園', 'hall', 62, 78, '🌳', ['セントラルパーク', '橋と噴水、どちらへ行く？'], ['nyc_x_central_park']),
 place('nygct', '駅の回廊', 'info', 86, 45, '🤫', ['グランド・セントラル駅', '角でささやくと、反対の角で聞こえる'], ['nyc_x_whisper']),
 place('nyarrinfo', '案内所', 'info', 82, 60, '💁', ['JFK空港の到着ロビー', '声をかけられたら・公式のタクシー乗り場'], ['nyc_x_arr_welcome']),
 place('nydepgrp', '搭乗口', 'info', 82, 72, '🎟️', ['JFK空港の搭乗口', '搭乗はグループ順'], ['nyc_x_dep_group'])]
# 2026-12-18 スケート場(ウォルマン・リンク・セントラルパーク)の寄り道ミニゲーム(キング指定。tour-src/skate.js)。場面(台本)ではない: v は空・skate=1。
# TOUR_IDS・到着/街/出発の完了条件・旅の骨組み(trip.js)・セーブの進行には入れない(行かなくても進行に影響なし・日付もお金も動かない)。ホノルルの崖(HCLIFF)と同じ作り。
NYSKATE = [
 place('nyskate', 'スケート場', 'nyc', 50, 40, '⛸️', ['セントラルパークのスケート場', 'ルルと、リンクをひとまわり'], [], skate=1)]
NYC_IDS = [i for p in NYARR + NYCITY + NYDEP for i in p['v']]
ORDER_GROUPS['nyc'] = [('arr', NYARR), ('city', NYCITY), ('dep', NYDEP)]

# リスボン(タスク099 到着4場面＋街3場面＋出発3場面)。飛行機の旅(到着=ロンドンから・出発=ニューヨークへ)。ロンドンはシェンゲン圏外なので、到着は入国審査(EES)がある。
# 到着は3か所(入国審査は2場面を順に=seq。そのあと荷物・地下鉄)、街は3か所、出発は3か所(チェックイン→出国審査→搭乗口。順に開く=seq)。
# 背景は実画4枚(art.js の lis〜。到着=lisbon-arrival-v1 / 街=lisbon-street-v1・lisbon-hotel-v1 / 出発=lisbon-departure-v1)。
# ホテル・店・航空会社の名前は出さない。運賃・値段・便名・時刻・待ち時間の分数は台詞にも説明にも出さない。
LARR = [
 place('limmig', '入国審査', 'info', 24, 16, '🛂', ['入国審査(EES)', '登録の機械で顔と指・そのあと窓口'], ['lis_immig1', 'lis_immig2'], seq=1),
 place('lbag', '荷物受取', 'hall', 72, 46, '🧳', ['荷物受取エリア', '似たスーツケースを札で確かめる'], ['lis_bag1']),
 place('lmetro', '地下鉄', 'info', 28, 78, '🚇', ['空港の地下鉄の駅', 'カードの買い方とチャージ。通うたびに別の人'], ['lis_metro1', 'lis_metro_card'], seq=1)]   # 2026-12-17 ボリューム増量: 2回目=カードは1人1枚
LCITY = [
 place('lcafe', 'カフェ', 'cafe', 24, 18, '🥐', ['坂道のカフェと街の食べ物', '路面電車の乗り方・菓子店のナタ・焼きイワシ・川ぞいの市場。通うたびに別の店'], ['lis_cafe1', 'lis_nata', 'lis_sardines', 'lis_market'], seq=1),   # 2026-12-17 ボリューム増量: 2回目以降は菓子店・焼きイワシ・市場の食堂
 place('lshop', 'おみやげ屋', 'souk', 72, 46, '🛍️', ['おみやげ屋と缶詰の店', 'コルク製品とアズレージョ・魚の缶詰。通うたびに別の店'], ['lis_shop1', 'lis_tinned_fish'], seq=1),   # 2026-12-17 ボリューム増量: 2回目=魚の缶詰
 place('lhotel', 'ホテル', 'hotel', 28, 76, '🏨', ['ホテル', 'チェックイン・朝食・チェックアウト'], ['lis_hotel1', 'lis_hotel_breakfast', 'lis_hotel_checkout'], seq=1)]   # 2026-12-17 ボリューム増量: 2回目=朝食(朝だけ)・3回目=チェックアウト
LDEP = [
 place('lcheck', 'チェックイン', 'info', 24, 16, '🎫', ['チェックイン', '切符・荷物・出国審査の場所'], ['lis_dep_checkin1'], seq=1),
 place('ldepexit', '出国審査', 'info', 72, 46, '🛂', ['出国審査', 'パスポートを見せる・列の長さ'], ['lis_dep_exit1'], seq=1),
 place('lgate', '搭乗口', 'hall', 28, 78, '🛫', ['搭乗口', 'バスで飛行機まで'], ['lis_dep_gate1'], seq=1)]
# 2026-12-17 リスボン増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は lis_vol_data.py の lis_x_*
LXOPT = [
 place('ltram', '路面電車', 'info', 30, 30, '🚋', ['黄色い古い路面電車', '運転手から切符・古い坂道をのぼる'], ['lis_x_tram_ticket', 'lis_x_tram_ride'], seq=1),
 place('lview', '展望台とお城', 'hall', 50, 30, '🌅', ['展望台とお城', 'タイルと川の景色・お城のクジャク'], ['lis_x_view_luzia', 'lis_x_castle_peacock'], seq=1),
 place('lfado', 'ファド', 'hall', 70, 30, '🎸', ['アルファマのファド', '博物館・ファドの店(夕方と夜)'], ['lis_x_fado_museum', 'lis_x_fado_house'], seq=1),
 place('lhill', '坂道', 'hall', 20, 52, '⛰️', ['石の坂道', 'のぼっても、のぼっても'], ['lis_x_ev_lulu_hill']),
 place('lbelem', 'ベレン', 'cafe', 40, 72, '🗼', ['ベレン', '元祖のナタ・塔と修道院'], ['lis_x_belem_nata', 'lis_x_belem_tower'], seq=1),
 place('lriver', '川と橋', 'hall', 62, 78, '🌉', ['テージョ川', '赤い橋と像・オレンジ色の渡し船'], ['lis_x_river_bridge', 'lis_x_river_ferry'], seq=1),
 place('larrinfo', '観光案内所', 'info', 86, 45, '💁', ['空港の到着ロビー', '街の地図と路面電車のコツ'], ['lis_x_arr_info']),
 place('ltaxfree', '免税の窓口', 'info', 82, 72, '🧾', ['空港の出発ホール', 'チェックインのあと・保安検査のあと'], ['lis_x_dep_taxfree'])]
LIS_IDS = [i for p in LARR + LCITY + LDEP for i in p['v']]
ORDER_GROUPS['lis'] = [('arr', LARR), ('city', LCITY), ('dep', LDEP)]
# ロンドン(タスク098 到着4・街3・出発3)。到着はユーロスターでセントパンクラス駅(入国審査はブリュッセルで済み=場面なし)、街は3か所、出発は飛行機(ヒースロー第2ターミナル→リスボン。順に開く=seq)。
# 背景はどれも実画(art.js の lonXXX。到着=london-arrival / 街=london-street・london-hotel / 出発=london-departure。出発案内の中身は別素材)。
# ホテル・店の名前は指示書に無いので出さない(PM確認の点)。運賃・時刻・ゲート番号・商品の値段は台詞にも説明にも出さない。
LNARR = [
 place('uarr', 'セントパンクラス駅', 'hall', 24, 16, '🚆', ['セントパンクラス駅', 'ユーロスターを降りて・大きな時計と案内表示'], ['lon_arr1']),
 place('utube', '地下鉄の乗り場', 'info', 72, 36, '🚇', ['地下鉄の入口', 'カードをタッチして乗る。通うたびに別の人'], ['lon_tube1', 'lon_tube_lost'], seq=1),   # 2026-12-17 ボリューム増量: 2回目=反対方向のホーム
 place('uinfo', '案内所', 'info', 28, 58, '💁', ['駅の案内所', '明日のヒースロー行き・出口とタクシー乗り場。通うたびに別の人'], ['lon_info1', 'lon_info_rain'], seq=1),   # 2026-12-17 ボリューム増量: 2回目=急な雨とかさ
 place('ubag', '荷物預かり', 'hall', 72, 80, '🧳', ['荷物預かり(Left Luggage)', '大きい荷物を預ける'], ['lon_luggage1'])]
LNCITY = [
 place('ucafe', 'カフェ', 'cafe', 24, 18, '🤹', ['コヴェント・ガーデンのカフェと街の食べ物', '大道芸・フィッシュ＆チップス・パブ・夜のケバブ。通うたびに別の店'], ['lon_cafe1', 'lon_fish_chips', 'lon_pub_order', 'lon_kebab'], seq=1),   # 2026-12-17 ボリューム増量: 2回目以降はフィッシュ＆チップス・パブ・夜のケバブ
 place('ushop', 'おみやげ屋', 'souk', 72, 46, '🛍️', ['おみやげ屋と古い市場', '小さなビッグ・ベン・市場のチーズ・屋根つきの市場。通うたびに別の店'], ['lon_shop1', 'lon_borough_cheese', 'lon_leadenhall'], seq=1),   # 2026-12-17 ボリューム増量: 2回目=バラ・マーケット・3回目=レドンホール・マーケット
 place('uhotel', 'ホテル', 'hotel', 28, 76, '🏨', ['ホテル', 'チェックイン・朝食・チェックアウト'], ['lon_hotel1', 'lon_hotel_breakfast', 'lon_hotel_checkout'], seq=1)]   # 2026-12-17 ボリューム増量: 2回目=朝食・3回目=チェックアウト
LNDEP = [
 place('udboard', '出発案内', 'hall', 24, 16, '📟', ['ヒースロー第2ターミナルの出発案内', 'リスボン行きを案内板で確かめる'], ['lon_dep_board1'], seq=1),
 place('udtick', 'チェックイン', 'info', 72, 46, '🎫', ['チェックイン', '世界一周の航空券・荷物はリスボンまで'], ['lon_dep_ticket1'], seq=1),
 place('udgate', '保安検査と搭乗口', 'hall', 28, 78, '🛫', ['保安検査と搭乗口', '液体の決まり・パソコン'], ['lon_dep_gate1'], seq=1)]
# 2026-12-17 ロンドン増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は lon_vol_data.py の lon_x_*
LNOPT = [
 place('umuseum', '博物館', 'hall', 30, 40, '🏛️', ['大英博物館', '無料の入口・中で迷ったら'], ['lon_x_museum_ticket', 'lon_x_museum_lost'], seq=1),
 place('uwalk', '川ぞいの散歩', 'hall', 50, 30, '🕰️', ['時計の塔と公園', 'ビッグ・ベンの本当の名前・公園のリス'], ['lon_x_big_ben', 'lon_x_park_squirrel'], seq=1),
 place('utower', 'ロンドン塔', 'hall', 70, 30, '🏰', ['ロンドン塔とタワーブリッジ', '衛兵とカラス・開く橋'], ['lon_x_tower_ravens', 'lon_x_tower_bridge'], seq=1),
 place('utaxi', 'タクシー乗り場', 'info', 20, 52, '🚕', ['黒いタクシー', '道を覚えた運転手・メーターで払う'], ['lon_x_taxi']),
 place('utea', 'ティールーム', 'cafe', 62, 78, '🫖', ['ティールーム', '三段のお皿・スコーンにジャムとクリーム'], ['lon_x_afternoon_tea']),
 place('ubus', 'バス停', 'info', 40, 72, '🚌', ['赤い二階建てバス', 'ルルは二階のいちばん前へ'], ['lon_x_ev_lulu_bus']),
 place('unight', 'ホテルの部屋', 'hotel', 82, 72, '☕', ['ホテルの部屋', '部屋で紅茶を入れる'], ['lon_x_hotel_night_tea'])]
LON_IDS = [i for p in LNARR + LNCITY + LNDEP for i in p['v']]
ORDER_GROUPS['lon'] = [('arr', LNARR), ('city', LNCITY), ('dep', LNDEP)]
# バンコク(タスク104 到着4・街3・出発3)。1周目ルート最終の寄港地。到着も出発も飛行機(スワンナプーム空港 BKK。シンガポールから着き、羽田へ帰る。グアムは1周目から外れた)。出発は順に開く(seq)。
# 出発の順は 税関のスタンプ → チェックイン → 別棟の無人電車と搭乗口(税金の払い戻しは荷物を預ける前にスタンプが要るため、税関を先に置く)。
# 背景はどれも実画(art.js の bkkXXX。到着=bangkok-arrival / 街=bangkok-street・bangkok-hotel-v2 / 出発=bangkok-departure。出発案内の行と無人電車は別素材)。
# 運賃・タクシー代・手数料・SIMの値段・払い戻しの率・時刻・便名・航空会社名は台詞にも説明にも出さない。
BKARR = [
# 内容検証1213: 通路と列(kimm2)を先に、窓口(kimm1)をあとに(窓口で「ようこそ」のあとに「入国審査はこちら」と言う逆順を直した。座標はそのまま)
 place('kimm2', '入国審査の列', 'hall', 72, 36, '🚶', ['入国審査までの長い通路と列', 'あとどれくらいですか'], ['bkk_immig2']),
 place('kimm1', '入国審査場', 'info', 24, 16, '🛂', ['入国審査場(Passport Control)', '電子の入国カード(TDAC)を入力せずに着いた・ここで入力できますか'], ['bkk_immig1']),
 place('ktaxi', 'パタヤ行きバス', 'info', 28, 58, '🚌', ['パタヤ行きのバス(1階・8番の出口)', 'バスでパタヤのホテルへ'], ['bkk_arr_bus'])]   # 2026-12-20 キング「到着後は空港からバスでパタヤへ移動してチェックイン」、タクシーと空港電車は「外して」: ▶の選択(hub)をやめてバスだけ。bkk_taxi1・bkk_rail1 の台本と話者の登録は残す(地図からは行かない)   # 2026-12-16: 選べる形に戻した(アテネ・ローマと同じ)
BKCITY = [
 place('kpier', '船着き場', 'hall', 24, 18, '⛴️', ['通りの先の船着き場', 'ワット・アルンの向こう岸へ・この船で行けますか'], ['bkk_street1', 'bkk_pier_arun'], seq=1),   # 2026-12-19 増量: 2回目は渡ったあとのワット・アルン(朝と昼)
 place('kcafe', '屋台', 'cafe', 72, 46, '🍜', ['パッタイの屋台', '辛くないものはどれですか'], ['bkk_cafe1', 'bkk_cafe_tomyum', 'bkk_cafe_curry'], seq=1),   # 2026-12-19 増量: 2回目はトムヤム・3回目はグリーンカレー(どちらもパクチー抜き)
 place('khotel', 'パタヤのホテル', 'hotel', 28, 76, '🏨', ['パタヤのホテル(キッチン付きの部屋)', 'チェックイン・キッチン・プール・チェックアウト'], ['bkk_hotel1', 'bkk_hotel_boat', 'bkk_hotel_pool', 'bkk_hotel_checkout'], seq=1)]   # 2026-12-19 増量: 2回目は無料のシャトルボート・3回目は屋上のプール(朝昼夕)・4回目はチェックアウトと配車アプリ(朝と昼)
BKDEP = [
 place('kdtax', '税関の検査所', 'info', 24, 16, '🧾', ['税金の払い戻し・税関', '荷物を預ける前にスタンプをもらえますか'], ['bkk_dep_tax1'], seq=1),
 place('kdcheck', '空港チェックイン', 'info', 72, 46, '🎫', ['空港の本館のチェックイン(帰りの飛行機)', '世界一周の航空券・荷物は羽田まで'], ['bkk_dep_checkin1'], seq=1),
 place('kdgate', '無人電車と搭乗口', 'hall', 28, 78, '🚆', ['別棟SAT-1への無人電車と搭乗口', '出発案内で羽田行きを確かめる'], ['bkk_dep_gate1'], seq=1)]
# 2026-12-19 バンコク増量: 寄り道(任意。出発の解放条件・必須に入れない。onemap_data の branch)。場面は bkk_vol_data.py の bkk_x_*
BKXOPT = [
 place('kwat', 'お寺', 'hall', 30, 30, '🛕', ['ワット・ポー・王宮・大理石寺院', '朝と昼はお寺、夕方はチョム・アルンの夕日、夜は川べり'], ['bkk_x_pho', 'bkk_x_palace', 'bkk_x_marble', 'bkk_x_chom_sunset', 'bkk_x_river_night'], seq=1),   # 締めはチョム・アルン(夕方だけ)
 place('kmassage', 'マッサージ店', 'hall', 50, 30, '💆', ['タイマッサージ', '朝と昼はお寺の学校で足、夕方と夜は街のお店でタイ式'], ['bkk_x_massage_day', 'bkk_x_massage_night'], seq=1),
 place('kganesha', 'ガネーシャ(遠出)', 'hall', 70, 30, '🐘', ['ピンクのガネーシャ(時間がかかる遠出)', 'ここだけは時間がかかる。別の窓口でバスの切符・乗り継ぎ・暑くて一時間ほどで帰る'], ['bkk_x_gan_counter', 'bkk_x_gan_change', 'bkk_x_gan_temple'], seq=1),
 place('kgrab', 'Grabの車', 'info', 30, 70, '📱', ['配車アプリ(Grab)の車', 'バンコクの街の小回りの移動。渋滞の中で'], ['bkk_x_arr_grab'], seq=1),
 place('kdep', '出発ロビーの像', 'info', 70, 70, '🐍', ['出発ロビーの大きな像', '乳海攪拌の像と、王宮と同じ鬼。羽田へ帰ろう'], ['bkk_x_dep_ocean', 'bkk_x_dep_farewell'], seq=1),   # 鬼の像は1周目の締め(2回目)
 place('kpattaya', 'パタヤ', 'hall', 50, 70, '🐯', ['パタヤ(ホテルの町)', '行き先を選ぶ: ホテル・両替・トラ・象・川べりのカフェ・ラン島・木の寺院・浜の夕日'], ['bkk_x_pty_exchange', 'bkk_x_pty_tiger', 'bkk_x_pty_elephant', 'bkk_x_pty_cafe', 'bkk_x_pty_larn', 'bkk_x_pty_truth', 'bkk_x_pty_sunset'],
       hub=True, hubMap=1, hubBg='kpattaya', hubHero='blue', hubEn='Pattaya. Where would you like to go?', hubMsg='パタヤ(ホテルの町)。', todHide=1,
       menu=[['Hotel', '@khotel'], ['Money exchange', 'bkk_x_pty_exchange'], ['Tiger park', 'bkk_x_pty_tiger'], ['Elephant ride', 'bkk_x_pty_elephant'], ['Riverside cafe', 'bkk_x_pty_cafe'],
             ['Koh Larn', 'bkk_x_pty_larn'], ['Sanctuary of Truth', 'bkk_x_pty_truth'], ['Beach Road sunset', 'bkk_x_pty_sunset']], tbl=tod_data.HUB_TABLES['kpattaya'])]   # 2026-12-20 パタヤの寄り道(キングの実体験 2024年2月。bkk_pty_data.py)。2026-12-21 キング「パタヤがトラの丸1つだけに見える。1場面で終わるなら直す」: 行くたびに次の場面(seq)をやめて、▶で行き先を選ぶ場所に(寄り道7つとホテル。選択肢は英語の場所の名前だけ・その時間に出ない場面は出さない=todHide)
BKK_IDS = [i for p in BKARR + BKCITY + BKDEP for i in p['v']]
ORDER_GROUPS['bkk'] = [('arr', BKARR), ('city', BKCITY), ('dep', BKDEP)]


SPJS = r"""
SP.sage={pitch:.8,m:[[trav({}),P(4,{o:'#5a3a8a',p:'#3a2a5a',h:'#d9d4c6'})]]};
SP.desk_star={pitch:1.2,m:[[trav({hair:'long'}),P(1,{o:'#c8182a',p:'#2a2a33',h:'#241a14'})]]};
SP.desk_ow={pitch:.95,m:[[trav({hair:'cap'}),P(3,{o:'#5c0632',p:'#2a2a33',h:'#241a14'})]]};
SP.officer={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.officer2={pitch:1.15,m:[[trav({hair:'long'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.bag_staff={pitch:1,m:[[trav({}),P(5,{o:'#f2b705',p:'#2a2a33',h:'#241a14'})]]};
/* 荷物受け取りの旅行者(タスク046)。見た目は d_metrop(リュックの旅行者)と同じ系統。声は pitch 1.0(成人・中性的。係員 bag_staff2=1.1・雨もりの旅行者 ev_wet=.95・ルル=1.35と被らない) */
SP.traveler={pitch:1,m:[[trav({}),P(2,{o:'#3a5a8a',p:'#2a2a33',h:'#14141a',pack:1})]]};
/* ナイロビの滞在(タスク058): サファリのガイド(声 pitch .9)とマサイマーケットの店の人(pitch 1.05)。絵は素材(t-safari-front / t-maasai-front)、ここはコードのドット絵(絵が読めないときの保険と声の高さ) */
SP.safari_guide={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#8a6a3a',p:'#4a3a2a',h:'#241a14'})]]};
SP.market_vendor={pitch:1.05,m:[[trav({hair:'long'}),P(1,{o:'#c8182a',p:'#2a2a33',h:'#241a14'})]]};
SP.bag_staff2={pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#f2b705',p:'#2a2a33',h:'#241a14'})]]};
SP.sim_staff={pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#43b02a',p:'#2a2a33',h:'#241a14'})]]};
SP.sim_staff2={pitch:.95,m:[[trav({}),P(5,{o:'#43b02a',p:'#2a2a33',h:'#241a14'})]]};
SP.taxi_staff={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#e8d8a8',p:'#3a3a48',h:'#241a14'})]]};
SP.driver={pitch:.95,m:[[trav({hair:'cap'}),P(4,{o:'#2f7a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.cafe_staff={pitch:1.15,m:[[trav({hair:'long'}),P(4,{o:'#7a3b1e',p:'#2a2a33',h:'#241a14'})]]};
SP.cafe_staff2={pitch:.9,m:[[trav({hair:'curly'}),P(2,{o:'#2d8f8a',p:'#6a5a4a',h:'#6a5a3a',pack:1})]]};
/* 英会話カフェの先生=ピンクアフロのおじさん(タスク079)。声は pitch .6(旧 1.1)。ほかの全キャラ(最低は r_santa .72・次が賢者 .8)より低く、ルル 1.35・キングと聞き分けられる。台本パート(068)も自由会話(073)も、この値を S.pitch で読むので両方に効く */
SP.eikai_teacher={pitch:.6,m:[[trav({hair:'curly'}),P(4,{o:'#e8a21c',p:'#1f8a8a',h:'#d63a8a'})]]};
SP.cafe_staff3={pitch:1.2,m:[[trav({hair:'long'}),P(5,{o:'#2f4b7a',p:'#2a2a33',h:'#241a14'})]]};
SP.cafe_staff4={pitch:1,m:[[trav({}),P(4,{o:'#2f4b7a',p:'#2a2a33',h:'#241a14'})]]};
SP.lounge_staff={pitch:1.2,m:[[trav({hair:'long'}),P(4,{o:'#3a2a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.lounge_guest={pitch:1,m:[[trav({hair:'curly'}),P(1,{o:'#d06a2a',p:'#44464f',h:'#8a6a3a'})]]};
SP.duty_staff={pitch:1.1,m:[[trav({}),P(5,{o:'#143fb0',p:'#2a2a33',h:'#241a14'})]]};
SP.duty_staff2={pitch:1.2,m:[[trav({hair:'long'}),P(4,{o:'#143fb0',p:'#2a2a33',h:'#241a14'})]]};
SP.gate_agent={pitch:1.15,m:[[trav({hair:'long'}),P(4,{o:'#1f6aa8',p:'#2a2a33',h:'#241a14'})]]};
SP.gate_agent2={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#1f6aa8',p:'#2a2a33',h:'#241a14'})]]};
SP.qr_checkin={pitch:1.2,m:[[trav({hair:'long'}),P(4,{o:'#5c0632',p:'#2a2a33',h:'#241a14'})]]};
SP.qr_checkin2={pitch:.95,m:[[trav({}),P(5,{o:'#5c0632',p:'#2a2a33',h:'#241a14'})]]};
SP.sec_n1={pitch:.85,m:[[trav({hair:'cap'}),P(5,{o:'#1b2a55',p:'#14141a',h:'#241a14'})]]};
SP.sec_n2={pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#1b2a55',p:'#14141a',h:'#241a14'})]]};
SP.tk_checkin={pitch:1.15,m:[[trav({hair:'long'}),P(4,{o:'#c8102e',p:'#2a2a33',h:'#241a14'})]]};
SP.tk_crew={pitch:1.2,m:[[trav({hair:'long'}),P(2,{o:'#c8102e',p:'#c8102e',h:'#241a14'})]]};
SP.qr_crew={pitch:1.2,m:[[trav({hair:'long'}),P(2,{o:'#5c0632',p:'#5c0632',h:'#241a14'})]]};
SP.qr_crew2={pitch:1,m:[[trav({}),P(1,{o:'#5c0632',p:'#3a3a48',h:'#3b2a1f'})]]};
/* 割りこみ・顔なじみの相手(タスク014)。相手は係員だけに寄せない(005 配役D)。ev_ribbon は doh の d_traveler と同じ見た目(同じ旅行者) */
SP.ev_runner={pitch:1.1,m:[[trav({hair:'curly'}),P(2,{o:'#c0504a',p:'#44464f',h:'#241a14'})]]};
SP.ev_wet={pitch:.95,m:[[trav({}),P(4,{o:'#3a8f7a',p:'#2a2a33',h:'#14141a'})]]};
SP.ev_trav3={pitch:1.05,m:[[trav({hair:'long'}),P(3,{o:'#d9a441',p:'#2a2a33',h:'#241a14'})]]};
SP.ev_ribbon={pitch:.95,m:[[trav({}),P(4,{o:'#2d8f8a',p:'#44464f',h:'#14141a',pack:1})]]};
SP.ev_phone={ghost:1,pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#5c0632',p:'#2a2a33',h:'#241a14'})]]};
/* 店番イベント(タスク120): ナイロビの雑貨屋の店主と客4人。絵は art.js の nzakka(店主は同梱の専用絵)。これは絵が読めないときの保険のドット絵 */
SP.nbo_keeper={pitch:1.12,m:[[trav({hair:'long'}),P(4,{o:'#2d8f4a',p:'#c8182a',h:'#241a14'})]]};
SP.nbo_c1={pitch:.9,m:[[trav({}),P(3,{o:'#d9a441',p:'#2a2a33',h:'#14141a'})]]};
SP.nbo_c2={pitch:1.1,m:[[trav({hair:'long'}),P(1,{o:'#4a6aa8',p:'#3a3a48',h:'#241a14'})]]};
SP.nbo_c3={pitch:.98,m:[[trav({}),P(4,{o:'#7a8a3a',p:'#44464f',h:'#5a3a24',pack:1})]]};
SP.nbo_c4={pitch:.88,m:[[trav({hair:'cap'}),P(2,{o:'#8a6a3a',p:'#4a3a2a',h:'#241a14'})]]};
/* タスク139: スタッフの正式な絵(作り方 tour-src/art/prep_npc139.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['desk_star','desk_ow','officer','officer2','sec_n1','sec_n2','qr_checkin','qr_checkin2','qr_crew','qr_crew2','bag_staff2','sim_staff','sim_staff2','cafe_staff','cafe_staff3','cafe_staff4','duty_staff','duty_staff2','gate_agent','gate_agent2','lounge_staff','taxi_staff','driver'].forEach(function(k){SP[k].png='n139-'+k;SP[k].pcx=228;SP[k].pby=147});
/* 次の6人はナイロビ役の絵。同じ話者キーを使う羽田の場面(vid が hnd_)には出さない(羽田の絵は変えない) */
['officer','sec_n1','qr_checkin','qr_crew','gate_agent','gate_agent2'].forEach(function(k){SP[k].pnh=1});
"""
SPMER = r"""
/* 商人(タスク124): 全世界共通の固定キャラ。絵は art.js の merchant(tour/assets/art/npc/t-merchant-front.png)。読めないときはこのドット絵 */
SP.merchant={pitch:.9,m:[[trav({hair:'curly'}),P(1,{o:'#e0602a',p:'#5a5a3a',h:'#14101a'})]]};
"""
BGJS = r"""
BGS.sage=function(){grad(0,98,'#10143a','#2a2f6a',14);for(var i=0;i<26;i++){var sx=(i*47)%320,sy=(i*29)%60;if((Math.floor(t*2)+i)%5)R('#ffe9a8',sx,sy,2,2);else R('#fff',sx,sy,1,1)}
 R('#5a4a7a',40,20,18,78);R('#7a6a9a',36,18,26,4);R('#5a4a7a',262,20,18,78);R('#7a6a9a',258,18,26,4);
 R('#2a2448',0,98,VW,52);for(var x=0;x<VW;x+=32)R('#3a3460',x,98,1,52);
 R('#c9a03a',130,108,60,4);R('#ffd36a',140,106,40,2);R('#ffd36a',158,100,4,10)};
BGS.tdesk=function(){airWall('#eef0f4');floorAir('#d8dce6','#c4c8d4');signBox(90,8,140,'ROUND THE WORLD','#143fb0');
 R('#d9d4c6',60,58,200,40);R('#9a947f',60,58,200,3);R('#14141a',150,44,22,14);R('#2a6a9a',152,46,18,10);
 R('#c9a03a',20,112,280,2)};
BGS.javaK=function(){airWall('#e8dcc4');floorAir('#d8cdb0','#c4b898');signBox(90,8,140,'JAVA HOUSE','#6a3b1e');
 R('#7a5a30',30,62,260,36);R('#9a7a50',30,62,260,3);for(var i=0;i<6;i++){R('#fff',44+i*40,50,14,12);R('#3b2a1f',46+i*40,52,10,6)}
 R('#2a1a14',220,20,70,32);R('#c98a2a',226,26,24,6);R('#6a3b1e',256,26,24,6)};
BGS.eikaiK=function(){airWall('#e8dcc4');floorAir('#c98a5a','#b07646');signBox(70,8,180,'ENGLISH CAFE','#2f5a3a');
 R('#2a3a34',80,24,160,40);R('#8a6a3a',80,64,160,3);R('#7a5a30',110,88,100,10);R('#9a7a50',110,88,100,3)};
BGS.campK=function(){airWall('#243050');floorAir('#3a4a78','#2f3e68')};   /* 合宿(078): 紺の手順描画。082から背景は背景画(camp.png。artIdFor の campK→camp)。これは背景画が出せないとき(読み込み失敗・服の設定が通常でないとき)の保険だけ。使うのは camp_demo1 だけ */
BGS.artK=function(){airWall('#f1ede2');floorAir('#e0d8c4','#cfc6ae');signBox(90,8,140,'ARTCAFFE','#2f4b7a');
 R('#cfd6e4',30,62,260,36);R('#8aa0b8',30,62,260,3);for(var i=0;i<5;i++){R('#d9a441',44+i*48,48,26,14);R('#a87a2a',44+i*48,58,26,4)}
 R('#e8d8b8',230,20,60,26)};
BGS.lounge=function(){airWall('#3a2a4a');floorAir('#5a4a6a','#4a3a5a');signBox(90,8,140,'PRIDE LOUNGE','#c9a03a','#2a1a3a');
 R('#8a5a9a',30,66,90,32);R('#aa7aba',30,60,90,8);R('#8a5a9a',200,66,90,32);R('#aa7aba',200,60,90,8);
 R('#2a1a3a',140,76,40,22);R('#ffd36a',152,70,16,6)};
BGS.sim=function(){airWall('#f1ede2');floorAir('#e0d8c4','#cfc6ae');signBox(40,10,110,'SAFARICOM','#43b02a');
 R('#2b5a2a',40,34,160,52);T('SIM',120,52,16,'#fff');
 R('#d6d0be',30,84,250,14);R('#9a947f',30,84,250,2);for(var i=0;i<6;i++){R('#14141a',40+i*38,72,8,12);R('#5a8ad8',41+i*38,73,6,8)}};
BGS.taxi=function(){grad(0,70,'#7cc4ee','#dff2fa',10);R('#cfd6e4',0,40,VW,28);for(var i=0;i<9;i++)R('#8aa0b8',i*36+4,44,28,20);
 R('#5a5a66',0,86,VW,64);R('#8a8a94',0,86,VW,3);R('#f2c200',0,126,VW,2);
 R('#143fb0',20,6,70,17);T('TAXI',55,14.5,11,'#fff');R('#2f7a4a',108,6,120,17);T('RIDE SHARE ▶',168,14.5,9,'#fff');
 for(var k=0;k<2;k++){var x=130+k*90;R(k?'#f4f4ee':'#e8d8a8',x,70,70,18);R('#d6c48c',x+10,60,46,12);R('#7ac0f0',x+14,62,16,9);R('#7ac0f0',x+34,62,16,9);R('#14141a',x+8,86,12,8);R('#14141a',x+50,86,12,8)}};
BGS.duty=function(){R('#1b2a55',0,0,VW,98);R('#c9a03a',0,0,VW,4);R('#143fb0',60,6,200,21);R('#ffd36a',60,6,200,1);T('DUTY FREE',160,16.5,12,'#ffd36a');
 for(var s=0;s<3;s++){var y=34+s*20;R('#c9a03a',10,y+14,300,3);var cl=['#c98a2a','#8a1a2a','#2d8f8a','#f4f0e6','#7a3b8a','#3a5a2a'];for(var i=0;i<24;i++){var h=8+((i*7+s)%3)*3;R(cl[(i+s)%6],14+i*12,y+14-h,8,h)}}
 R('#efe6d0',0,98,VW,52);for(var x=0;x<VW;x+=32)R('#d0c6aa',x,98,1,52)};
BGS.gate=function(){airWall('#d8dde8');R('#8fd0f0',20,12,230,62);R('#cdeaf7',20,50,230,24);R('#6a6a76',20,74,230,6);
 var px=((t*10)%330)-40;R('#f6f6f2',px,54,70,12);R('#7ac0f0',px+10,56,48,3);R('#aab3c8',18,10,4,72);R('#aab3c8',248,10,4,72);R('#aab3c8',134,10,3,72);
 R('#05070f',262,16,50,34);T('GATE',287,26,9,'#ffd36a');T(Math.floor(t*1.2)%2?'BOARDING':'ON TIME',287,40,7,'#3ad36a');
 floorAir('#c4c8d4','#aeb2c0');R('#4a5a8a',266,68,46,10);R('#3a4a7a',266,78,46,6)};
"""
SPD = r"""
SP.d_officer={pitch:.85,m:[[trav({hair:'cap'}),P(3,{o:'#3a4a3a',p:'#2b2b33',h:'#14141a'})]]};
SP.d_officer2={pitch:1.1,m:[[trav({hair:'long'}),P(3,{o:'#3a4a3a',p:'#2b2b33',h:'#14141a'})]]};
SP.d_bag={pitch:1,m:[[trav({}),P(2,{o:'#8a1538',p:'#2a2a33',h:'#241a14'})]]};
SP.d_traveler={pitch:.95,m:[[trav({}),P(4,{o:'#2d8f8a',p:'#44464f',h:'#14141a',pack:1})]]};
SP.d_sim={pitch:1.15,m:[[trav({hair:'long'}),P(2,{o:'#e2231a',p:'#2a2a33',h:'#241a14'})]]};
SP.d_sim2={pitch:1.05,m:[[trav({hair:'long'}),P(5,{o:'#5a7a4a',p:'#44464f',h:'#241a14'})]]};
SP.d_taxi={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#2aa6a6',p:'#2a2a33',h:'#241a14'})]]};
SP.d_metrop={pitch:.95,m:[[trav({}),P(2,{o:'#3a5a8a',p:'#2a2a33',h:'#14141a',pack:1})]]};
SP.d_metro={pitch:1.1,m:[[trav({hair:'long'}),P(1,{o:'#c8182a',p:'#2a2a33',h:'#241a14'})]]};
/* ドーハ後半(タスク023)。服装・肌の色・髪型をばらけさせる。白い上下＋白い帽子は、地元の人の服装(悪役にしない) */
SP.d_ck={pitch:1.15,m:[[trav({hair:'long'}),P(3,{o:'#8a1538',p:'#2a2a33',h:'#241a14'})]]};
SP.d_exit={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#3a4a3a',p:'#2b2b33',h:'#14141a',c:'#3a4a3a'})]]};
SP.d_photo={pitch:1.2,m:[[trav({hair:'curly'}),P(5,{o:'#e8b23a',p:'#3a5a8a',h:'#14141a',pack:1})]]};
SP.d_trainp={pitch:.95,m:[[trav({}),P(2,{o:'#4a6a9a',p:'#2a2a33',h:'#8a6a3a'})]]};
SP.d_bench={pitch:1.05,m:[[trav({hair:'long'}),P(1,{o:'#9a5ab0',p:'#44464f',h:'#c9a060'})]]};
SP.lounge_guest={pitch:1,m:[[trav({hair:'curly'}),P(1,{o:'#d06a2a',p:'#44464f',h:'#8a6a3a'})]]};
SP.d_gate={pitch:1.1,m:[[trav({hair:'long'}),P(3,{o:'#8a1538',p:'#2a2a33',h:'#14141a'})]]};
SP.d_seat={pitch:.9,m:[[trav({}),P(2,{o:'#5a7a5a',p:'#3a3a48',h:'#d9d4c6'})]]};
SP.c_man={pitch:.85,m:[[trav({hair:'cap'}),P(4,{o:'#f4f2ea',p:'#f4f2ea',h:'#14141a',c:'#f4f2ea'})]]};
SP.c_tea={pitch:.95,m:[[trav({}),P(5,{o:'#c98a2a',p:'#3a3a48',h:'#14141a'})]]};
SP.c_young={pitch:1.05,m:[[trav({hair:'cap'}),P(3,{o:'#f4f2ea',p:'#f4f2ea',h:'#14141a',c:'#e8e4d8'})]]};
SP.c_front={pitch:1.15,m:[[trav({hair:'long'}),P(2,{o:'#2a3a5a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.c_guest={pitch:1,m:[[trav({hair:'curly'}),P(4,{o:'#2d8f5a',p:'#44464f',h:'#14141a'})]]};
SP.c_spice={pitch:.9,m:[[trav({}),P(4,{o:'#a8572a',p:'#3a3a48',h:'#14141a'})]]};
SP.c_cloth={pitch:1.2,m:[[trav({hair:'long'}),P(3,{o:'#2a2a33',p:'#2a2a33',h:'#14141a'})]]};
SP.c_souv={pitch:1,m:[[trav({hair:'cap'}),P(5,{o:'#3a6a8a',p:'#2a2a33',h:'#14141a',c:'#c8402a'})]]};
SP.c_waiter={pitch:1.05,m:[[trav({}),P(3,{o:'#f4f0e6',p:'#14141a',h:'#241a14'})]]};
SP.c_family={pitch:1.1,m:[[trav({hair:'long'}),P(2,{o:'#c0504a',p:'#44464f',h:'#241a14'})]]};
SP.c_waiter2={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#f4f0e6',p:'#14141a',h:'#241a14',c:'#14141a'})]]};
SP.c_break={pitch:1.15,m:[[trav({hair:'long'}),P(1,{o:'#6a8ac0',p:'#d9d4c6',h:'#7a5a3a'})]]};
SP.c_front2={pitch:.95,m:[[trav({}),P(3,{o:'#2a3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.c_walker={pitch:1.1,m:[[trav({hair:'curly'}),P(2,{o:'#e86a8a',p:'#2a2a33',h:'#241a14',shorts:1})]]};
SP.c_boat={pitch:.85,m:[[trav({hair:'cap'}),P(5,{o:'#f4f2ea',p:'#f4f2ea',h:'#14141a',c:'#f4f2ea'})]]};
SP.c_student={pitch:1.1,m:[[trav({}),P(3,{o:'#3a8f7a',p:'#2a2a33',h:'#14141a',pack:1})]]};
SP.ev_tourist={pitch:1.05,m:[[trav({hair:'long'}),P(1,{o:'#d9a441',p:'#3a5a8a',h:'#c9a060',pack:1})]]};
/* タスク131: 正式な絵(PNG)に差し替えた相手。png=tour/assets/art/npc/ の名前(頭25px＝キングの頭24pxの約1.04倍。作り方 tour-src/art/prep_npc131.py)。
   pcx=足もとの中心x(画面320×150)・pby=足もとの高さ(座りは椅子・ベンチの足の底。絵の下端)・sit=座り(影なし)。絵が読めないときは、今までのドット絵のまま */
SP.c_guest.png='n131s-doh-guest-map';SP.c_guest.pcx=232;SP.c_guest.pby=147;SP.c_guest.sit=1;
SP.d_bench.png='n131s-doh-traveler-suitcase';SP.d_bench.pcx=270;SP.d_bench.pby=118;SP.d_bench.sit=1;
SP.c_waiter.png='n131s-doh-waiter';SP.c_waiter.pcx=232;SP.c_waiter.pby=147;
SP.c_waiter2.png='n131s-doh-waiter';SP.c_waiter2.pcx=232;SP.c_waiter2.pby=147;
/* タスク139: スタッフの正式な絵(作り方 tour-src/art/prep_npc139.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['d_officer','d_officer2','d_bag','d_sim','d_taxi'].forEach(function(k){SP[k].png='n139-'+k;SP[k].pcx=228;SP[k].pby=147});
"""
BGD = r"""
/* ハマド国際空港: 砂色の壁・木の波形の天井・えんじ色(カタールの色)の案内 */
function hiaRoof(){R('#c9a878',0,0,VW,7);for(var x=0;x<VW;x+=16){R('#a8845a',x,7,8,2);R('#b89468',x+8,5,8,2)}}
BGS.dimmig=function(){airWall('#efe6d2');hiaRoof();floorAir('#e2d6bc','#cfc2a4');signBox(30,12,128,'PASSPORT CONTROL','#8a1538');
 for(var i=0;i<3;i++){var x=22+i*100;R('#d9d0bc',x,38,80,50);R('#9fb6c8',x+2,40,76,34);R('#6a5a4a',x,74,80,24);R('#c9a03a',x,74,80,2);R(Math.floor(t*2+i)%2?'#3ad36a':'#2a8a4a',x+34,32,10,4)}
 R('#8a1538',0,124,VW,2)};
BGS.dbag=function(){airWall('#efe6d2');hiaRoof();floorAir('#e2d6bc','#cfc2a4');signBox(30,12,128,'BAGGAGE CLAIM','#8a1538');
 R('#05070f',132,36,60,24);T('BELT 8',162,44,8,'#ffd36a');T('NAIROBI',162,54,6.5,'#fff');
 R('#2a2a33',0,76,VW,22);R('#4a4a56',0,76,VW,3);var cl=['#2f5bb0','#2d8f8a','#2f5bb0','#7a3b8a','#d9a441'];
 for(var i=0;i<5;i++){var x=((t*22+i*72)%390)-30;R(cl[i],x,64,26,14);R('#3a3a46',x+10,60,6,4);if(i===2)R('#c8182a',x+11,58,4,3)}
 R('#a0a0aa',0,96,VW,3)};
BGS.dsim=function(){airWall('#efe6d2');hiaRoof();floorAir('#e2d6bc','#cfc2a4');
 R('#e2231a',30,12,170,22);R('#fff',30,12,170,1);T('OOREDOO',115,23.5,13,'#fff');
 R('#f6f2e8',30,34,170,52);T('VISITOR SIM',115,52,10,'#e2231a');T('7 DAYS',115,68,8,'#5a5a66');
 R('#d6d0be',40,84,240,14);R('#9a947f',40,84,240,2);for(var i=0;i<6;i++){R('#14141a',52+i*38,72,8,12);R('#e2231a',53+i*38,73,6,8)}};
var _dn={v:false,at:-1e9};function dohNight(){if(t-_dn.at>30){_dn.at=t;try{var h=+new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Qatar',hour:'2-digit',hourCycle:'h23'}).format(new Date());_dn.v=h>=18||h<5}catch(e){_dn.v=false}}return _dn.v}
BGS.dtaxi=function(){var n=dohNight();grad(0,70,n?'#141a3a':'#7cc4ee',n?'#2a3466':'#dff2fa',10);
 R('#d9cfb8',0,36,VW,34);for(var i=0;i<9;i++)R(n?'#ffd98a':'#9fb6c8',i*36+6,42,24,20);R('#c9a878',0,30,VW,6);
 R('#5a5a66',0,86,VW,64);R('#8a8a94',0,86,VW,3);R('#f2c200',0,126,VW,2);
 R('#8a1538',20,6,70,17);T('TAXI',55,14.5,11,'#fff');R('#2aa6a6',108,6,90,17);T('KARWA',153,14.5,10,'#fff');
 for(var k=0;k<2;k++){var x=120+k*96;R('#2aa6a6',x,70,72,18);R('#238a8a',x+10,60,48,12);R('#bfe8f0',x+14,62,17,9);R('#bfe8f0',x+35,62,17,9);R('#14141a',x+8,86,12,8);R('#14141a',x+52,86,12,8);R('#ffd36a',x+28,56,16,4)}};
BGS.dmetro=function(){airWall('#e8e4da');hiaRoof();floorAir('#d8d2c2','#c4bca8');signBox(30,12,140,'DOHA METRO','#8a1538');
 R('#c8182a',0,34,VW,3);T('RED LINE',200,44,7,'#c8182a');
 R('#f4f2ec',20,50,150,40);R('#c8182a',20,84,150,4);for(var i=0;i<3;i++){R('#2b3a5a',30+i*46,56,34,18)}R('#14141a',20,90,150,4);
 for(i=0;i<3;i++){var gx=196+i*38;R('#8a8a94',gx,62,8,36);R('#8a8a94',gx+22,62,8,36);R(Math.floor(t*2+i)%2?'#3ad36a':'#2a8a4a',gx+11,70,8,10)}};
/* 市内の地図(湾の弧)と、出発の地図(2つの広場＋列車) */
function dohCityBg(g,cw,ch){var cx=cw*.56,cy=ch*1.02,rx=cw*.46,ry=ch*.36;
 for(var y=0;y<ch;y++){var dy=(y-cy)/ry;if(dy*dy>=1)continue;var hw=rx*Math.sqrt(1-dy*dy);g.fillStyle='#f0e2bc';g.fillRect(Math.round(cx-hw-3),y,Math.round(hw*2+6),1);g.fillStyle=(y%6<1)?'#a8dcef':'#86c8e4';g.fillRect(Math.round(cx-hw),y,Math.round(hw*2),1)}
 g.fillStyle='#c9a26a';for(var i=0;i<5;i++){g.fillRect(Math.round(cw*.06+i*5),Math.round(ch*.7),3,3);g.fillRect(Math.round(cw*.2+i*5),Math.round(ch*.32),3,3)}
 g.fillStyle='#8a5a2a';g.fillRect(Math.round(cx-6),Math.round(ch*.86),8,2);g.fillRect(Math.round(cx+10),Math.round(ch*.92),8,2)}
function dohDepBg(g,cw,ch){function plaza(px,py,col){var X=cw*px/100,Y=ch*py/100,r=Math.min(cw,ch)*.16;for(var y=-r;y<r;y++){var hw=Math.sqrt(r*r-y*y);g.fillStyle=col;g.fillRect(Math.round(X-hw),Math.round(Y+y),Math.round(hw*2),1)}}
 plaza(72,30,'#f4e8c4');plaza(24,74,'#dcecc8');
 g.fillStyle='#3a8a4a';for(var i=0;i<6;i++)g.fillRect(Math.round(cw*(.16+(i%3)*.06)),Math.round(ch*(.68+Math.floor(i/3)*.08)),3,3);
 var a=[cw*.72,ch*.30],b=[cw*.24,ch*.74];g.fillStyle='#c9a0a8';for(var k=4;k<=36;k+=2){var x=a[0]+(b[0]-a[0])*k/40,y=a[1]+(b[1]-a[1])*k/40;g.fillRect(Math.round(x)-1,Math.round(y),3,1)}}
/* ---- ドーハ後半(タスク023): 出発 ---- */
BGS.dcheck=function(){airWall('#efe6d2');hiaRoof();floorAir('#e2d6bc','#cfc2a4');signBox(30,12,110,'DEPARTURES','#8a1538');
 for(var i=0;i<3;i++){var x=14+i*102;R('#8a1538',x,38,90,10);T('CHECK-IN',x+45,43.5,7,'#fff');R('#d9d4c6',x,62,90,36);R('#9a947f',x,62,90,3);R('#14141a',x+34,50,20,12);R('#2a6a9a',x+36,52,16,8);R('#6a6a76',x+62,90,24,8)}
 for(i=0;i<8;i++){R('#c9a03a',14+i*40,112,2,12);R('#8a1538',14+i*40,114,38,1)}};
BGS.dsouth=function(){airWall('#efe6d2');R('#c9a878',0,0,VW,4);for(var x=0;x<VW;x+=20){R('#a8845a',x,4,2,30);R('#e4d4b4',x+2,34,16,2)}
 R('#9fd0ea',40,10,240,30);for(x=40;x<280;x+=30)R('#c9a878',x,10,2,30);floorAir('#e2d6bc','#cfc2a4');signBox(200,44,104,'SOUTH PLAZA','#8a1538');
 for(var i=0;i<7;i++){var px=((t*14+i*52)%380)-30;R(['#2f5bb0','#c0504a','#3a8f7a','#d9a441','#7a3b8a','#f4f2ea','#4a4a56'][i],px,80,8,16);R('#c99a6a',px+1,74,6,6)}};
BGS.dtrain=function(){airWall('#e8e4da');hiaRoof();R('#c8d6e4',0,30,VW,50);R('#8a1538',0,30,VW,3);
 var tx=(Math.sin(t*.6)*.5+.5)*140-20;R('#f4f2ec',tx,40,190,38);R('#8a1538',tx,72,190,4);for(var i=0;i<5;i++)R('#2b3a5a',tx+10+i*36,46,26,16);
 R('#6a6a76',0,80,VW,4);floorAir('#d8d2c2','#c4bca8');signBox(30,10,120,'TRAIN','#8a1538');T('NORTH ▶',176,18.5,8,'#8a1538')};
BGS.dorch=function(){airWall('#eef0e6');R('#c9a878',0,0,VW,4);R('#bfe4f2',0,4,VW,36);for(var x=0;x<VW;x+=24)R('#a8845a',x,4,2,36);floorAir('#e2d6bc','#cfc2a4');
 for(var i=0;i<6;i++){var x2=14+i*54;R('#7a5a3a',x2+10,52,6,46);R('#3a8a4a',x2,34,28,20);R('#4aa05a',x2+4,28,20,10);R('#2a6a3a',x2+2,50,24,4)}
 for(i=0;i<3;i++){R('#8a6a4a',40+i*100,104,60,6);R('#6a4a2a',44+i*100,110,4,8);R('#6a4a2a',92+i*100,110,4,8)}};
BGS.dlng=function(){airWall('#e2d6c4');hiaRoof();floorAir('#d8ccb0','#c4b898');
 R('#5a4a3a',30,24,110,74);R('#3a2a1e',36,30,98,68);T('LOUNGE ▶',85,62,8,'#c9a03a');R('#8a1538',180,24,110,74);R('#a8204a',186,30,98,68);T('?',235,60,18,'#f4d8a0');
 R('#3a8a4a',150,60,20,38);R('#4aa05a',146,50,28,14)};
BGS.dgate=function(){airWall('#e6e0d2');hiaRoof();R('#8fd0f0',84,12,230,62);R('#cdeaf7',84,50,230,24);R('#c9a878',84,74,230,6);
 var px=((t*10)%330)-40;if(px>70){R('#f6f6f2',px,54,70,12);R('#8a1538',px+60,46,10,10);R('#7ac0f0',px+10,56,48,3)}R('#c9a878',82,10,4,72);
 R('#05070f',14,16,60,34);T('HELSINKI',44,26,7.5,'#ffd36a');T(Math.floor(t*1.2)%2?'BOARDING':'CHANGED',44,40,7,'#3ad36a');
 floorAir('#d8d2c2','#c4bca8');R('#8a1538',266,68,46,10);R('#6a1030',266,78,46,6)};
BGS.dcabin=function(){R('#e6e2dc',0,0,VW,98);R('#bcb6ae',0,0,VW,22);R('#d0cac2',0,18,VW,5);for(var i=0;i<4;i++)R('#9a948c',10+i*76,24,60,4);
 R('#4a4a5a',0,98,VW,52);R('#3a3a4a',100,98,120,52);R('#5a5a6a',104,98,3,52);R('#5a5a6a',213,98,3,52);
 R('#05070f',250,42,40,30);R('#7ac0f0',253,45,34,24);var cx=((t*20)%80)-10;R('#f4f2ec',253+cx%40,52,18,6);
 for(i=0;i<3;i++){var x=14+i*34;R('#3a4a6a',x,60,28,38);R('#4a5a7a',x+3,56,22,10);R('#2a3a5a',x,92,28,6)}};
/* ---- ドーハ後半(タスク023): 市内。外の場面は現地の時刻で昼夜が変わる(dohNight) ---- */
function dohSky(n){grad(0,60,n?'#141a3a':'#7cc4ee',n?'#2a3466':'#dff2fa',10)}
function souqWall(n){var w=n?'#8a6a48':'#d9b888',w2=n?'#6a5034':'#b8986a';R(w,0,20,VW,80);for(var x=0;x<VW;x+=40){R(w2,x+30,20,4,80);R(n?'#3a2a1e':'#7a5a3a',x+8,8,16,12)}
 for(x=0;x<VW;x+=40){R(w2,x+6,60,20,38);R(n?'#ffd36a':'#5a4030',x+10,64,12,14)}}
BGS.calley=function(){var n=dohNight();dohSky(n);souqWall(n);
 for(var i=0;i<6;i++){var lx=20+i*54;R('#3a2a1e',lx+4,30,1,8);R(n?'#ffb84a':'#c98a2a',lx,38,10,10);R(n?'#ffe08a':'#e8b860',lx+2,40,6,6)}
 R(n?'#5a4634':'#c9a878',0,100,VW,50);for(var x=0;x<VW;x+=24)R(n?'#4a3826':'#b8986a',x,100,1,50);
 R('#7a5a3a',230,76,60,22);R('#c9a03a',230,74,60,3);R('#f4f2ea',244,66,8,8);R('#f4f2ea',262,66,8,8);if(Math.floor(t*2)%2)R('#e4e4e4',246,58,4,6)};
BGS.chotel=function(){var n=dohNight();R('#e8dcc4',0,0,VW,98);R('#c9a878',0,0,VW,6);R(n?'#2a3466':'#9fd0ea',220,14,80,50);R('#c9a878',258,14,4,50);
 R('#8a6a4a',30,62,150,36);R('#a8845a',30,60,150,4);T('RECEPTION',105,48,8,'#8a6a4a');R('#d9a441',60,20,90,18);R('#fff3d0',66,24,78,10);
 floorAir('#d8c8a8','#c4b494');R('#8a1538',200,96,110,14)};
BGS.csouq=function(){var n=dohNight();dohSky(n);souqWall(n);var cl=['#c98a2a','#a8572a','#d9a441','#7a3b1e','#e8c060','#8a1a2a'];
 for(var i=0;i<12;i++){var x=10+i*26;R(cl[i%6],x,78,20,10);R(cl[(i+2)%6],x+3,72,14,8)}
 for(i=0;i<9;i++){R(['#c8402a','#2d8f8a','#e8b23a','#7a3b8a','#3a6a8a'][i%5],180+i*14,30,10,30)}
 R(n?'#5a4634':'#c9a878',0,100,VW,50)};
BGS.crest=function(){var n=dohNight();dohSky(n);souqWall(n);R(n?'#5a4634':'#c9a878',0,98,VW,52);
 for(var i=0;i<3;i++){var x=30+i*96;R('#f4f0e6',x,92,70,6);R('#8a6a4a',x+6,98,4,22);R('#8a6a4a',x+60,98,4,22);R('#c98a2a',x+20,86,12,6);R('#d9d4c6',x+40,86,10,6)}
 for(i=0;i<5;i++){R(n?'#ffd36a':'#d9a441',40+i*60,14,2,6)}};
BGS.cbreak=function(){R('#f4ecd8',0,0,VW,98);R('#c9a878',0,0,VW,6);R('#9fd0ea',30,14,120,50);R('#dff2fa',30,40,120,24);R('#c9a878',88,14,4,50);
 R('#c9a878',180,60,120,8);for(var i=0;i<4;i++){R('#f4f2ea',188+i*28,48,16,12);R(['#d9a441','#c0504a','#7a3b1e','#3a8f4a'][i],190+i*28,50,12,6)}
 floorAir('#e2d6bc','#cfc2a4');R('#8a6a4a',40,104,90,6);R('#f4f2ea',60,98,12,6);R('#5a3a2a',64,96,4,3)};
BGS.ccorn=function(){var n=dohNight();dohSky(n);
 for(var i=0;i<9;i++){var h=18+((i*37)%30),x=150+i*18;R(n?'#2a3a5a':'#9aaac0',x,58-h,14,h);if(n)for(var y=58-h+4;y<56;y+=6)R('#ffd98a',x+4,y,2,2)}
 R(n?'#1a3a5a':'#4aa0c8',0,58,VW,30);for(i=0;i<8;i++){var wx=((t*8+i*44)%340)-10;R(n?'#3a5a7a':'#8ad0ea',wx,62+(i%3)*8,14,1)}
 for(i=0;i<2;i++){var bx=30+i*70+Math.sin(t+i)*3;R('#8a5a2a',bx,70,40,8);R('#6a4020',bx+4,78,32,3);R('#5a3a1e',bx+18,48,2,22);R('#f4ead0',bx+8,50,10,16)}
 R(n?'#6a6a7a':'#e2d6bc',0,88,VW,62);R(n?'#8a8a9a':'#f4ead0',0,88,VW,3);for(var x=0;x<VW;x+=30)R(n?'#5a5a6a':'#cfc2a4',x,88,1,62)};
"""
BGN = r"""
/* ナイロビの滞在(タスク58): 新しい絵(art.js の nsafari / nmarket)が読めないときと、アルバムの写真に使う、今までのドット絵 */
BGS.safariK=function(){grad(0,60,'#86b9e2','#d6e6ee',10);R('#8a9ab0',60,34,8,26);R('#8a9ab0',72,38,6,22);R('#8a9ab0',84,30,8,30);R('#8a9ab0',96,40,6,20);R('#8a9ab0',110,36,8,24);
 R('#d6b66a',0,60,VW,90);R('#c8a85a',0,84,VW,2);R('#b07a50',0,120,VW,14);
 for(var i=0;i<5;i++){var x=24+i*62;R('#6a4a2a',x+6,70,2,8);R('#4a7a3a',x,66,14,4)}
 R('#e8e0c8',150,78,14,10);R('#4a4a52',152,80,2,8);R('#4a4a52',160,80,2,8);R('#d9a050',200,70,3,18);R('#d9a050',194,70,16,3);R('#9a8a7a',250,86,18,9)};
BGS.marketK=function(){grad(0,60,'#a7cdee','#d6e6f2',10);R('#7e8aa0',40,20,14,30);R('#7e8aa0',200,14,16,36);R('#6a788e',250,22,12,28);
 R('#6a6a68',0,60,VW,90);R('#c8782a',34,40,70,8);R('#8a5a3a',36,60,66,22);R('#143fb0',110,36,100,8);R('#c8182a',116,36,16,8);R('#c8182a',150,36,16,8);R('#8a5a3a',112,62,96,24);
 R('#c8182a',140,48,22,16);R('#c8182a',222,38,70,8);R('#f2c200',230,38,12,8);R('#6a4a2a',224,48,66,30);
 R('#2a5aa0',22,100,80,30);R('#d7b26a',120,98,90,32);R('#9a2a2a',226,100,70,30)};
/* 羽田の出発(タスク043)。出発ゲートは 新しい絵(art.js の hgate)。絵が読めなかったときだけ、今までの ゲートの ドット絵に戻る */
BGS.immigH=function(){BGS.immig()};
BGS.hgateOW=function(){BGS.gate()};
BGS.hgateST=function(){BGS.gate()};
BGS.checkinT=function(){airWall('#eef0f4');floorAir('#d8dce6','#c4c8d4');
 for(var i=0;i<3;i++){var x=14+i*102;R('#c8102e',x,13,90,18);T('TURKISH AIRLINES',x+45,22,7.5,'#fff');R('#d9d4c6',x,62,90,36);R('#9a947f',x,62,90,3);R('#14141a',x+34,50,20,12);R('#2a6a9a',x+36,52,16,8);R('#6a6a76',x+62,90,24,8)}
 for(i=0;i<8;i++){R('#c9a03a',14+i*40,112,2,12);R('#c8102e',14+i*40,114,38,1)}};
BGS.cabinT=function(){R('#e6e2e2',0,0,VW,98);R('#b8b0b0',0,0,VW,22);R('#cfc6c6',0,18,VW,5);
 for(var i=0;i<4;i++){R('#9a9090',10+i*76,24,60,4)}
 R('#5a4448',0,98,VW,52);R('#4a3438',100,98,120,52);R('#6a5458',104,98,3,52);R('#6a5458',213,98,3,52);
 R('#05070f',250,42,40,30);R('#1b2a55',253,45,34,24);var cx=((t*20)%80)-10;R('#c8d0e8',253+cx%40,52,18,6);R('#c8d0e8',262+(cx*1.5)%30,58,14,5);
 for(i=0;i<3;i++){var x=14+i*34;R('#c8102e',x,60,28,38);R('#e0304a',x+3,56,22,10);R('#9a0a20',x,92,28,6)}
 R('#c8102e',70,7,120,17);T('TURKISH AIRLINES',130,16,8,'#fff')};
BGS.checkinQ=function(){airWall('#eef0f4');floorAir('#d8dce6','#c4c8d4');
 for(var i=0;i<3;i++){var x=14+i*102;R('#5c0632',x,13,90,18);T('QATAR AIRWAYS',x+45,22,8,'#fff');R('#d9d4c6',x,62,90,36);R('#9a947f',x,62,90,3);R('#14141a',x+34,50,20,12);R('#2a6a9a',x+36,52,16,8);R('#6a6a76',x+62,90,24,8)}
 for(i=0;i<8;i++){R('#c9a03a',14+i*40,112,2,12);R('#5c0632',14+i*40,114,38,1)}
 sp2r(trav({}),P(4,{o:'#2d8f8a',p:'#44464f',h:'#14141a',pack:1}),270,94,2,14);R('#2f5bb0',254,108,14,12);R('#1e3d80',254,108,14,2);R('#c8182a',259,105,3,4)};
BGS.cabinQ=function(){R('#e4dfe2',0,0,VW,98);R('#b8aeb6',0,0,VW,22);R('#cfc6cc',0,18,VW,5);
 for(var i=0;i<4;i++){R('#9a8e98',10+i*76,24,60,4)}
 R('#6a4a5a',0,98,VW,52);R('#5a3a4a',100,98,120,52);R('#7a5a6a',104,98,3,52);R('#7a5a6a',213,98,3,52);
 R('#05070f',250,42,40,30);R('#1b2a55',253,45,34,24);var cx=((t*20)%80)-10;R('#c8d0e8',253+cx%40,52,18,6);R('#c8d0e8',262+(cx*1.5)%30,58,14,5);
 for(i=0;i<3;i++){var x=14+i*34;R('#5c0632',x,60,28,38);R('#7a1a48',x+3,56,22,10);R('#44042a',x,92,28,6)}
 R('#5c0632',70,7,120,17);T('QATAR AIRWAYS',130,16,9,'#fff')};
"""
WORLDJS = r"""
/* 世界マップの「いま いる 空港」を合わせる(クリアは変えない)。1224: 旅の途中は、旅の記録(着いた区間の印)の都市にする=都市のページを開いただけでは現在地を書き換えない。旅の記録がないとき・チェックモードは今までどおり */
function worldAt(k){try{var k0=k;try{if(!window.__CHK&&typeof TRIP!=='undefined'&&TRIP.exists()&&TRIP.inTrip()){var hc=TRIP.AIRP[TRIP.here()];if(hc&&hc.id)k=hc.id}}catch(e){k=k0}var w=JSON.parse(localStorage.getItem('kanpe-world-v1')||'null');if(!w||typeof w!=='object')w={v:1,at:'haneda',seen:{haneda:1},cleared:{haneda:1}};w.seen=w.seen&&typeof w.seen==='object'?w.seen:{};w.cleared=w.cleared&&typeof w.cleared==='object'?w.cleared:{};if(w.at!==k)w.from=w.at;w.at=k;w.seen[k]=1;w.seen[k0]=1;localStorage.setItem('kanpe-world-v1',JSON.stringify(w))}catch(e){}}
"""
MAIN = r"""
/* ===== 世界一周編: ナイロビ(賢者・券えらび・到着・空港・出発) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(diag)s
%(ev)s
%(win)s
var PLACES_SAGE=%(sage)s,PLACES_HDEP=%(hdep)s,PLACES_HRET=%(hret)s,PLACES_NARR=%(arr)s,PLACES_NSTAY=%(stay)s,PLACES_NAIR=%(air)s,PLACES_NDEP=%(dep)s,PLACES_EIKAI=%(eikai)s,PLACES_CAMP=%(camp)s,PLACES_NROOM=%(nroom)s;
PLACES_AIR=PLACES_NAIR;
PLACES_SAGE.concat(PLACES_HDEP,PLACES_HRET,PLACES_NARR,PLACES_NSTAY,PLACES_NAIR,PLACES_NDEP,PLACES_EIKAI,PLACES_CAMP,PLACES_NROOM).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
function hdepOn(){try{return !!save.ticket&&TRIP.departPending()}catch(e){return false}}
function hretOn(){try{return !!save.ticket&&TRIP.retToday()}catch(e){return false}}   /* 28日目の羽田(059): 落とし物を返す日をあそぶ時 */   /* 1日目の羽田の出発をあそぶ時(券を買った・まだ羽田) */
MODES={sage:{p:PLACES_SAGE,b:'🧙 賢者',h:'達人賢者の広間<small>世界一周のはじまり</small>',snd:'sage'},
 hdep:{p:PLACES_HDEP,b:'🛫 羽田',h:'羽田から出発<small>チェックインから機内まで・深夜便</small>',snd:'hnd'},   /* 231: 羽田は羽田の楽器(今まではナイロビの音 nbo) */
 hret:{p:PLACES_HRET,b:'🛬 羽田',h:'羽田に帰ってきた<small>おかえりなさい</small>',snd:'hnd'},
 arr:{p:PLACES_NARR,b:'🛬 到着',h:'ナイロビに到着<small>ジョモ・ケニヤッタ国際空港</small>',snd:'nbo'},
 stay:{p:PLACES_NSTAY,b:'🦒 滞在',h:'ナイロビの滞在<small>マサイマーケットとサファリ</small>',snd:'nbo'},   /* 231: 地図はナイロビの楽器(サファリの場面の音 K.safari は場面のまま) */
 air:{p:PLACES_NAIR,b:'✈ 空港',h:'ナイロビの空港<small>出発までの時間</small>',snd:'nbo'},
 dep:{p:PLACES_NDEP,b:'🛫 出発',h:'ナイロビから出発<small>チェックインから機内まで</small>',snd:'nbo'},
 eikai:{p:PLACES_EIKAI,b:'☕ 英会話',h:'英会話カフェ<small>ナイロビの小さなカフェ</small>',snd:'nbo'},   /* 231: 地図はナイロビの楽器 */   /* 068→203: 通常の地図にも出る寄り道(onemap_data の branch) */
 camp:{p:PLACES_CAMP,b:'💪 合宿',h:'合宿<small>マッチョルルの教室</small>',snd:'hall'}};   /* 078: 合宿の場所・場面を引くための裏の部品(カールの練習が使う)。202: タブ・地図・一覧・インデックスのどこにも出さない */
"""
MAIN_DOH = r"""
/* ===== 世界一周編: ドーハ(到着・街・出発。タスク023 で街と出発を追加) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_DARR=%(arr)s,PLACES_DCITY=%(city)s,PLACES_DDEP=%(dep)s;
PLACES_AIR=PLACES_DDEP;   /* 世界マップのクリアの印: 出発の場所を全部(各1つ以上)あそんだら */
PLACES_DARR.concat(PLACES_DCITY,PLACES_DDEP).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_DARR,b:'🛬 到着',h:'ドーハに到着<small>ハマド国際空港</small>',snd:'doh'},
 city:{p:PLACES_DCITY,b:'🏙 市内',h:'ドーハの街<small>スーク・ワキーフとコルニーシュ・2泊</small>',snd:'doh'},   /* 231: 街の地図もドーハの楽器・全都市と同じメロディ */
 dep:{p:PLACES_DDEP,b:'🛫 出発',h:'ドーハから出発<small>カウンターからヘルシンキ行きの機内まで</small>',snd:'doh'}};
worldAt('doha');
"""

# ---------- ロヴァニエミ(タスク065)の話者・背景・ページの枠 ----------
# 話者: 口数の少ない北の人たち。厚いコート・帽子の色ちがい(服装だけで悪役にしない)。声の高さは ナイロビ・ドーハの係員と かぶらないようにずらす
SPR = r"""
SP.r_officer={pitch:.88,m:[[trav({hair:'cap'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.r_officer2={pitch:1.12,m:[[trav({hair:'long'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#c9a45a'})]]};
SP.r_bag={pitch:.97,m:[[trav({}),P(5,{o:'#e0a21a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.r_skier={pitch:1.02,m:[[trav({hair:'cap'}),P(2,{o:'#c0392b',p:'#2a3350',h:'#c9a45a',pack:1})]]};
SP.r_greeter={pitch:1.18,m:[[trav({hair:'long'}),P(4,{o:'#2d6a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.r_local={pitch:.82,m:[[trav({hair:'cap'}),P(3,{o:'#4a5a3a',p:'#3a3a48',h:'#d9d4c6'})]]};
SP.r_info={pitch:1.08,m:[[trav({hair:'long'}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.r_wifi={pitch:.93,m:[[trav({}),P(1,{o:'#7a3b8a',p:'#44464f',h:'#14141a',pack:1})]]};
SP.r_stop={pitch:1.05,m:[[trav({hair:'curly'}),P(3,{o:'#d06a2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.r_driver={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#1b2a55',p:'#14141a',h:'#241a14'})]]};
SP.r_vguide={pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#a02a2a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.r_vwoman={pitch:1.14,m:[[trav({hair:'curly'}),P(3,{o:'#2a5a8a',p:'#3a3a48',h:'#5a3a24'})]]};
SP.r_postclerk={pitch:.92,m:[[trav({hair:'cap'}),P(2,{o:'#c8182a',p:'#2a2a33',h:'#d9d4c6'})]]};
SP.r_poststand={pitch:1.0,m:[[trav({}),P(1,{o:'#5a6a3a',p:'#44464f',h:'#241a14'})]]};
/* 店番イベント(タスク120): ロヴァニエミのお土産屋の店主と客4人(絵は art.js の rsouv) */
SP.rvn_keeper={pitch:1.08,m:[[trav({hair:'long'}),P(4,{o:'#a02a2a',p:'#2b3a5a',h:'#c9c9c9'})]]};
SP.rvn_c1={pitch:1.1,m:[[trav({hair:'long'}),P(3,{o:'#5a7a3a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.rvn_c2={pitch:.96,m:[[trav({}),P(1,{o:'#d06a2a',p:'#44464f',h:'#241a14',pack:1})]]};
SP.rvn_c3={pitch:1.14,m:[[trav({hair:'curly'}),P(5,{o:'#2a5a8a',p:'#3a3a48',h:'#c9a45a'})]]};
SP.rvn_c4={pitch:.9,m:[[trav({hair:'cap'}),P(2,{o:'#7a3b8a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.r_santa={pitch:.72,m:[[trav({hair:'cap'}),P(4,{o:'#c0182a',p:'#8a1020',h:'#f2f0ea'})]]};
SP.r_herder={pitch:.88,m:[[trav({hair:'cap'}),P(3,{o:'#2a5a8a',p:'#7a2a2a',h:'#3b2a1f'})]]};
SP.r_family={pitch:1.06,m:[[trav({hair:'long'}),P(2,{o:'#d06a2a',p:'#2a3350',h:'#a07a4a',pack:1})]]};
SP.r_hfront={pitch:1.08,m:[[trav({hair:'long'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.r_nguest={pitch:.96,m:[[trav({}),P(1,{o:'#7a3b8a',p:'#44464f',h:'#5a3a24'})]]};
SP.r_ck1={pitch:1.12,m:[[trav({hair:'long'}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.r_ck2={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.r_sec1={pitch:.95,m:[[trav({hair:'cap'}),P(4,{o:'#3a4a5a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.r_sec2={pitch:1.1,m:[[trav({hair:'long'}),P(2,{o:'#3a4a5a',p:'#2b2b33',h:'#a07a4a'})]]};
SP.r_shop1={pitch:1.16,m:[[trav({hair:'curly'}),P(1,{o:'#2d6a6a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.r_shop2={pitch:.9,m:[[trav({}),P(3,{o:'#7a4a2a',p:'#2a2a33',h:'#d9d4c6'})]]};
SP.r_waiter1={pitch:.98,m:[[trav({hair:'cap'}),P(4,{o:'#e8e4d8',p:'#2a2a33',h:'#241a14'})]]};
SP.r_diner={pitch:.86,m:[[trav({}),P(2,{o:'#4a5a3a',p:'#3a3a48',h:'#c9a45a',pack:1})]]};
SP.r_gate1={pitch:1.05,m:[[trav({hair:'long'}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.r_gate2={pitch:.93,m:[[trav({hair:'cap'}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#5a3a24'})]]};
/* タスク131: 正式な絵に差し替えた相手(意味は SPD の同じ箇所を参照) */
SP.r_family.png='n131s-rvn-family';SP.r_family.pcx=226;SP.r_family.pby=147;
SP.r_nguest.png='n131s-rvn-blanket';SP.r_nguest.pcx=230;SP.r_nguest.pby=147;
/* タスク144: スタッフ絵バッチ2(ロヴァニエミ21人)。絵が読めないときは、今までのドット絵のまま。足もとは139と同じ(pcx=228・pby=147) */
['r_officer','r_officer2','r_bag','r_skier','r_info','r_wifi','r_stop','r_driver','r_santa','r_herder','r_hfront','r_ck1','r_ck2','r_sec1','r_sec2','r_shop1','r_shop2','r_waiter1','r_diner','r_gate1','r_gate2'].forEach(function(k){SP[k].png='n144-'+k;SP[k].pcx=228;SP[k].pby=147});
"""
# 背景: 夜の群青・雪の青白・灯りの橙。オーロラの緑は 到着ロビーの実画(art.js の rvnlobby)にだけ出る。
# 看板の文言は確認済みのものだけ(ロビー: ROVANIEMI / Arrivals / Welcome to Rovaniemi Airport、Wi-Fi名、バスの 8 と AIRPORT EXPRESS)。それ以外の文字は置かない。
BGR = r"""
function rSnow(y0,h){for(var i=0;i<28;i++){var x=(i*37+Math.floor(t*(3+i%4)))%VW,y=y0+((i*23+Math.floor(t*(9+i%3*4)))%h);R(i%5?'#e8f0fa':'#fff',x,y,1,1)}}
function rRoof(){R('#4a3626',0,0,VW,8);R('#33241a',0,8,VW,2);for(var x=10;x<VW;x+=46)R('#ffd98a',x,4,5,2)}
function rFloor(){R('#8a867e',0,98,VW,52);for(var x=0;x<VW;x+=32)R('#76726a',x,98,1,52);for(var y=112;y<150;y+=14)R('#76726a',0,y,VW,1)}
BGS.rimmig=function(){R('#cdd3de',0,10,VW,88);rRoof();rFloor();
 for(var i=0;i<3;i++){var x=22+i*100;R('#d9dde6',x,40,80,48);R('#8fb0c8',x+2,42,76,32);R('#5a4a3a',x,74,80,24);R('#c9a03a',x,74,80,2);R(Math.floor(t*2+i)%2?'#3ad36a':'#2a8a4a',x+34,34,10,4)}
 R('#2f4a7a',0,124,VW,2);R('#2f4a7a',0,136,VW,1)};
BGS.rbag=function(){R('#c7cfda',0,10,VW,88);rRoof();rFloor();
 R('#1c2a44',20,24,86,34);R('#3a4a6a',20,24,86,2);R('#e8f0fa',34,34,58,2);R('#e8f0fa',34,42,40,2);R('#e8f0fa',34,50,50,2);
 R('#2a2a33',0,76,VW,22);R('#4a4a56',0,76,VW,3);var cl=['#2f5bb0','#c0392b','#2f5bb0','#2d8f8a','#d9a441'];
 for(var i=0;i<5;i++){var x=((t*22+i*72)%390)-30;R(cl[i],x,64,26,14);R('#3a3a46',x+10,60,6,4);if(i===0||i===2){R('#f2c200',x+11,58,4,3)}}
 R('#a0a0aa',0,96,VW,3);R('#e8eef6',200,100,28,10);R('#b7c5d8',200,108,28,3)};
BGS.rlobby=function(){R('#0b1a3a',0,10,VW,50);for(var i=0;i<18;i++)R('#e8f0fa',(i*53)%VW,12+(i*29)%40,1,1);
 R('#1d6a5a',20,24,280,8);R('#2f8a6a',60,30,200,5);R('#3a3a7a',20,20,280,4);R('#cdd8e8',0,52,VW,10);rRoof();
 for(var x=30;x<VW;x+=40){R('#1a3a3a',x,44,6,12);R('#1a3a3a',x+1,40,4,6);R('#eaf2fa',x+1,40,4,1)}
 R('#6a4a2a',0,62,VW,8);T('ROVANIEMI',200,66,6,'#f4e8c8');R('#143a30',22,64,50,6);T('Arrivals',50,67,5,'#fff');
 rFloor();for(var k=0;k<5;k++)R(k%2?'#d7ecf2':'#b8d4dc',112+k*12,100+k*10,4,10);R('#e8f0fa',96,98,8,52);
 R('#143a30',226,84,56,34);R('#9a2a2a',226,84,56,4);T('Welcome to',254,95,4.5,'#fff');T('Rovaniemi',254,103,5.5,'#fff');T('Airport',254,111,5.5,'#fff')};
BGS.rwifi=function(){R('#d2d8e2',0,10,VW,88);rRoof();rFloor();
 R('#143a5a',60,22,200,40);R('#e8f0fa',60,22,200,2);T('Rovaniemi Airport',160,34,8,'#fff');T('Free Wi-Fi',160,48,11,'#ffd36a');
 for(var a=0;a<3;a++){R('#ffd36a',150+a*4-8,70-a*6,16-a*8+8,2)}
 R('#e8e4d8',30,72,60,26);R('#9a947f',30,72,60,3);R('#14141a',52,62,16,10);R('#2a6a9a',54,64,12,6);
 R('#8a6a3a',230,84,60,8);R('#8a6a3a',236,92,4,8);R('#8a6a3a',280,92,4,8)};
BGS.rbus=function(){grad(0,70,'#06122e','#1a3358',10);for(var i=0;i<22;i++)R('#e8f0fa',(i*47)%VW,(i*31)%56,1,1);
 R('#2a4a6a',0,56,VW,14);for(var x=6;x<VW;x+=22){R('#17343a',x,48,6,14);R('#17343a',x+1,43,4,6);R('#eaf2fa',x+1,43,4,1)}
 R('#d8e4f2',0,70,VW,80);R('#c3d2e6',0,92,VW,2);R('#9ab0cc',0,118,VW,1);
 R('#3a4a5a',20,36,4,50);R('#e8f0fa',8,26,28,20);R('#143a5a',10,28,24,16);T('8',22,37,16,'#ffd36a');
 R('#f2c200',120,52,150,34);R('#1b2a55',120,74,150,12);R('#9fd0f0',130,58,22,12);R('#9fd0f0',158,58,22,12);R('#9fd0f0',186,58,22,12);R('#9fd0f0',214,58,22,12);
 T('AIRPORT EXPRESS',195,80,6.5,'#fff');R('#14141a',140,84,14,10);R('#14141a',236,84,14,10);R('#ffe9a8',264,66,6,6);
 R('#ffe9a8',20,86,2,2);rSnow(0,98)};
/* ---- 072: 滞在・夜・出発(コード描画。広場と郵便局の実画が読めないときの代わりも兼ねる)。文字は確認済みの名前だけ ---- */
function rOut(){grad(0,64,'#9fb8d8','#dfe9f4',10);R('#e8f0fa',0,64,VW,86);R('#d3deee',0,92,VW,1);R('#c3d2e6',0,118,VW,1)}
function rPine(x,y,h){R('#4a3626',x+2,y+h-4,2,4);for(var i=0;i<3;i++){var w=6+i*3;R('#1d4a3a',x+3-w/2,y+i*(h-6)/3,w,(h-6)/3+2);R('#eaf2fa',x+3-w/2,y+i*(h-6)/3,w,1)}}
function rLog(x,y,w,h,rc){R('#7a4a2a',x,y,w,h);for(var i=2;i<h;i+=4)R('#5e3820',x,y+i,w,1);R(rc||'#eaf2fa',x-1,y-3,w+2,4)}
BGS.rvil=function(){rOut();rPine(8,34,34);rPine(30,40,28);rPine(292,32,36);rPine(272,42,26);
 R('#9a2a2a',60,46,40,22);R('#eaf2fa',58,43,44,4);R('#ffd98a',70,54,6,6);R('#ffd98a',84,54,6,6);
 R('#b8a58a',124,16,22,56);R('#8a7a5a',124,16,22,3);R('#c0392b',120,10,30,8);R('#eaf2fa',120,8,30,3);R('#ffd98a',130,30,5,6);
 rLog(168,48,70,26);R('#ffd98a',180,56,6,6);R('#ffd98a',200,56,6,6);R('#2a1a10',218,58,8,16);
 R('#d8a53a',0,96,VW,3);R('#7a3b8a',0,120,VW,3);R('#e8f0fa',0,124,VW,26);R('#4a8ad0',0,108,VW,2);rSnow(0,98)};
BGS.rpost=function(){R('#6a4a2a',0,0,VW,98);for(var y=6;y<98;y+=8)R('#53381e',0,y,VW,1);R('#4a3626',0,0,VW,8);
 R('#33241a',150,22,70,50);R('#c9a03a',150,22,70,2);R('#ffd98a',160,34,20,24);R('#ffd36a',166,40,8,14);R('#e0561a',168,44,4,10);
 R('#8a6a3a',20,52,70,5);R('#8a6a3a',26,57,4,40);R('#8a6a3a',80,57,4,40);R('#e8e4d8',34,46,22,6);
 R('#2a1a10',270,30,34,40);R('#c0392b',270,30,34,4);R('#e8e4d8',278,40,18,12);
 R('#8a867e',0,98,VW,52);for(var x=0;x<VW;x+=24)R('#76726a',x,98,1,52);R('#f2c200',292,100,16,22);R('#c9a000',292,112,16,2);rSnow(0,0)};
BGS.rsanta=function(){R('#5a3a24',0,0,VW,98);for(var y=6;y<98;y+=8)R('#46301c',0,y,VW,1);R('#3a2616',0,0,VW,8);
 R('#143a30',120,18,80,40);R('#c9a03a',120,18,80,2);R('#c9a03a',120,56,80,2);for(var i=0;i<5;i++){R('#c0392b',130+i*14,30+(i%2)*4,6,6);R('#1d6a3a',134+i*14,28,3,3)}
 R('#2a1a10',10,24,26,50);R('#8a1020',14,28,18,40);R('#ffd36a',20,44,6,6);
 R('#7a4a2a',236,50,60,48);R('#9a6a3a',236,50,60,4);R('#c0392b',250,34,22,16);R('#eaf2fa',250,32,22,4);
 R('#8a6a3a',0,98,VW,52);for(var x=0;x<VW;x+=28)R('#76582c',x,98,1,52);R('#8a1020',100,112,120,30);R('#c9a03a',100,112,120,2)};
BGS.rrein=function(){rOut();rPine(14,28,40);rPine(40,36,30);rPine(284,30,40);rPine(262,38,30);
 R('#7a4a2a',96,60,6,38);R('#7a4a2a',124,60,6,38);R('#7a4a2a',152,60,6,38);R('#7a4a2a',96,64,110,3);R('#7a4a2a',96,76,110,3);R('#7a4a2a',200,60,6,38);
 R('#e8f0fa',0,96,VW,54);R('#d3deee',0,92,VW,1);R('#c3d2e6',0,118,VW,1);R('#c3d2e6',0,132,VW,1);
 /* トナカイ(静止のドット絵。素材がないため動かない。柵の向こう、ふたりと話し相手のあいだ) */
 var rx=128;R('#8a6a4a',rx,66,26,14);R('#eaf2fa',rx+2,64,22,3);R('#a98a66',rx+4,70,18,5);R('#6e5238',rx+3,80,3,14);R('#6e5238',rx+9,80,3,14);R('#6e5238',rx+17,80,3,14);R('#6e5238',rx+23,80,3,14);
 R('#8a6a4a',rx+24,58,7,12);R('#8a6a4a',rx+28,58,8,7);R('#14141a',rx+33,60,2,2);R('#c0392b',rx+35,63,2,2);
 R('#d9d4c6',rx+26,48,2,10);R('#d9d4c6',rx+22,48,5,2);R('#d9d4c6',rx+30,46,2,12);R('#d9d4c6',rx+30,46,6,2);R('#d9d4c6',rx+34,50,2,6);
 rSnow(0,98)};
BGS.rhotel=function(){R('#0b1a3a',0,0,VW,98);for(var i=0;i<30;i++)R('#e8f0fa',(i*43)%VW,2+(i*17)%52,1,1);R(Math.floor(t*2)%2?'#f4f8ff':'#cdd8ea',(t*3)%VW,10,1,1);
 R('#d8e4f2',0,60,VW,38);R('#9ab0cc',0,60,VW,2);for(var x=0;x<VW;x+=40){R('#17343a',x+6,48,6,14);R('#17343a',x+7,43,4,6)}
 R('#4a3626',0,0,VW,6);R('#33241a',0,6,VW,2);R('#2a1a10',2,10,8,88);R('#2a1a10',VW-10,10,8,88);R('#2a1a10',2,10,VW-4,3);R('#2a1a10',2,95,VW-4,3);R('#2a1a10',VW/2-1,10,3,88);
 R('#6a4a2a',0,98,VW,52);for(var x=0;x<VW;x+=24)R('#53381e',x,98,1,52);R('#8a1020',90,114,140,26);R('#c9a03a',90,114,140,2);
 R('#ffd98a',20,76,2,2);R('#ffd98a',290,76,2,2)};
function rHall(){R('#d2d8e2',0,0,VW,98);R('#c9d2e0',0,0,VW,5);R('#4a3626',0,5,VW,4);for(var x=10;x<VW;x+=46)R('#ffd98a',x,6,5,2);rFloor()}
BGS.rchk=function(){rHall();R('#8a867e',0,98,VW,52);
 for(var i=0;i<3;i++){var x=14+i*100;R('#e8e4d8',x,56,72,28);R('#9a947f',x,56,72,3);R('#143a5a',x+10,32,52,18);R('#6a8ab0',x+14,36,44,2);R('#6a8ab0',x+14,42,30,2);R('#2a2a33',x,84,72,14)}
 R('#2a2a33',0,98,VW,4);R('#4a4a56',0,102,VW,2)};
BGS.rsec=function(){rHall();
 R('#3a4a5a',20,50,90,40);R('#2a3a4a',20,50,90,4);R('#14141a',40,64,50,22);R('#9fd0f0',44,68,42,10);
 R('#8a8a96',130,70,170,5);for(var i=0;i<6;i++)R('#c9d2e0',140+i*26,64,20,6);R('#14141a',130,76,170,4);
 R('#5a7a9a',250,24,48,26);R('#cdd8e8',252,26,44,22);R('#2a6a4a',262,34,24,8)};
BGS.rshop=function(){rHall();
 R('#143a30',10,20,300,14);T('Napapiirin Lahja',160,27,9,'#ffd36a');
 R('#8a6a3a',10,50,60,6);R('#8a6a3a',14,56,4,42);R('#8a6a3a',62,56,4,42);R('#c0392b',18,40,8,10);R('#e8e4d8',32,42,8,8);R('#2f5bb0',46,40,8,10);R('#d9a441',58,43,8,7);
 R('#8a6a3a',250,50,60,6);R('#8a6a3a',254,56,4,42);R('#8a6a3a',302,56,4,42);R('#7a4a2a',258,38,10,12);R('#c0392b',274,42,8,8);R('#e8e4d8',288,40,8,10);
 R('#e8e4d8',104,64,8,34);R('#cdd8e8',104,64,8,3)};
BGS.rahk=function(){rHall();
 /* タスク233(絵の直しリスト9): 看板は実物どおり明るい木の板壁に黒い立体文字「AHKIO」(前は緑の帯に黄色の字) */
 R('#d9b98a',84,12,152,22);for(var y=16;y<34;y+=5)R('#c4a070',84,y,152,1);R('#a8834f',84,12,152,1);R('#a8834f',84,33,152,1);
 T('AHKIO',161,24,13,'#6a4a2a');T('AHKIO',160,23,13,'#14141a');
 R('#7a4a2a',20,48,70,50);R('#9a6a3a',20,48,70,4);R('#e8e4d8',30,38,12,10);R('#d9a441',54,40,10,8);R('#c0392b',72,38,10,10);
 for(var i=0;i<3;i++){var x=116+i*58;R('#8a6a3a',x,70,36,4);R('#6a4a2a',x+4,74,4,24);R('#6a4a2a',x+28,74,4,24);R('#e8e4d8',x+10,64,8,6);R('#d9a441',x+20,66,6,4)}
 R('#5a7a9a',240,26,60,34);R('#cdd8e8',242,28,56,30)};
BGS.rgate=function(){airWall('#d6dce8');R('#4a3626',0,5,VW,4);R('#8fb0d8',60,16,240,58);R('#dfe9f4',60,52,240,22);R('#c3d2e6',60,64,240,2);R('#3a4a5a',58,14,244,3);R('#3a4a5a',58,72,244,3);
 for(var x=0;x<VW;x+=60)R('#3a4a5a',60+x,14,3,60);for(var i=0;i<18;i++)R('#fff',60+(i*47)%240,16+((i*29+Math.floor(t*6))%52),1,1);
 R('#17343a',200,44,8,14);R('#17343a',201,38,6,8);R('#17343a',232,46,8,14);R('#17343a',233,40,6,8);
 floorAir('#9a96a4','#86828e');for(var k=0;k<3;k++){R('#5a6a8a',12+k*34,86,22,6);R('#5a6a8a',12+k*34,92,3,6);R('#5a6a8a',31+k*34,92,3,6)}};
"""
MAIN_RVN = r"""
/* ===== 世界一周編: ロヴァニエミ(到着まわり。タスク065) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_RARR=%(arr)s,PLACES_RSTAY=%(stay)s,PLACES_RDEP=%(dep)s;
PLACES_AIR=PLACES_RARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら(072でも変えない。滞在・出発の印は今後の検討) */
PLACES_RARR.concat(PLACES_RSTAY,PLACES_RDEP).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_RARR,b:'🛬 到着',h:'ロヴァニエミに到着<small>ロヴァニエミ空港</small>',snd:'rvnmap'},
 stay:{p:PLACES_RSTAY,b:'🎅 滞在',h:'ロヴァニエミの滞在<small>サンタクロース村とホテルの夜</small>',snd:'rvnmap'},
 dep:{p:PLACES_RDEP,b:'🛫 出発',h:'ロヴァニエミから出発<small>チェックインからゲートまで</small>',snd:'rvnmap'}};
worldAt('rovaniemi');
"""

# ---------- アテネ(タスク090・091)の話者・背景・ページの枠 ----------
# 話者: 声が大きく、身ぶりが多く、率直だが世話好き(PM指示)。ピッチは ナイロビ・ドーハ・ロヴァニエミの係員とずらす。絵は art.js の athXXX(既存の人物素材を流用。アテネ専用の人物素材はまだ無い)
SPA = r"""
SP.a_officer={pitch:.86,m:[[trav({hair:'cap'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.a_officer2={pitch:1.14,m:[[trav({hair:'long'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.a_tout={pitch:.82,m:[[trav({hair:'curly'}),P(3,{o:'#d06a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.a_driver={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#e0a21a',p:'#14141a',h:'#3b2a1f'})]]};
/* タスク144: スタッフ絵バッチ2(アテネ2人)。絵が読めないときは、今までのドット絵のまま */
['a_tout','a_driver'].forEach(function(k){SP[k].png='n144-'+k;SP[k].pcx=228;SP[k].pby=147});
SP.a_metro={pitch:1.06,m:[[trav({hair:'long'}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.a_waiter={pitch:.93,m:[[trav({}),P(1,{o:'#e8e4d8',p:'#2a2a33',h:'#241a14'})]]};
SP.a_shop={pitch:1.12,m:[[trav({hair:'curly'}),P(2,{o:'#a02a2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.a_front={pitch:1.08,m:[[trav({hair:'long'}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.a_ck={pitch:1.16,m:[[trav({hair:'long'}),P(5,{o:'#143a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.a_dep={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#3a4a5a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.a_gate={pitch:1.02,m:[[trav({}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#3b2a1f'})]]};
/* 2026-12-16 ボリューム増量の話者(絵は art.js の npcS。これは絵が読めないときの保険)。声の高さは既存の係員とずらした */
SP.a_waiter2={pitch:.88,m:[[trav({hair:'cap'}),P(1,{o:'#f0ece0',p:'#2a2a33',h:'#241a14'})]]};
SP.a_family={pitch:1.1,m:[[trav({hair:'long'}),P(2,{o:'#c9701a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.a_bill={pitch:.97,m:[[trav({}),P(1,{o:'#e8e4d8',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.a_bfast={pitch:1.15,m:[[trav({hair:'long'}),P(5,{o:'#8a3a2a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.a_checkout={pitch:.94,m:[[trav({}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.a_metro2={pitch:.84,m:[[trav({hair:'curly'}),P(2,{o:'#5a7a4a',p:'#2a2a33',h:'#a07a4a',pack:1})]]};
SP.a_acro={pitch:.92,m:[[trav({hair:'cap'}),P(4,{o:'#3a5a3a',p:'#2b2b33',h:'#241a14'})]]};
SP.a_guard={pitch:1.12,m:[[trav({hair:'long'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.a_view={pitch:.9,m:[[trav({}),P(3,{o:'#8a6a2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.a_mdesk={pitch:1.14,m:[[trav({hair:'long'}),P(5,{o:'#5c1a2a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.a_mcafe={pitch:.96,m:[[trav({}),P(1,{o:'#e8e4d8',p:'#2a2a33',h:'#241a14'})]]};
SP.a_plaka={pitch:.86,m:[[trav({hair:'curly'}),P(3,{o:'#3a5a8a',p:'#2a2a33',h:'#a07a4a',pack:1})]]};
SP.a_cat={pitch:1.18,m:[[trav({hair:'long'}),P(2,{o:'#f0ece0',p:'#2a2a33',h:'#9a9a9a'})]]};
SP.a_lyca={pitch:.9,m:[[trav({hair:'cap'}),P(3,{o:'#c9701a',p:'#2a2a33',h:'#241a14'})]]};
SP.a_olive={pitch:.82,m:[[trav({hair:'curly'}),P(1,{o:'#5a7a3a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.a_fish={pitch:.8,m:[[trav({hair:'cap'}),P(4,{o:'#2b5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.a_flea={pitch:1.12,m:[[trav({hair:'curly'}),P(2,{o:'#a02a2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.a_freddo={pitch:1.0,m:[[trav({}),P(1,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.a_roof={pitch:1.1,m:[[trav({hair:'long'}),P(5,{o:'#3a2a5a',p:'#2a2a33',h:'#5a3a24'})]]};
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGA = r"""
function aFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#173a6a')}
BGS.aimmig=function(){aFlat('#ece6d4','#d9cfb6','PASSPORT CONTROL')};
BGS.ataxi=function(){aFlat('#ece6d4','#d9cfb6','TAXI')};
BGS.ametro=function(){aFlat('#ece6d4','#d9cfb6','METRO')};
BGS.acafe=function(){aFlat('#cfe3f4','#d3c7ad','TAVERNA')};
BGS.ashop=function(){aFlat('#cfe3f4','#d3c7ad','SHOP')};
BGS.ahotel=function(){aFlat('#f0e8d6','#a87b50','HOTEL')};
BGS.acheck=function(){aFlat('#ece6d4','#d9cfb6','DEPARTURES')};
BGS.adep=function(){aFlat('#ece6d4','#d9cfb6','DEPARTURES')};
BGS.agate=function(){aFlat('#ece6d4','#d9cfb6','GATE')};
"""
MAIN_ATH = r"""
/* ===== 世界一周編: アテネ(到着4場面=タスク090・街3場面と出発3場面=タスク091) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_AARR=%(arr)s,PLACES_ACITY=%(city)s,PLACES_ADEP=%(dep)s,PLACES_AOPT=%(opt)s;
PLACES_AIR=PLACES_AARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_AARR.concat(PLACES_ACITY,PLACES_ADEP,PLACES_AOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_AARR,b:'🛬 到着',h:'アテネに到着<small>アテネ国際空港</small>',snd:'ath'},
 city:{p:PLACES_ACITY,b:'🏛 街',h:'アテネの街<small>タベルナ・おみやげ屋・ホテル</small>',snd:'ath'},
 dep:{p:PLACES_ADEP,b:'🛫 出発',h:'アテネから出発<small>チェックインから搭乗口まで</small>',snd:'ath'},
 opt:{p:PLACES_AOPT,b:'🏛',h:'アテネの寄り道<small>アクロポリス・市場・丘</small>',snd:'ath'}};   /* 2026-12-16: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('athens');
"""

# ---------- ローマ(タスク094)の話者・背景・ページの枠 ----------
# 話者: 陽気で声が大きく、身ぶりが大きい。急いでいても頼めば世話を焼いてくれる(PM指示)。ピッチはほかの空港の係員とずらす。絵は art.js の romXXX(既存の人物素材の流用)
SPM = r"""
SP.m_bag={pitch:1,m:[[trav({hair:'cap'}),P(5,{o:'#2f6a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_tout={pitch:.84,m:[[trav({hair:'curly'}),P(3,{o:'#c9701a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_info={pitch:1.12,m:[[trav({hair:'long'}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.m_rank={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.m_driver={pitch:.96,m:[[trav({}),P(5,{o:'#e8e4d8',p:'#14141a',h:'#3b2a1f'})]]};
SP.m_rail={pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#2f6a4a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.m_gelato={pitch:1.05,m:[[trav({}),P(1,{o:'#f4f0e6',p:'#2a2a33',h:'#241a14'})]]};
SP.m_shop={pitch:1.14,m:[[trav({hair:'curly'}),P(2,{o:'#a02a2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.m_front={pitch:1.08,m:[[trav({hair:'long'}),P(5,{o:'#5c1a2a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.m_tk={pitch:.92,m:[[trav({hair:'cap'}),P(4,{o:'#c8182a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_board={pitch:1.18,m:[[trav({hair:'long'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
SP.m_pax={pitch:.98,m:[[trav({}),P(2,{o:'#3a5a8a',p:'#2a2a33',h:'#14141a',pack:1})]]};
SP.m_cond={pitch:.88,m:[[trav({hair:'cap'}),P(5,{o:'#8a1538',p:'#2a2a33',h:'#241a14'})]]};
/* 2026-12-16 ローマ増量の話者(19人)。絵は art.js の npcS(既存の人物素材の流用) */
SP.m_trat={pitch:0.86,m:[[trav({}),P(5,{o:'#e8e4d8',p:'#2a2a33',h:'#241a14'})]]};
SP.m_neighbor={pitch:0.87,m:[[trav({hair:'curly'}),P(2,{o:'#3a6a4a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.m_bill={pitch:0.89,m:[[trav({}),P(1,{o:'#f4f0e6',p:'#2a2a33',h:'#241a14'})]]};
SP.m_barista={pitch:0.91,m:[[trav({hair:'long'}),P(4,{o:'#2a2a33',p:'#2a2a33',h:'#5a3a24'})]]};
SP.m_bar2={pitch:0.93,m:[[trav({hair:'long'}),P(4,{o:'#7a2a2a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.m_gelato2={pitch:0.94,m:[[trav({hair:'long'}),P(2,{o:'#e8a0b0',p:'#2a2a33',h:'#241a14'})]]};
SP.m_guide={pitch:0.95,m:[[trav({hair:'cap'}),P(3,{o:'#c9a14a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_bfast={pitch:0.97,m:[[trav({hair:'long'}),P(4,{o:'#f0ece0',p:'#2a2a33',h:'#5a3a24'})]]};
SP.m_checkout={pitch:0.99,m:[[trav({}),P(5,{o:'#5c1a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_metro={pitch:1.01,m:[[trav({hair:'cap'}),P(5,{o:'#2f6a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_forum={pitch:1.02,m:[[trav({hair:'curly'}),P(2,{o:'#c9701a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.m_walk={pitch:1.03,m:[[trav({hair:'long'}),P(4,{o:'#6a4a8a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.m_coin={pitch:1.04,m:[[trav({hair:'long'}),P(2,{o:'#1f5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_coin2={pitch:1.06,m:[[trav({hair:'long'}),P(4,{o:'#8a8a9a',p:'#2a2a33',h:'#d8d8d8'})]]};
SP.m_mouth={pitch:1.07,m:[[trav({hair:'cap'}),P(3,{o:'#4a6a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_under={pitch:1.09,m:[[trav({}),P(5,{o:'#3a3a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.m_keyhole={pitch:1.11,m:[[trav({hair:'long'}),P(2,{o:'#a05a2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.m_market={pitch:1.13,m:[[trav({hair:'cap'}),P(1,{o:'#e8e4d8',p:'#2a2a33',h:'#241a14'})]]};
SP.m_terrace={pitch:1.15,m:[[trav({hair:'long'}),P(4,{o:'#2b3a5a',p:'#2a2a33',h:'#c9a45a'})]]};
/* タスク144: スタッフ絵バッチ2(ローマ6人)。絵が読めないときは、今までのドット絵のまま */
['m_tout','m_info','m_rank','m_driver','m_pax','m_cond'].forEach(function(k){SP[k].png='n144-'+k;SP[k].pcx=228;SP[k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGM = r"""
function mFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#7a1a2a')}
BGS.mbag=function(){mFlat('#ddd8c8','#bbb8b0','BAGGAGE')};
BGS.minfo=function(){mFlat('#ddd8c8','#bbb8b0','ARRIVI')};
BGS.mtaxi=function(){mFlat('#ddd8c8','#bbb8b0','TAXI')};
BGS.mtrain=function(){mFlat('#ddd8c8','#bbb8b0','TRENO')};
BGS.mcafe=function(){mFlat('#bfe0f4','#9a948a','GELATERIA')};
BGS.mshop=function(){mFlat('#bfe0f4','#9a948a','SOUVENIR')};
BGS.mhotel=function(){mFlat('#f0e8d6','#a87b50','HOTEL')};
BGS.mdtick=function(){mFlat('#e8dfc8','#80786f','BIGLIETTI')};
BGS.mdplat=function(){mFlat('#e8dfc8','#80786f','PARTENZE')};
BGS.mdtrain=function(){mFlat('#e8dfc8','#80786f','TRENO')};
"""
MAIN_ROM = r"""
/* ===== 世界一周編: ローマ(到着4場面・街3場面・出発3場面=タスク094。入国審査なし・出発は鉄道) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_MARR=%(arr)s,PLACES_MCITY=%(city)s,PLACES_MDEP=%(dep)s,PLACES_MOPT=%(opt)s;
PLACES_AIR=PLACES_MARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_MARR.concat(PLACES_MCITY,PLACES_MDEP,PLACES_MOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_MARR,b:'🛬 到着',h:'ローマに到着<small>フィウミチーノ空港</small>',snd:'rom'},
 city:{p:PLACES_MCITY,b:'🏛 街',h:'ローマの街<small>ジェラテリア・おみやげ屋・ホテル</small>',snd:'rom'},
 dep:{p:PLACES_MDEP,b:'🚄 出発',h:'ローマから出発<small>テルミニ駅から電車へ</small>',snd:'rom'},
 opt:{p:PLACES_MOPT,b:'🏛',h:'ローマの寄り道<small>夕日の遺跡・泉・真実の口</small>',snd:'rom'}};   /* 2026-12-16: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('rome');
"""

# ---------- チューリッヒ(タスク096)の話者・背景・ページの枠 ----------
# 話者: 正確でてきぱき。少しそっけないが、頼めばきちんと教えてくれる(096指示書)。ピッチは ナイロビ・ドーハ・ロヴァニエミ・アテネの係員とずらす。絵は art.js の zurXXX(既存の人物素材を流用)
SPZ = r"""
SP.z_info={pitch:1.0,m:[[trav({}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#4a3a2a'})]]};
SP.z_locker={pitch:.88,m:[[trav({hair:'cap'}),P(2,{o:'#2a5a3a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.z_tram={pitch:.96,m:[[trav({}),P(4,{o:'#1f5aa8',p:'#2a2a33',h:'#5a3a24'})]]};
SP.z_info2={pitch:1.18,m:[[trav({hair:'long'}),P(5,{o:'#3a3a4a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.z_waiter={pitch:.92,m:[[trav({}),P(1,{o:'#f0ece0',p:'#2a2a33',h:'#241a14'})]]};
SP.z_shop={pitch:1.12,m:[[trav({hair:'long'}),P(2,{o:'#8a2a3a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.z_front={pitch:.98,m:[[trav({}),P(5,{o:'#2a2a3a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.z_board={pitch:1.04,m:[[trav({hair:'cap'}),P(4,{o:'#1b3a6a',p:'#2b2b33',h:'#241a14'})]]};
SP.z_window={pitch:1.14,m:[[trav({hair:'long'}),P(5,{o:'#c8182a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_pass={pitch:1.08,m:[[trav({hair:'curly'}),P(3,{o:'#6a8a5a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.z_conductor={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#c8182a',p:'#2b2b33',h:'#3b2a1f'})]]};
/* 2026-12-16 チューリッヒ増量の話者(19人)。絵は art.js の npcS(既存の人物素材の流用) */
SP.z_watch={pitch:0.84,m:[[trav({}),P(5,{o:'#2a2a3a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.z_choc={pitch:0.85,m:[[trav({hair:'long'}),P(4,{o:'#5a2a1a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.z_fondue={pitch:0.86,m:[[trav({}),P(1,{o:'#f0ece0',p:'#2a2a33',h:'#241a14'})]]};
SP.z_fneigh={pitch:0.87,m:[[trav({hair:'curly'}),P(2,{o:'#3a6a8a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.z_fbill={pitch:0.89,m:[[trav({hair:'long'}),P(4,{o:'#8a2a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_zone={pitch:0.91,m:[[trav({hair:'long'}),P(4,{o:'#4a5a6a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.z_lost={pitch:0.93,m:[[trav({hair:'cap'}),P(3,{o:'#6a5a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_bfast={pitch:0.94,m:[[trav({hair:'long'}),P(4,{o:'#f0ece0',p:'#2a2a33',h:'#5a3a24'})]]};
SP.z_checkout={pitch:0.95,m:[[trav({}),P(5,{o:'#1b2a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_linden={pitch:0.97,m:[[trav({hair:'long'}),P(2,{o:'#2a6a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_gross={pitch:0.99,m:[[trav({hair:'cap'}),P(5,{o:'#2f4a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_frau={pitch:1.01,m:[[trav({hair:'long'}),P(4,{o:'#3a3a5a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.z_alley={pitch:1.02,m:[[trav({}),P(1,{o:'#a05a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_boat={pitch:1.03,m:[[trav({hair:'cap'}),P(5,{o:'#1f4a7a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.z_lake={pitch:1.05,m:[[trav({hair:'long'}),P(4,{o:'#c8d8e8',p:'#2a2a33',h:'#a07a4a'})]]};
SP.z_lindt={pitch:1.06,m:[[trav({hair:'long'}),P(4,{o:'#5a1a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_choc2={pitch:1.07,m:[[trav({hair:'long'}),P(2,{o:'#c9701a',p:'#2a2a33',h:'#241a14'})]]};
SP.z_cheese={pitch:1.09,m:[[trav({}),P(1,{o:'#e8d8a0',p:'#2a2a33',h:'#241a14'})]]};
SP.z_quiet={pitch:1.1,m:[[trav({hair:'curly'}),P(3,{o:'#4a4a6a',p:'#2a2a33',h:'#3b2a1f'})]]};
/* タスク145: スタッフの正式な絵(作り方 tour-src/art/prep_npc145.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['z_info','z_locker','z_tram','z_info2','z_waiter','z_shop','z_front','z_board','z_window','z_pass','z_conductor'].forEach(function(k){SP[k].png='n145-'+k;SP[k].pcx=228;SP[k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGZ = r"""
function zFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#173a6a')}
BGS.zarr=function(){zFlat('#a8a8a4','#54565c','ZUERICH HB')};
BGS.zlock=function(){zFlat('#a8a8a4','#54565c','LOCKER')};
BGS.ztram=function(){zFlat('#cfe3f4','#adaaa4','TRAM')};
BGS.zinfo=function(){zFlat('#a8a8a4','#54565c','INFO')};
BGS.zcafe=function(){zFlat('#cfe3f4','#adaaa4','CAFE')};
BGS.zshop=function(){zFlat('#cfe3f4','#adaaa4','SHOP')};
BGS.zhotel=function(){zFlat('#ece6da','#ad9270','HOTEL')};
BGS.zboard=function(){zFlat('#a8a8a4','#54565c','GLEIS')};
BGS.zticket=function(){zFlat('#a9c9e0','#54565c','TICKET')};
BGS.ztrain=function(){zFlat('#a9c9e0','#54565c','GLEIS')};
"""
MAIN_ZUR = r"""
/* ===== 世界一周編: チューリッヒ(到着4場面・街3場面・出発3場面=タスク096。到着も出発も鉄道) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_ZARR=%(arr)s,PLACES_ZCITY=%(city)s,PLACES_ZDEP=%(dep)s,PLACES_ZOPT=%(opt)s;
PLACES_AIR=PLACES_ZARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_ZARR.concat(PLACES_ZCITY,PLACES_ZDEP,PLACES_ZOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_ZARR,b:'🚉 到着',h:'チューリッヒに到着<small>チューリッヒ中央駅</small>',snd:'zur'},
 city:{p:PLACES_ZCITY,b:'🏙 街',h:'チューリッヒの街<small>カフェ・おみやげ屋・ホテル</small>',snd:'zur'},
 dep:{p:PLACES_ZDEP,b:'🚆 出発',h:'チューリッヒから出発<small>発車標から車内まで</small>',snd:'zur'},
 opt:{p:PLACES_ZOPT,b:'🏘',h:'チューリッヒの寄り道<small>丘の上・教会・湖・チョコの博物館</small>',snd:'zur'}};   /* 2026-12-16: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('zurich');
"""

# ---------- フランクフルト(タスク097)の話者・背景・ページの枠 ----------
# 話者: きっちり正確で愛想は少なめ。聞けば要点を順番に教えてくれる(PM指示)。アテネ(声が大きい・身ぶり)より、ピッチを落ち着かせる。絵は art.js の fra〜(既存の人物素材を流用)。
SPF = r"""
SP.f_guide={pitch:.95,m:[[trav({hair:'cap'}),P(5,{o:'#8a1f2a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.f_baker={pitch:1.1,m:[[trav({hair:'long'}),P(3,{o:'#f0ece0',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_tram={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#1f5a3a',p:'#2b2b33',h:'#241a14'})]]};
SP.f_info={pitch:1.0,m:[[trav({}),P(5,{o:'#8a1f2a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.f_waiter={pitch:.96,m:[[trav({}),P(1,{o:'#f4f0e6',p:'#1b1b22',h:'#241a14'})]]};
SP.f_shop={pitch:1.12,m:[[trav({hair:'long'}),P(2,{o:'#5a4a8a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.f_front={pitch:1.06,m:[[trav({hair:'long'}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.f_board={pitch:1.02,m:[[trav({hair:'cap'}),P(5,{o:'#8a1f2a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.f_ticket={pitch:.92,m:[[trav({}),P(4,{o:'#8a1f2a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.f_conductor={pitch:.88,m:[[trav({hair:'cap'}),P(5,{o:'#8a1f2a',p:'#2b2b33',h:'#241a14'})]]};
SP.f_pax={pitch:1.14,m:[[trav({hair:'curly'}),P(2,{o:'#3a6a4a',p:'#2a2a33',h:'#a07a4a'})]]};
/* 2026-12-17 フランクフルト増量の話者(20人)。絵は art.js の npcS(既存の人物素材の流用) */
SP.f_baker2={pitch:0.84,m:[[trav({hair:'long'}),P(3,{o:'#f0ece0',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_machine={pitch:0.85,m:[[trav({hair:'long'}),P(4,{o:'#3a6a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_lost={pitch:0.86,m:[[trav({}),P(5,{o:'#2a2a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_fruit={pitch:0.87,m:[[trav({}),P(1,{o:'#c9701a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_wurst={pitch:0.89,m:[[trav({hair:'long'}),P(4,{o:'#8a2a3a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_cheese={pitch:0.91,m:[[trav({hair:'long'}),P(2,{o:'#e8d8a0',p:'#2a2a33',h:'#241a14'})]]};
SP.f_tavern={pitch:0.93,m:[[trav({}),P(1,{o:'#2a2a3a',p:'#1b1b22',h:'#241a14'})]]};
SP.f_gruene={pitch:0.94,m:[[trav({hair:'long'}),P(4,{o:'#2f6a3a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_bench={pitch:0.97,m:[[trav({hair:'long'}),P(3,{o:'#8a2a3a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.f_tbill={pitch:0.98,m:[[trav({}),P(1,{o:'#c9a01a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_bfast={pitch:0.99,m:[[trav({hair:'long'}),P(4,{o:'#f0ece0',p:'#2a2a33',h:'#241a14'})]]};
SP.f_checkout={pitch:1.01,m:[[trav({}),P(5,{o:'#1b2a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_square={pitch:1.03,m:[[trav({hair:'cap'}),P(3,{o:'#6a5a2a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.f_stand={pitch:1.04,m:[[trav({}),P(1,{o:'#a05a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_bridge={pitch:1.05,m:[[trav({hair:'long'}),P(2,{o:'#8a2a3a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_goethe={pitch:1.07,m:[[trav({hair:'long'}),P(4,{o:'#2a2a3a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_museum={pitch:1.08,m:[[trav({}),P(5,{o:'#3a3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_tower={pitch:1.09,m:[[trav({hair:'cap'}),P(5,{o:'#1f4a7a',p:'#2a2a33',h:'#241a14'})]]};
SP.f_deck={pitch:1.11,m:[[trav({hair:'curly'}),P(3,{o:'#2f6a5a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.f_night={pitch:1.13,m:[[trav({hair:'long'}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#c9a45a'})]]};
/* タスク145: スタッフの正式な絵(作り方 tour-src/art/prep_npc145.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['f_guide','f_baker','f_tram','f_info','f_waiter','f_shop','f_front','f_board','f_ticket','f_pax','f_conductor'].forEach(function(k){SP[k].png='n145-'+k;SP[k].pcx=228;SP[k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGF = r"""
function fFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#173a6a')}
BGS.farr=function(){fFlat('#ece6d4','#d9cfb6','FRANKFURT HBF')};
BGS.fbakery=function(){fFlat('#ece6d4','#d9cfb6','BAECKEREI')};
BGS.ftram=function(){fFlat('#ece6d4','#d9cfb6','TRAM')};
BGS.finfo=function(){fFlat('#ece6d4','#d9cfb6','REISEZENTRUM')};
BGS.fcafe=function(){fFlat('#cfe3f4','#d3c7ad','KAFFEE')};
BGS.fshop=function(){fFlat('#cfe3f4','#d3c7ad','SOUVENIRS')};
BGS.fhotel=function(){fFlat('#f0e8d6','#a87b50','HOTEL')};
BGS.fboard=function(){fFlat('#ece6d4','#d9cfb6','ABFAHRT')};
BGS.fticket=function(){fFlat('#ece6d4','#d9cfb6','REISEZENTRUM')};
BGS.ftrain=function(){fFlat('#ece6d4','#d9cfb6','GLEIS')};
"""
# ---------- ホノルル(タスク101)の話者・背景・ページの枠 ----------
# 話者: 明るくのんびり。急がせない(指示書)。ピッチはやや高め・ゆったり。
SPH = r"""
SP.h_agri={pitch:1.0,m:[[trav({hair:'cap'}),P(4,{o:'#2f7a4a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.h_bagst={pitch:1.05,m:[[trav({}),P(3,{o:'#1f5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_lei={pitch:1.14,m:[[trav({hair:'long'}),P(2,{o:'#d9467a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_bus={pitch:.98,m:[[trav({hair:'cap'}),P(5,{o:'#1f6a8a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.h_ice={pitch:1.1,m:[[trav({}),P(1,{o:'#f0b43a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.h_shop={pitch:1.12,m:[[trav({hair:'long'}),P(5,{o:'#2a9a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_front={pitch:1.04,m:[[trav({hair:'long'}),P(3,{o:'#e8e2d0',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.h_board={pitch:1.0,m:[[trav({hair:'cap'}),P(5,{o:'#1f5a8a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.h_ticket={pitch:.98,m:[[trav({}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_tsa={pitch:.92,m:[[trav({hair:'cap'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
/* 2026-12-18 増量の話し相手18人(絵は借りもの。art.js の npcS)。ピッチはたがいにも今までの10人とも別の値 */
SP.h_mala={pitch:1.16,m:[[trav({hair:'long'}),P(1,{o:'#e8743a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_poke={pitch:0.94,m:[[trav({hair:'cap'}),P(2,{o:'#2a7a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_mart={pitch:1.18,m:[[trav({hair:'long'}),P(3,{o:'#c23a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_cashier={pitch:0.96,m:[[trav({}),P(4,{o:'#3a6ac2',p:'#2a2a33',h:'#241a14'})]]};
SP.h_valet={pitch:0.9,m:[[trav({hair:'cap'}),P(5,{o:'#1f2a44',p:'#2a2a33',h:'#241a14'})]]};
SP.h_out={pitch:1.08,m:[[trav({hair:'long'}),P(1,{o:'#e8e2d0',p:'#2a2a33',h:'#241a14'})]]};
SP.h_rent={pitch:1.2,m:[[trav({hair:'long'}),P(2,{o:'#f2c21a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_guard={pitch:0.88,m:[[trav({hair:'cap'}),P(3,{o:'#d62a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_snork={pitch:1.13,m:[[trav({hair:'long'}),P(4,{o:'#2ab0c8',p:'#2a2a33',h:'#241a14'})]]};
SP.h_uncle={pitch:0.86,m:[[trav({}),P(5,{o:'#5a8a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_walker={pitch:1.15,m:[[trav({hair:'long'}),P(1,{o:'#f08aa8',p:'#2a2a33',h:'#241a14'})]]};
SP.h_duke={pitch:0.93,m:[[trav({}),P(2,{o:'#2a9ad6',p:'#2a2a33',h:'#241a14'})]]};
SP.h_dinner={pitch:1.11,m:[[trav({hair:'long'}),P(3,{o:'#a85ac8',p:'#2a2a33',h:'#241a14'})]]};
SP.h_hula={pitch:1.17,m:[[trav({hair:'long'}),P(4,{o:'#d9467a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_ranger={pitch:0.95,m:[[trav({hair:'cap'}),P(5,{o:'#6a5a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_reef={pitch:1.07,m:[[trav({hair:'long'}),P(1,{o:'#1f8a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_pearl={pitch:0.91,m:[[trav({hair:'cap'}),P(2,{o:'#2b3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.h_return={pitch:0.97,m:[[trav({hair:'cap'}),P(3,{o:'#e0603a',p:'#2a2a33',h:'#241a14'})]]};
/* タスク150: ホノルルのスタッフ10人の正式な絵(作り方 tour-src/art/prep_npc150.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['h_agri','h_bagst','h_lei','h_bus','h_ice','h_shop','h_front','h_board','h_ticket','h_tsa'].forEach(function(k){SP[k].png='n150-'+k;SP[k].pcx=228;SP[k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGH = r"""
function hFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#173a6a')}
BGS.hnarr=function(){hFlat('#e9f3f4','#d9d2bc','HONOLULU HNL')};
BGS.hnstreet=function(){hFlat('#cfe9f4','#d3c7ad','WAIKIKI')};
BGS.hnhotel=function(){hFlat('#f6eedc','#a87b50','HOTEL')};
BGS.hnboard=function(){hFlat('#e9f3f4','#d9d2bc','DEPARTURES')};
BGS.hnticket=function(){hFlat('#e9f3f4','#d9d2bc','CHECK-IN')};
BGS.hngate=function(){hFlat('#e9f3f4','#d9d2bc','SECURITY')};
"""
MAIN_HON = r"""
/* ===== 世界一周編: ホノルル(到着4場面・街3場面・出発3場面=タスク101。到着は国内線・出発はシドニー行き) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_HARR=%(arr)s,PLACES_HCITY=%(city)s,PLACES_HDEP=%(dep)s,PLACES_HCLIFF=%(cliff)s,PLACES_HXOPT=%(opt)s;
PLACES_AIR=PLACES_HARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_HARR.concat(PLACES_HCITY,PLACES_HDEP,PLACES_HCLIFF,PLACES_HXOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_HARR,b:'🛬 到着',h:'ホノルルに到着<small>ダニエル・K・イノウエ国際空港(HNL)</small>',snd:'hon'},
 city:{p:PLACES_HCITY,b:'🌴 街',h:'ホノルルの街<small>シェイブアイス・おみやげ屋・ホテル</small>',snd:'hon'},
 dep:{p:PLACES_HDEP,b:'🛫 出発',h:'ホノルルから出発<small>案内板からチェックインと保安検査まで</small>',snd:'hon'},
 cliff:{p:PLACES_HCLIFF,b:'🪂',h:'ホノルルの海辺<small>崖の上のトランポリン</small>',snd:'hon'},
 opt:{p:PLACES_HXOPT,b:'🌺',h:'ホノルルの寄り道<small>レンタカー・浜辺・ダイヤモンドヘッド・ハナウマ湾・真珠湾</small>',snd:'hon'}};   /* 205: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('honolulu');
"""

MAIN_FRA = r"""
/* ===== 世界一周編: フランクフルト(到着4場面・街3場面・出発3場面=タスク097。鉄道の旅) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_FARR=%(arr)s,PLACES_FCITY=%(city)s,PLACES_FDEP=%(dep)s,PLACES_FOPT=%(opt)s;
PLACES_AIR=PLACES_FARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_FARR.concat(PLACES_FCITY,PLACES_FDEP,PLACES_FOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_FARR,b:'🚉 到着',h:'フランクフルトに到着<small>中央駅(Frankfurt Hbf)</small>',snd:'fra'},
 city:{p:PLACES_FCITY,b:'🏛 街',h:'フランクフルトの街<small>カフェ・おみやげ屋・ホテル</small>',snd:'fra'},
 dep:{p:PLACES_FDEP,b:'🚆 出発',h:'フランクフルトから出発<small>発車標からホームまで</small>',snd:'fra'},
 opt:{p:PLACES_FOPT,b:'🏛',h:'フランクフルトの寄り道<small>広場・橋・博物館・展望台</small>',snd:'fra'}};   /* 2026-12-17: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('frankfurt');
"""

# ---------- シドニー(タスク102)の話者・背景・ページの枠 ----------
# 話者: 明るく気さく(No worries)。検疫の係員だけは、やさしいが決まりにはきびしい(ピッチを落とす)。絵は art.js の syd〜(既存の人物素材を流用)。
SPS = r"""
SP.s_smart={pitch:1.08,m:[[trav({hair:'cap'}),P(5,{o:'#2a5a8a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.s_abf={pitch:1.0,m:[[trav({}),P(5,{o:'#1f3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_quar={pitch:.94,m:[[trav({hair:'cap'}),P(4,{o:'#3a5a2a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.s_train={pitch:1.04,m:[[trav({}),P(3,{o:'#e0a020',p:'#2a2a33',h:'#241a14'})]]};
SP.s_barista={pitch:1.14,m:[[trav({hair:'long'}),P(2,{o:'#3a3a42',p:'#2a2a33',h:'#a07a4a'})]]};
SP.s_shop={pitch:1.12,m:[[trav({hair:'long'}),P(1,{o:'#2a8a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_front={pitch:1.05,m:[[trav({}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#5a3a24'})]]};
SP.s_check={pitch:1.1,m:[[trav({hair:'long'}),P(5,{o:'#e0a020',p:'#2a2a33',h:'#c9a45a'})]]};
SP.s_sec={pitch:.98,m:[[trav({hair:'cap'}),P(4,{o:'#2a5a8a',p:'#2b2b33',h:'#241a14'})]]};
SP.s_pcheck={pitch:1.02,m:[[trav({}),P(5,{o:'#1f3a6a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.s_board={pitch:1.06,m:[[trav({hair:'cap'}),P(5,{o:'#2a5a8a',p:'#2b2b33',h:'#5a3a24'})]]};
/* 2026-12-18 シドニー増量の話し相手19人(コード描画は保険。絵は art.js の npcS で共通の絵を借りる。声は英語・ピッチは都市の中で重ならない) */
SP.s_coffee={pitch:1.16,m:[[trav({hair:'long'}),P(1,{o:'#c0703a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_pie={pitch:0.92,m:[[trav({hair:'cap'}),P(2,{o:'#2a6a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_hat={pitch:1.18,m:[[trav({hair:'long'}),P(1,{o:'#e0a020',p:'#2a2a33',h:'#241a14'})]]};
SP.s_post={pitch:0.96,m:[[trav({}),P(5,{o:'#c02a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_bfast={pitch:1.13,m:[[trav({hair:'long'}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.s_cko={pitch:0.99,m:[[trav({}),P(5,{o:'#1f3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_lounge={pitch:1.15,m:[[trav({hair:'long'}),P(5,{o:'#5a2a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_guide={pitch:0.93,m:[[trav({hair:'cap'}),P(3,{o:'#2a7a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_photo={pitch:1.11,m:[[trav({}),P(2,{o:'#8a5a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_stroll={pitch:1.17,m:[[trav({hair:'long'}),P(1,{o:'#6a8ac0',p:'#2a2a33',h:'#241a14'})]]};
SP.s_wharf={pitch:1.01,m:[[trav({hair:'cap'}),P(5,{o:'#2a5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_deck={pitch:1.19,m:[[trav({hair:'cap'}),P(3,{o:'#d65a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_walker={pitch:0.97,m:[[trav({}),P(3,{o:'#3a7a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_market={pitch:1.03,m:[[trav({hair:'long'}),P(2,{o:'#c04a7a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_astro={pitch:1.09,m:[[trav({}),P(5,{o:'#2a2a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_lifeguard={pitch:0.95,m:[[trav({hair:'cap'}),P(3,{o:'#e8c020',p:'#2a2a33',h:'#241a14'})]]};
SP.s_coast={pitch:0.91,m:[[trav({hair:'long'}),P(1,{o:'#2a8a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.s_chips={pitch:1.07,m:[[trav({hair:'cap'}),P(2,{o:'#3a6ac0',p:'#2a2a33',h:'#241a14'})]]};
SP.s_trs={pitch:0.9,m:[[trav({hair:'long'}),P(5,{o:'#1f3a6a',p:'#2a2a33',h:'#241a14'})]]};
/* タスク151: シドニー11人の専用絵(作り方 tour-src/art/prep_npc151.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['smart','abf','quar','train','barista','shop','front','check','sec','pcheck','board'].forEach(function(k){SP['s_'+k].png='n151-'+k;SP['s_'+k].pcx=228;SP['s_'+k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGS_SYD = r"""
function sFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#1a4a8a')}
BGS.simmig1=function(){sFlat('#e4e2da','#b9b7ae','SMARTGATE')};
BGS.simmig2=function(){sFlat('#e4e2da','#b9b7ae','ASSISTANCE')};
BGS.squar=function(){sFlat('#e4e2da','#b9b7ae','BIOSECURITY')};
BGS.strain=function(){sFlat('#e4e2da','#b9b7ae','TRAINS')};
BGS.scafe=function(){sFlat('#9fd0ee','#c8b49a','CAFE')};
BGS.sshop=function(){sFlat('#9fd0ee','#c8b49a','SOUVENIRS')};
BGS.shotel=function(){sFlat('#d9c8ae','#f0ede6','HOTEL')};
BGS.scheck=function(){sFlat('#e9e9ec','#c0c0c8','CHECK-IN')};
BGS.sexit=function(){sFlat('#e9e9ec','#c0c0c8','SECURITY')};
BGS.sgate=function(){sFlat('#e9e9ec','#c0c0c8','DEPARTURES')};
"""
MAIN_SYD = r"""
/* ===== 世界一周編: シドニー(到着4場面・街3場面・出発3場面=タスク102。入国(SmartGate)と検疫の申告つき) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_SARR=%(arr)s,PLACES_SCITY=%(city)s,PLACES_SDEP=%(dep)s,PLACES_SXOPT=%(opt)s;
PLACES_AIR=PLACES_SARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_SARR.concat(PLACES_SCITY,PLACES_SDEP,PLACES_SXOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_SARR,b:'🛬 到着',h:'シドニーに到着<small>入国・検疫・空港の駅</small>',snd:'syd'},
 city:{p:PLACES_SCITY,b:'🏛 街',h:'シドニーの街<small>カフェ・おみやげ屋・ホテル</small>',snd:'syd'},
 dep:{p:PLACES_SDEP,b:'🛫 出発',h:'シドニーから出発<small>チェックインから搭乗口まで</small>',snd:'syd'},
 opt:{p:PLACES_SXOPT,b:'🦘',h:'シドニーの寄り道<small>オペラハウス・ハーバーブリッジ・ボンダイ・空港のラウンジと払い戻し</small>',snd:'syd'}};   /* 2026-12-18 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('sydney');
"""

# ---------- シンガポール(タスク103)の話者・背景・ページの枠 ----------
# 話者: てきぱき・正確・ルールどおり(指示書)。税関の係員だけは、やさしい口調(ピッチを少し落とす)のまま確認はきびしい。絵は art.js の sin〜(既存の人物素材を流用)。
SPG = r"""
SP.sg_guide={pitch:1.08,m:[[trav({hair:'cap'}),P(5,{o:'#2a5a3a',p:'#2b2b33',h:'#241a14'})]]};
SP.sg_lane={pitch:1.04,m:[[trav({}),P(5,{o:'#1f3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_cust={pitch:.96,m:[[trav({}),P(4,{o:'#3a5a2a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.sg_mrt={pitch:1.02,m:[[trav({hair:'cap'}),P(5,{o:'#2a5a8a',p:'#2b2b33',h:'#241a14'})]]};
SP.sg_hawk={pitch:1.14,m:[[trav({hair:'long'}),P(2,{o:'#d0a020',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_pass={pitch:1.06,m:[[trav({hair:'long'}),P(3,{o:'#2a8a8a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.sg_ktv={pitch:1.05,m:[[trav({}),P(1,{o:'#3a2a5a',p:'#2a2a33',h:'#1c1420'})]]};
SP.sg_front={pitch:1.08,m:[[trav({}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_check={pitch:1.1,m:[[trav({hair:'long'}),P(5,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_board={pitch:1.04,m:[[trav({hair:'cap'}),P(5,{o:'#1f3a6a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.sg_gate={pitch:1.0,m:[[trav({hair:'cap'}),P(4,{o:'#2a5a3a',p:'#2b2b33',h:'#241a14'})]]};
/* 2026-12-19 シンガポール増量の話し相手19人(コード描画は保険。絵は art.js の npcS で共通の後ろ姿の絵を借りる。声は英語・ピッチは都市の中で重ならない) */
SP.sg_laksa={pitch:1.11,m:[[trav({hair:'long'}),P(1,{o:'#c0703a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_kopi={pitch:0.97,m:[[trav({}),P(2,{o:'#2a6a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_table={pitch:0.91,m:[[trav({}),P(3,{o:'#e0a020',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_poser={pitch:1.03,m:[[trav({hair:'long'}),P(4,{o:'#c02a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_night={pitch:0.92,m:[[trav({}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_rooms={pitch:1.07,m:[[trav({hair:'long'}),P(1,{o:'#1f3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_porter={pitch:0.93,m:[[trav({}),P(2,{o:'#5a2a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_cko={pitch:1.09,m:[[trav({hair:'long'}),P(3,{o:'#2a7a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_counter={pitch:1.01,m:[[trav({}),P(4,{o:'#8a5a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_gguide={pitch:0.94,m:[[trav({}),P(5,{o:'#6a8ac0',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_dome={pitch:1.12,m:[[trav({hair:'long'}),P(1,{o:'#2a5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_show={pitch:0.98,m:[[trav({}),P(2,{o:'#d65a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_cable={pitch:0.95,m:[[trav({}),P(3,{o:'#3a7a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_rider={pitch:1.13,m:[[trav({hair:'long'}),P(4,{o:'#c04a7a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_tram={pitch:1.15,m:[[trav({hair:'long'}),P(5,{o:'#2a2a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_commuter={pitch:0.9,m:[[trav({}),P(1,{o:'#e8c020',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_katong={pitch:1.16,m:[[trav({hair:'long'}),P(2,{o:'#2a8a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_bfly={pitch:1.17,m:[[trav({hair:'long'}),P(3,{o:'#3a6ac0',p:'#2a2a33',h:'#241a14'})]]};
SP.sg_jewel={pitch:0.99,m:[[trav({}),P(4,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
/* タスク153: シンガポール11人の専用絵(作り方 tour-src/art/prep_npc153.py)。png=コード描画の画面用(頭25px)。足もとは139・147と同じ(pcx=228・pby=147。表示の既定値と同じ)。読めないときはドット絵のまま */
['guide','lane','cust','mrt','hawk','pass','front','ktv','check','board','gate'].forEach(function(k){SP['sg_'+k].png='n153-'+k;SP['sg_'+k].pcx=228;SP['sg_'+k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGS_SIN = r"""
function gFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#1a4a8a')}
BGS.sgimm1=function(){gFlat('#e4e2da','#b9b7ae','ARRIVAL CARD')};
BGS.sgimm2=function(){gFlat('#e4e2da','#b9b7ae','ALL PASSPORTS')};
BGS.sgcust=function(){gFlat('#e4e2da','#b9b7ae','CUSTOMS')};
BGS.sgmrt=function(){gFlat('#e4e2da','#b9b7ae','MRT')};
BGS.sghawk=function(){gFlat('#2a4a7a','#a89a88','HAWKER')};
BGS.sgstreet=function(){gFlat('#2a4a7a','#a89a88','MARINA BAY')};
BGS.sghotel=function(){gFlat('#d9c8ae','#b0b0b0','HOTEL')};
BGS.sgktv=function(){gFlat('#3a2a5a','#3a2850','KARAOKE')};
BGS.sgcheck=function(){gFlat('#e9e9ec','#d8cdb8','CHECK-IN')};
BGS.sgboard=function(){gFlat('#e9e9ec','#d8cdb8','DEPARTURE')};
BGS.sggate=function(){gFlat('#e9e9ec','#d8cdb8','SECURITY')};
"""
MAIN_SIN = r"""
/* ===== 世界一周編: シンガポール(到着4場面・街3場面・出発3場面=タスク103。SG Arrival Card と税関の決まりつき) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_GARR=%(arr)s,PLACES_GCITY=%(city)s,PLACES_GDEP=%(dep)s,PLACES_GXOPT=%(opt)s;
PLACES_AIR=PLACES_GARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_GARR.concat(PLACES_GCITY,PLACES_GDEP,PLACES_GXOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_GARR,b:'🛬 到着',h:'シンガポールに到着<small>入国カード・自動ゲート・税関・MRT</small>',snd:'sin'},
 city:{p:PLACES_GCITY,b:'🏛 街',h:'シンガポールの街<small>ホーカー・マリーナベイ・ホテル</small>',snd:'sin'},
 dep:{p:PLACES_GDEP,b:'🛫 出発',h:'シンガポールから出発<small>チェックインから搭乗口まで</small>',snd:'sin'},
 opt:{p:PLACES_GXOPT,b:'🦁',h:'シンガポールの寄り道<small>巨大な木・セントーサ・カトン・空港の蝶の庭と滝</small>',snd:'sin'}};   /* 2026-12-19 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('singapore');
"""

# ---------- ロンドン(タスク098)の話者・背景・ページの枠 ----------
# 話者: 事務的で早口、決まりには厳しいが、たずねればきちんと答える(PM指示)。ピッチはほかの空港の係員とずらす。絵は art.js の lonXXX(既存の人物素材の流用)
SPLN = r"""
SP.l_guide={pitch:.95,m:[[trav({hair:'cap'}),P(5,{o:'#1f2f55',p:'#2a2a33',h:'#241a14'})]]};
SP.l_tube={pitch:1.02,m:[[trav({}),P(5,{o:'#c8182a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.l_info={pitch:1.15,m:[[trav({hair:'long'}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.l_lug={pitch:.86,m:[[trav({hair:'cap'}),P(5,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_cafe={pitch:1.08,m:[[trav({hair:'long'}),P(1,{o:'#f4f0e6',p:'#2a2a33',h:'#5a3a24'})]]};
SP.l_shop={pitch:.98,m:[[trav({hair:'curly'}),P(2,{o:'#a02a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_front={pitch:1.12,m:[[trav({hair:'long'}),P(5,{o:'#2b2b3a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.l_board={pitch:.92,m:[[trav({}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#14141a'})]]};
SP.l_ck={pitch:1.2,m:[[trav({hair:'long'}),P(3,{o:'#8a1538',p:'#2a2a33',h:'#241a14'})]]};
SP.l_sec={pitch:.82,m:[[trav({hair:'cap'}),P(5,{o:'#14141a',p:'#2a2a33',h:'#241a14'})]]};
/* 2026-12-17 ロンドン増量の話者(19人)。絵は art.js の npcS(既存の人物素材の流用。正式な絵はPM側で描く) */
SP.l_platform={pitch:1.06,m:[[trav({hair:'long'}),P(1,{o:'#1f2f55',p:'#2a2a33',h:'#241a14'})]]};
SP.l_rain={pitch:0.89,m:[[trav({}),P(2,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_chippy={pitch:0.93,m:[[trav({}),P(3,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_pub={pitch:1.17,m:[[trav({hair:'long'}),P(4,{o:'#5a3a24',p:'#2a2a33',h:'#241a14'})]]};
SP.l_kebab={pitch:0.87,m:[[trav({}),P(5,{o:'#3a6a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_mdesk={pitch:1.1,m:[[trav({hair:'long'}),P(1,{o:'#1f2f55',p:'#2a2a33',h:'#241a14'})]]};
SP.l_mlost={pitch:0.96,m:[[trav({}),P(2,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_tea={pitch:1.13,m:[[trav({hair:'long'}),P(3,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_bus={pitch:1.04,m:[[trav({hair:'long'}),P(4,{o:'#5a3a24',p:'#2a2a33',h:'#241a14'})]]};
SP.l_cheese={pitch:1.09,m:[[trav({hair:'long'}),P(5,{o:'#3a6a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_lead={pitch:0.94,m:[[trav({}),P(1,{o:'#1f2f55',p:'#2a2a33',h:'#241a14'})]]};
SP.l_yeoman={pitch:0.84,m:[[trav({}),P(2,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_tbridge={pitch:1.18,m:[[trav({hair:'long'}),P(3,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_bigben={pitch:0.91,m:[[trav({}),P(4,{o:'#5a3a24',p:'#2a2a33',h:'#241a14'})]]};
SP.l_park={pitch:1.14,m:[[trav({hair:'long'}),P(5,{o:'#3a6a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_cab={pitch:0.88,m:[[trav({}),P(1,{o:'#1f2f55',p:'#2a2a33',h:'#241a14'})]]};
SP.l_bfast={pitch:1.16,m:[[trav({hair:'long'}),P(2,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_out={pitch:0.97,m:[[trav({}),P(3,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_night={pitch:1.19,m:[[trav({hair:'long'}),P(4,{o:'#5a3a24',p:'#2a2a33',h:'#241a14'})]]};
/* タスク146: スタッフの正式な絵(ロンドン10人。作り方 tour-src/art/prep_npc146.py)。png=コード描画の画面用(頭25px。名前に lon を含める=リスボンの同名と取り違えない)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['l_guide','l_tube','l_info','l_lug','l_cafe','l_shop','l_front','l_board','l_ck','l_sec'].forEach(function(k){SP[k].png='n146-lon_'+k.slice(2);SP[k].pcx=228;SP[k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGLN = r"""
function uFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#1f2f55')}
BGS.uarr=function(){uFlat('#b8cde0','#bbb8b0','ST PANCRAS')};
BGS.utube=function(){uFlat('#b8cde0','#bbb8b0','UNDERGROUND')};
BGS.uinfo=function(){uFlat('#b8cde0','#bbb8b0','INFORMATION')};
BGS.ubag=function(){uFlat('#b8cde0','#bbb8b0','LEFT LUGGAGE')};
BGS.ucafe=function(){uFlat('#bfe0f4','#9a948a','CAFE')};
BGS.ushop=function(){uFlat('#bfe0f4','#9a948a','SOUVENIRS')};
BGS.uhotel=function(){uFlat('#f0e8d6','#a87b50','HOTEL')};
BGS.udboard=function(){uFlat('#e8e8f4','#a8a8b0','DEPARTURES')};
BGS.udtick=function(){uFlat('#e8e8f4','#a8a8b0','CHECK-IN')};
BGS.udgate=function(){uFlat('#e8e8f4','#a8a8b0','SECURITY')};
"""
MAIN_LON = r"""
/* ===== 世界一周編: ロンドン(到着4場面・街3場面・出発3場面=タスク098。到着はユーロスター・入国審査なし・出発は飛行機) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_LARR=%(arr)s,PLACES_LCITY=%(city)s,PLACES_LDEP=%(dep)s,PLACES_LOPT=%(opt)s;
PLACES_AIR=PLACES_LARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_LARR.concat(PLACES_LCITY,PLACES_LDEP,PLACES_LOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_LARR,b:'🚆 到着',h:'ロンドンに到着<small>セントパンクラス駅</small>',snd:'lon'},
 city:{p:PLACES_LCITY,b:'🎡 街',h:'ロンドンの街<small>カフェ・おみやげ屋・ホテル</small>',snd:'lon'},
 dep:{p:PLACES_LDEP,b:'🛫 出発',h:'ロンドンから出発<small>ヒースロー第2ターミナルからリスボンへ</small>',snd:'lon'},
 opt:{p:PLACES_LOPT,b:'🏛',h:'ロンドンの寄り道<small>博物館・川ぞい・ロンドン塔・お茶</small>',snd:'lon'}};   /* 2026-12-17: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('london');
"""


# ---------- バンコク(タスク104)の話者・背景・ページの枠 ----------
# 話者: にこやかでゆったり(PM指示)。ただしタクシーの運転手(b_driver)だけは、にこやかなまま値段の話になると強引になる。ピッチはほかの空港の係員とずらす。絵は art.js の bkkXXX(既存の人物素材の流用)
SPBK = r"""
SP.b_immig={pitch:1.0,m:[[trav({hair:'cap'}),P(5,{o:'#1f2f55',p:'#2a2a33',h:'#241a14'})]]};
SP.b_guide={pitch:1.1,m:[[trav({hair:'long'}),P(4,{o:'#2f6a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_tguide={pitch:1.14,m:[[trav({hair:'long'}),P(5,{o:'#8a1538',p:'#2a2a33',h:'#241a14'})]]};
SP.b_driver={pitch:.8,m:[[trav({}),P(2,{o:'#e8c24a',p:'#14141a',h:'#241a14'})]]};
SP.b_rail={pitch:1.08,m:[[trav({hair:'long'}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.b_pier={pitch:.9,m:[[trav({hair:'cap'}),P(5,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_cafe={pitch:1.2,m:[[trav({hair:'long'}),P(1,{o:'#f4f0e6',p:'#2a2a33',h:'#241a14'})]]};
SP.b_front={pitch:1.16,m:[[trav({hair:'long'}),P(5,{o:'#2b2b3a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_ck={pitch:1.12,m:[[trav({hair:'long'}),P(3,{o:'#5a2a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_tax={pitch:.88,m:[[trav({}),P(4,{o:'#3a4a2a',p:'#2b2b33',h:'#14141a'})]]};
SP.b_sat={pitch:1.0,m:[[trav({hair:'cap'}),P(5,{o:'#14141a',p:'#2a2a33',h:'#241a14'})]]};
/* 2026-12-19 バンコク増量の話し相手19人(コード描画は保険。絵は art.js の npcS で共通の後ろ姿の絵を借りる。声は英語・ピッチは都市の中で重ならない) */
SP.b_arun={pitch:1.01,m:[[trav({hair:'long'}),P(1,{o:'#c08a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_tomyum={pitch:0.82,m:[[trav({}),P(2,{o:'#c0303a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_curry={pitch:1.02,m:[[trav({hair:'long'}),P(3,{o:'#3a8a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_boat={pitch:0.84,m:[[trav({}),P(4,{o:'#2a5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_pool={pitch:1.03,m:[[trav({hair:'long'}),P(5,{o:'#2a8aa0',p:'#2a2a33',h:'#241a14'})]]};
SP.b_cko={pitch:1.04,m:[[trav({hair:'long'}),P(1,{o:'#2b2b3a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_pho={pitch:0.86,m:[[trav({}),P(2,{o:'#e0a020',p:'#2a2a33',h:'#241a14'})]]};
SP.b_palace={pitch:0.87,m:[[trav({hair:'cap'}),P(3,{o:'#f0f0f0',p:'#2a2a33',h:'#241a14'})]]};
SP.b_marble={pitch:1.05,m:[[trav({hair:'long'}),P(4,{o:'#d8d0c0',p:'#2a2a33',h:'#241a14'})]]};
SP.b_chom={pitch:1.06,m:[[trav({hair:'long'}),P(5,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_riverside={pitch:0.89,m:[[trav({}),P(1,{o:'#3a3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_mfoot={pitch:1.07,m:[[trav({hair:'long'}),P(2,{o:'#e8c040',p:'#2a2a33',h:'#241a14'})]]};
SP.b_mthai={pitch:1.09,m:[[trav({hair:'long'}),P(3,{o:'#6a3a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_gticket={pitch:1.11,m:[[trav({hair:'long'}),P(4,{o:'#1f5a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_gchange={pitch:0.91,m:[[trav({hair:'cap'}),P(5,{o:'#8a6a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_gtemple={pitch:1.13,m:[[trav({hair:'long'}),P(1,{o:'#e07aa0',p:'#2a2a33',h:'#241a14'})]]};
SP.b_grab={pitch:0.92,m:[[trav({}),P(2,{o:'#2a8a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_ocean={pitch:1.15,m:[[trav({hair:'long'}),P(3,{o:'#5a2a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_yaksha={pitch:0.93,m:[[trav({}),P(4,{o:'#3a6ac0',p:'#2a2a33',h:'#241a14'})]]};
/* 2026-12-20 パタヤの遠出の寄り道の話し相手7人(絵は art.js の npcS で共通の後ろ姿の絵を借りる。ピッチはバンコクの中で重ならない) */
SP.b_pxchg={pitch:1.17,m:[[trav({hair:'long'}),P(1,{o:'#2a6a4a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_ptiger={pitch:0.83,m:[[trav({}),P(2,{o:'#e08a20',p:'#2a2a33',h:'#241a14'})]]};
SP.b_pmahout={pitch:0.85,m:[[trav({}),P(3,{o:'#6a5a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_pcafe={pitch:1.18,m:[[trav({hair:'long'}),P(4,{o:'#3a9a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_plarn={pitch:0.94,m:[[trav({}),P(5,{o:'#20a0b0',p:'#2a2a33',h:'#241a14'})]]};
SP.b_ptruth={pitch:1.19,m:[[trav({hair:'long'}),P(1,{o:'#8a5a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.b_pbus={pitch:1.21,m:[[trav({hair:'long'}),P(3,{o:'#2a5ab0',p:'#2a2a33',h:'#241a14'})]]};   /* 2026-12-20 空港のパタヤ行きバスの切符売り場の係 */
SP.b_psunset={pitch:0.95,m:[[trav({}),P(2,{o:'#e06a30',p:'#2a2a33',h:'#241a14'})]]};
/* タスク152: バンコク11人の専用絵(作り方 tour-src/art/prep_npc152.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['immig','guide','tguide','driver','rail','pier','cafe','front','ck','tax','sat'].forEach(function(k){SP['b_'+k].png='n152-'+k;SP['b_'+k].pcx=228;SP['b_'+k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGBK = r"""
function kFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#2d2a6e')}
BGS.kimm1=function(){kFlat('#b8c0d8','#bbb8b0','PASSPORT CONTROL')};
BGS.kimm2=function(){kFlat('#b8c0d8','#bbb8b0','PASSPORT CONTROL')};
BGS.ktaxi=function(){kFlat('#b8c0d8','#bbb8b0','TAXI')};
BGS.krail=function(){kFlat('#b8c0d8','#bbb8b0','AIRPORT RAIL LINK')};
BGS.kpier=function(){kFlat('#bfe0f4','#9a948a','PIER')};
BGS.kpattaya=function(){kFlat('#8fd4f0','#f3ecd4','PATTAYA')};   /* 2026-12-21 パタヤの▶選択画面(実画=ラン島の浜 ptlarn が読めないときだけ) */
BGS.kcafe=function(){kFlat('#bfe0f4','#9a948a','PAD THAI')};
BGS.khotel=function(){kFlat('#f0e8d6','#a87b50','HOTEL')};
BGS.kdtax=function(){kFlat('#1a2a4a','#a8a8b0','CUSTOMS')};
BGS.kdcheck=function(){kFlat('#1a2a4a','#a8a8b0','CHECK-IN')};
BGS.kdgate=function(){kFlat('#1a2a4a','#a8a8b0','SAT-1')};
"""
MAIN_BKK = r"""
/* ===== 世界一周編: バンコク(到着4場面・街3場面・出発3場面=タスク104。到着も出発も飛行機。1周目ルートの最終の寄港地で、出発先は羽田) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_KARR=%(arr)s,PLACES_KCITY=%(city)s,PLACES_KDEP=%(dep)s,PLACES_KXOPT=%(opt)s;
PLACES_AIR=PLACES_KARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_KARR.concat(PLACES_KCITY,PLACES_KDEP,PLACES_KXOPT).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_KARR,b:'🛬 到着',h:'バンコクに到着<small>スワンナプーム空港</small>',snd:'bkk'},
 city:{p:PLACES_KCITY,b:'🛺 街',h:'バンコクの街<small>船着き場・屋台(配車アプリで)・パタヤのホテル</small>',snd:'bkk'},
 dep:{p:PLACES_KDEP,b:'🛫 出発',h:'バンコクから出発<small>スワンナプーム空港から羽田へ</small>',snd:'bkk'},
 opt:{p:PLACES_KXOPT,b:'🐘',h:'バンコクの寄り道<small>お寺めぐり・タイマッサージ・ピンクのガネーシャ・パタヤ・空港の配車アプリと出発ロビーの像</small>',snd:'bkk'}};   /* 2026-12-19 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */
worldAt('bangkok');
"""


# ---------- ニューヨーク(タスク100)の話者・背景・ページの枠 ----------
# 話者: 審査官・税関職員は短く事務的で早口(ピッチをやや低め)。街の店員は早口だがフレンドリー(ピッチ高め)。絵は art.js の nyc〜(既存の人物素材を流用)。
SPN = r"""
SP.n_cbp={pitch:.88,m:[[trav({hair:'cap'}),P(5,{o:'#1f2f5a',p:'#2b2b33',h:'#241a14'})]]};
SP.n_bagst={pitch:1.02,m:[[trav({}),P(3,{o:'#e0701a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_cust={pitch:.92,m:[[trav({hair:'long'}),P(4,{o:'#1f2f5a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.n_taxi={pitch:.96,m:[[trav({hair:'cap'}),P(5,{o:'#f2c21a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_deli={pitch:1.12,m:[[trav({}),P(2,{o:'#c8382a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.n_shop={pitch:1.16,m:[[trav({hair:'long'}),P(1,{o:'#2a5aa8',p:'#2a2a33',h:'#241a14'})]]};
SP.n_front={pitch:1.06,m:[[trav({}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.n_board={pitch:1.0,m:[[trav({hair:'cap'}),P(5,{o:'#1f4a8a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.n_ticket={pitch:1.08,m:[[trav({hair:'long'}),P(5,{o:'#1f4a8a',p:'#2a2a33',h:'#c9a45a'})]]};
SP.n_tsa={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#241a14'})]]};
/* 2026-12-18 ニューヨーク増量の話者(19人)。絵は art.js の npcS(既存の人物素材の流用。正式な絵はキング側で作る) */
SP.n_cab={pitch:0.94,m:[[trav({hair:'cap'}),P(3,{o:'#f2c21a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_bagel={pitch:1.14,m:[[trav({hair:'long'}),P(2,{o:'#f4f0e6',p:'#2a2a33',h:'#241a14'})]]};
SP.n_pizza={pitch:0.86,m:[[trav({}),P(4,{o:'#c8382a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_bell={pitch:0.98,m:[[trav({hair:'cap'}),P(5,{o:'#7a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_brk={pitch:1.18,m:[[trav({hair:'long'}),P(1,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_out={pitch:1.1,m:[[trav({hair:'long'}),P(2,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.n_usher={pitch:0.91,m:[[trav({}),P(3,{o:'#7a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_box={pitch:1.2,m:[[trav({hair:'long'}),P(4,{o:'#14141a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_church={pitch:0.84,m:[[trav({}),P(5,{o:'#2a2a33',p:'#2a2a33',h:'#241a14'})]]};
SP.n_lib={pitch:1.04,m:[[trav({hair:'long'}),P(1,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_pooh={pitch:1.13,m:[[trav({hair:'long'}),P(2,{o:'#2b3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_ferry={pitch:0.89,m:[[trav({}),P(3,{o:'#2b3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_ranger={pitch:0.95,m:[[trav({hair:'cap'}),P(4,{o:'#5a6a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_bridge={pitch:0.87,m:[[trav({}),P(5,{o:'#2a6a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_night={pitch:1.09,m:[[trav({hair:'long'}),P(1,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_park={pitch:0.99,m:[[trav({}),P(2,{o:'#2f6a3a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_gct={pitch:1.15,m:[[trav({hair:'curly'}),P(3,{o:'#5a3a24',p:'#2a2a33',h:'#241a14'})]]};
SP.n_welcome={pitch:1.07,m:[[trav({hair:'long'}),P(4,{o:'#1f4a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_gateag={pitch:1.17,m:[[trav({hair:'long'}),P(5,{o:'#1f4a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.n_skate={pitch:1.19,m:[[trav({hair:'long'}),P(2,{o:'#2a6fd6',p:'#2a2a33',h:'#241a14'})]]};   /* 2026-12-18 スケート場のスタッフ(女性。寄り道ミニゲーム skate.js) */
/* タスク147: ニューヨーク10人の専用絵(作り方 tour-src/art/prep_npc147.py)。png=コード描画の画面用(頭25px)。足もとは今までのドット絵と同じ x=228・y=147。読めないときはドット絵のまま */
['cbp','bagst','cust','taxi','deli','shop','front','board','ticket','tsa'].forEach(function(k){SP['n_'+k].png='n147-'+k;SP['n_'+k].pcx=228;SP['n_'+k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGNYC = r"""
function nFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#1a2a5a')}
BGS.nyarr=function(){nFlat('#e4e2da','#b9b3a6','PASSPORT CONTROL')};
BGS.nytaxi=function(){nFlat('#9fc8ea','#a8a094','TAXI')};
BGS.nystreet=function(){nFlat('#9fc8ea','#a8a094','TIMES SQUARE')};
BGS.nyhotel=function(){nFlat('#d9c8ae','#f0ede6','HOTEL')};
BGS.nyboard=function(){nFlat('#e9e9ec','#4a4c58','DEPARTURES')};
BGS.nyticket=function(){nFlat('#e9e9ec','#4a4c58','CHECK-IN')};
BGS.nygate=function(){nFlat('#e9e9ec','#4a4c58','SECURITY CHECK')};
BGS.nyliberty=function(){nFlat('#9fc8ea','#a8a094','STATUE OF LIBERTY')};   /* 2026-12-18 増量: 自由の女神の▶選択画面。2026-12-21 から実画は ART.nvpier(nyc-liberty-pier.png)。これは絵が読めないときの保険 */
"""
# ---------- リスボン(タスク099)の話者・背景・ページの枠 ----------
# 話者: おだやかで気さく、急がせないが列は長い(PM指示)。アテネ(声が大きい・身ぶり)より落ち着いたピッチ。絵は art.js の lis〜(既存の人物素材を流用)。
SPL = r"""
SP.l_guide={pitch:1.04,m:[[trav({hair:'long'}),P(2,{o:'#2a6a8a',p:'#2a2a33',h:'#5a3a24'})]]};
SP.l_officer={pitch:.94,m:[[trav({hair:'cap'}),P(5,{o:'#2b3a5a',p:'#2b2b33',h:'#3b2a1f'})]]};
SP.l_bag={pitch:.98,m:[[trav({}),P(4,{o:'#e0a21a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_metro={pitch:1.1,m:[[trav({hair:'long'}),P(3,{o:'#b01f2a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.l_waiter={pitch:.96,m:[[trav({}),P(1,{o:'#f4f0e6',p:'#1b1b22',h:'#241a14'})]]};
SP.l_shop={pitch:1.12,m:[[trav({hair:'curly'}),P(2,{o:'#2a6aa8',p:'#2a2a33',h:'#5a3a24'})]]};
SP.l_front={pitch:1.06,m:[[trav({hair:'long'}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_ck={pitch:1.12,m:[[trav({hair:'long'}),P(5,{o:'#1b5a3a',p:'#2a2a33',h:'#3b2a1f'})]]};
SP.l_exit={pitch:.9,m:[[trav({hair:'cap'}),P(4,{o:'#2b3a5a',p:'#2b2b33',h:'#5a3a24'})]]};
SP.l_gate={pitch:1.0,m:[[trav({}),P(5,{o:'#1b3a6a',p:'#2a2a33',h:'#3b2a1f'})]]};
/* 2026-12-17 リスボン増量の話者(20人)。絵は art.js の npcS(既存の人物素材の流用。正式な絵はPM側で描く) */
SP.l_card={pitch:1.08,m:[[trav({hair:'long'}),P(1,{o:'#1f5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_nata={pitch:1.14,m:[[trav({hair:'long'}),P(2,{o:'#f4f0e6',p:'#2a2a33',h:'#241a14'})]]};
SP.l_sardine={pitch:0.88,m:[[trav({}),P(3,{o:'#2a6a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_market={pitch:0.97,m:[[trav({}),P(4,{o:'#5a3a24',p:'#2a2a33',h:'#241a14'})]]};
SP.l_tins={pitch:1.16,m:[[trav({hair:'curly'}),P(5,{o:'#b01f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_brk={pitch:1.18,m:[[trav({hair:'long'}),P(1,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_cko={pitch:0.92,m:[[trav({}),P(2,{o:'#1b3a6a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_tram={pitch:0.86,m:[[trav({hair:'cap'}),P(3,{o:'#e0a21a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_rider={pitch:1.2,m:[[trav({hair:'long'}),P(4,{o:'#8a1f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_luzia={pitch:0.84,m:[[trav({}),P(5,{o:'#2f4a2a',p:'#2a2a33',h:'#a07a4a'})]]};
SP.l_castle={pitch:1.05,m:[[trav({hair:'long'}),P(1,{o:'#2f4a2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_fmuseum={pitch:1.13,m:[[trav({hair:'long'}),P(2,{o:'#14141a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_fado={pitch:0.89,m:[[trav({}),P(3,{o:'#14141a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_belem={pitch:1.17,m:[[trav({hair:'long'}),P(4,{o:'#1f5a8a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_tower={pitch:0.95,m:[[trav({}),P(5,{o:'#2b3a5a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_bridge={pitch:1.09,m:[[trav({hair:'long'}),P(1,{o:'#b01f2a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_ferry={pitch:0.91,m:[[trav({hair:'cap'}),P(2,{o:'#e07a1a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_hill={pitch:1.15,m:[[trav({hair:'curly'}),P(3,{o:'#5a3a24',p:'#2a2a33',h:'#a07a4a'})]]};
SP.l_askme={pitch:1.11,m:[[trav({hair:'long'}),P(4,{o:'#e0a21a',p:'#2a2a33',h:'#241a14'})]]};
SP.l_taxfree={pitch:0.99,m:[[trav({}),P(5,{o:'#1b5a3a',p:'#2a2a33',h:'#241a14'})]]};
/* タスク146: スタッフの正式な絵(リスボン10人。作り方 tour-src/art/prep_npc146.py)。png=コード描画の画面用(頭25px。名前に lis を含める=ロンドンの同名と取り違えない) */
['l_guide','l_officer','l_bag','l_metro','l_waiter','l_shop','l_front','l_ck','l_exit','l_gate'].forEach(function(k){SP[k].png='n146-lis_'+k.slice(2);SP[k].pcx=228;SP[k].pby=147});
"""
# 背景のコード描画は、実画(art.js)が読めないときの保険だけ(色の面と場所の名前)
BGL = r"""
function lFlat(top,floor,txt){R(top,0,0,VW,98);R(floor,0,98,VW,52);T(txt,160,56,9,'#173a6a')}
BGS.limm=function(){lFlat('#ece6d4','#d9cfb6','PASSAPORTES')};
BGS.lbag=function(){lFlat('#ece6d4','#d9cfb6','BAGAGEM')};
BGS.lmetro=function(){lFlat('#ece6d4','#d9cfb6','METRO')};
BGS.lcafe=function(){lFlat('#cfe3f4','#d3c7ad','CAFE')};
BGS.lshop=function(){lFlat('#cfe3f4','#d3c7ad','LOJA')};
BGS.lhotel=function(){lFlat('#f0e8d6','#a87b50','HOTEL')};
BGS.lck=function(){lFlat('#ece6d4','#d9cfb6','CHECK-IN')};
BGS.ldep=function(){lFlat('#ece6d4','#d9cfb6','PASSAPORTES')};
BGS.lgate=function(){lFlat('#ece6d4','#d9cfb6','PORTAS')};
"""
MAIN_LIS = r"""
/* ===== 世界一周編: リスボン(到着4場面・街3場面・出発3場面=タスク099。飛行機の旅・入国審査EESあり・出国審査あり) ===== */
var TOURDLG=%(dlg)s;
for(var _k in TOURDLG)DLG[_k]=TOURDLG[_k];
%(sp)s
%(bg)s
%(world)s
%(voice)s
%(ev)s
var PLACES_LARR=%(arr)s,PLACES_LCITY=%(city)s,PLACES_LDEP=%(dep)s;
PLACES_AIR=PLACES_LARR;   /* 世界マップのクリアの印: 到着の場所を全部(各1つ以上)あそんだら */
PLACES_LARR.concat(PLACES_LCITY,PLACES_LDEP).forEach(function(p){PBY[p.id]=p});
var TOUR_IDS=%(ids)s;
MODES={arr:{p:PLACES_LARR,b:'🛬 到着',h:'リスボンに到着<small>リスボン空港(LIS)</small>',snd:'lis'},
 city:{p:PLACES_LCITY,b:'🏛 街',h:'リスボンの街<small>カフェ・おみやげ屋・ホテル</small>',snd:'lis'},
 dep:{p:PLACES_LDEP,b:'🛫 出発',h:'リスボンから出発<small>チェックインから搭乗口まで</small>',snd:'lis'}};
worldAt('lisbon');
"""
MAIN_NYC = MAIN_LIS.replace("/* ===== 世界一周編: リスボン(到着4場面・街3場面・出発3場面=タスク099。飛行機の旅・入国審査EESあり・出国審査あり) ===== */",
    "/* ===== 世界一周編: ニューヨーク(到着4場面・街3場面・出発3場面=タスク100。到着は米国の入国審査(CBP)あり・出発はホノルル行きの国内線) ===== */") \
    .replace("PLACES_LARR","PLACES_NARR").replace("PLACES_LCITY","PLACES_NCITY").replace("PLACES_LDEP","PLACES_NDEP") \
    .replace("h:'リスボンに到着<small>リスボン空港(LIS)</small>',snd:'lis'","h:'ニューヨークに到着<small>入国審査・荷物・税関・タクシー</small>',snd:'nyc'") \
    .replace("b:'🏛 街',h:'リスボンの街<small>カフェ・おみやげ屋・ホテル</small>',snd:'lis'","b:'🗽 街',h:'ニューヨークの街<small>デリ・おみやげ屋・ホテル</small>',snd:'nyc'") \
    .replace("h:'リスボンから出発<small>チェックインから搭乗口まで</small>',snd:'lis'","h:'ニューヨークから出発<small>案内板からチェックインと保安検査まで</small>',snd:'nyc'") \
    .replace("worldAt('lisbon')","worldAt('newyork')")
# 2026-12-18 ニューヨーク増量: 寄り道 opt を足す(リスボンと同じ形。名前は PLACES_NXOPT)
MAIN_NYC = MAIN_NYC.replace("PLACES_NDEP=%(dep)s;", "PLACES_NDEP=%(dep)s,PLACES_NXOPT=%(opt)s,PLACES_NSKATE=%(skate)s;") \
    .replace("PLACES_NARR.concat(PLACES_NCITY,PLACES_NDEP)", "PLACES_NARR.concat(PLACES_NCITY,PLACES_NDEP,PLACES_NXOPT,PLACES_NSKATE)") \
    .replace("h:'ニューヨークから出発<small>案内板からチェックインと保安検査まで</small>',snd:'nyc'}};",
             "h:'ニューヨークから出発<small>案内板からチェックインと保安検査まで</small>',snd:'nyc'},\n opt:{p:PLACES_NXOPT,b:'🗽',h:'ニューヨークの寄り道<small>ブロードウェイ・ゴスペル・図書館・自由の女神・橋と夜景</small>',snd:'nyc'},\n skate:{p:PLACES_NSKATE,b:'⛸️',h:'セントラルパークのスケート場<small>ルルと、リンクをひとまわり</small>',snd:'nyc'}};   /* 2026-12-18: スケート場の寄り道ミニゲーム(skate.js)。通常の地図にも・チェックモードにも出る */")
assert 'PLACES_NXOPT=%(opt)s' in MAIN_NYC and 'opt:{p:PLACES_NXOPT' in MAIN_NYC
# 2026-12-17 リスボン増量: 寄り道 opt を足す(ニューヨークは MAIN_LIS から作るので、そのあとで足す。ロンドンの PLACES_LOPT とは別の名前)
MAIN_LIS = MAIN_LIS.replace("PLACES_LDEP=%(dep)s;", "PLACES_LDEP=%(dep)s,PLACES_LXOPT=%(opt)s;") \
    .replace("PLACES_LARR.concat(PLACES_LCITY,PLACES_LDEP)", "PLACES_LARR.concat(PLACES_LCITY,PLACES_LDEP,PLACES_LXOPT)") \
    .replace("h:'リスボンから出発<small>チェックインから搭乗口まで</small>',snd:'lis'}};",
             "h:'リスボンから出発<small>チェックインから搭乗口まで</small>',snd:'lis'},\n opt:{p:PLACES_LXOPT,b:'🚋',h:'リスボンの寄り道<small>路面電車・展望台・ファド・ベレン・川</small>',snd:'lis'}};   /* 2026-12-17: 寄り道(onemap_data の branch)。通常の地図にも・チェックモードにも出る */")
assert 'PLACES_LXOPT=%(opt)s' in MAIN_LIS and 'opt:{p:PLACES_LXOPT' in MAIN_LIS

# ---------- 窓口の地図(線を引く): 多角形から 92x16 の陸地ビットマップを作る ----------
def wmap_rows():
    polys = [
     [(-168,66),(-160,70),(-141,70),(-125,70),(-95,72),(-82,69),(-62,60),(-56,52),(-66,45),(-70,42),(-76,35),(-81,30),(-80,25),(-84,30),(-90,30),(-97,26),(-97,20),(-90,21),(-87,21),(-83,10),(-78,8),(-80,8),(-86,12),(-92,15),(-105,20),(-110,24),(-114,31),(-117,32),(-124,40),(-124,48),(-135,58),(-150,60),(-165,60)],
     [(-55,60),(-45,60),(-20,70),(-20,80),(-60,82),(-72,78),(-55,66)],
     [(-80,8),(-72,12),(-62,10),(-50,0),(-35,-6),(-39,-15),(-48,-26),(-58,-35),(-65,-42),(-68,-52),(-72,-54),(-75,-48),(-73,-38),(-71,-28),(-70,-18),(-77,-12),(-81,-5),(-80,2)],
     [(-10,36),(-9,43),(-1,46),(-4,48),(8,54),(10,58),(5,62),(15,69),(30,71),(45,68),(60,70),(80,73),(110,77),(140,72),(170,70),(180,67),(165,60),(155,58),(140,52),(135,43),(128,35),(122,40),(121,30),(110,20),(106,10),(100,2),(98,10),(95,16),(90,22),(80,15),(77,8),(72,20),(67,25),(57,25),(52,27),(57,22),(52,15),(43,12),(35,28),(34,31),(27,37),(36,36),(30,36),(26,40),(23,36),(20,40),(13,38),(8,44),(3,43),(-2,37)],
     [(-17,21),(-10,30),(-6,36),(10,37),(20,32),(32,31),(35,28),(43,12),(51,12),(40,-2),(40,-15),(35,-25),(27,-34),(18,-34),(12,-18),(9,-1),(9,4),(-8,4),(-17,14)],
     [(114,-22),(122,-18),(130,-12),(137,-12),(142,-11),(146,-19),(153,-26),(150,-37),(141,-38),(130,-32),(115,-34)],
     [(130,31),(135,34),(140,36),(142,40),(141,45),(145,44),(142,38),(139,34),(131,33)],
     [(-5,50),(2,51),(0,58),(-6,58)],
    ]
    def inside(x, y, poly):
        c = False; n = len(poly)
        for i in range(n):
            x1, y1 = poly[i]; x2, y2 = poly[(i + 1) % n]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: c = not c
        return c
    rows = []
    for r in range(16):
        lat = 75 - (r + .5) * 130 / 16
        row = ''
        for c in range(92):
            lon = -180 + (c + .5) * 360 / 92
            row += '#' if any(inside(lon, lat, pg) for pg in polys) else '.'
        rows.append(row)
    return rows
WINJS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'window.js'), encoding='utf-8').read().replace('/*WMAP*/[]', json.dumps(wmap_rows())).replace('/*DESKROWS*/[]', json.dumps(window_data.desk_rows())).replace("/*DESKET*/''", json.dumps(window_data.DESK_ETICKET)).replace('/*REVLINES*/[]', json.dumps(window_data.rev_js(), ensure_ascii=False)).replace('/*PICK221*/null', json.dumps(pick221_data.js(), ensure_ascii=False)).replace('/*TOWN1228*/null', json.dumps(pick221_data.TOWN1228, ensure_ascii=False)).replace('/*OATH1221*/null', json.dumps(window_data.oath_js(), ensure_ascii=False))   # タスク188: 最初の賢者の字幕。タスク211: 逆再生をやめ、英文(声で読む)と字幕
WINCSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'window.css'), encoding='utf-8').read()
HERE = os.path.dirname(os.path.abspath(__file__))
import chk165_index
def _rd(n, main=None, city=None):
    t = open(os.path.join(HERE, n), encoding='utf-8').read()
    # タスク149: 変更点チェックのデータ(chk149_data.js)は check.js の中だけに組みこむ(通常モードでは check.js の先頭で return するので何も出ない)
    if n == 'check.js': t = t.replace('/*C149DATA*/', open(os.path.join(HERE, 'chk149_data.js'), encoding='utf-8').read())
    # タスク196: 滞在日・到着日の出発を断る場面の台詞・絵・声の対応(stayref_data.py)。trip.js の /*STAYREF_JSON*/null の1か所だけ
    if n == 'trip.js':
        import stayref_data
        assert t.count('/*STAYREF_JSON*/null') == 1
        t = t.replace('/*STAYREF_JSON*/null', json.dumps(stayref_data.payload(), ensure_ascii=False, separators=(',', ':')))
        import window_data as _wd1221
        assert t.count("/*MAP1221*/''") == 1
        t = t.replace("/*MAP1221*/''", json.dumps(_wd1221.MAP1221, ensure_ascii=False))   # 2026-12-21: 世界マップを渡す言葉(キング案のまま)
    # タスク165: 全都市・全場面インデックスのデータ(そのページの場所・台詞・出来事から機械的に作る。手書きの場面リストはない)
    if n == 'check.js' and main is not None:
        t = t.replace('/*CIDXDATA*/', 'var CIDX=' + chk165_index.build_index(main, city, json.loads(EVSLOTS_ALL)) + ';var CIDXCNT=/*CIDXCNT*/{};')
    return t
TRIPJS = None  # trip.js は _rd のあとで読む
def relay_url():
    # 中継のURLはここ1か所(tour-src/relay-url.txt)。空なら Azure は使わない。環境変数 KANPE_RELAY_URL はヘッドレス確認用
    u = os.environ.get('KANPE_RELAY_URL')
    if u is None:
        u = ''
        for ln in _rd('relay-url.txt').splitlines():
            ln = ln.strip()
            if ln and not ln.startswith('#'): u = ln; break
    u = u.strip().rstrip('/')
    if u and not re.match(r'^https://[A-Za-z0-9._:-]+(/[A-Za-z0-9._~/-]*)?$', u): raise SystemExit('relay-url が https の URL ではありません: ' + u)
    return u
def _og():
    return ORDER_GROUPS.items()
import voice_data, play_order, fr_data, event_data, doha_data, merchant_data, shop_data, letter_data
def pre_first(slots):   # 割りこみの一覧で pre=1 の枠を先頭へ(ほかの順は変えない)。同じ場所で同時に起きうるとき、pre=1 が先に出る(evGate は一覧の順に1つずつ出す)
    return [s for s in slots if s.get('pre')] + [s for s in slots if not s.get('pre')]
PLAY_ORDER = play_order.build(dict((c, [g for g in gs]) for c, gs in _og()), pre_first(lost_bag_data.SLOTS + fr_data.SLOTS + event_data.SLOTS + doha_data.SLOTS + merchant_data.SLOTS + shop_data.SLOTS), [d['id'] for d in data.D])   # タスク135: 場面の登場順(声の重なりの検査と割り当てに使う)
voice_data.save_order(PLAY_ORDER)
AZV_PAYLOAD, AZV_REP = voice_data.azv_payload(data.D, PLAY_ORDER)
AZV_PAYLOAD['ja'] = ja223.payload(set(dl[v]['sp'] for v in JA223_DONE if dl[v]['sp']) | {'desk_rtw'})   # タスク223: 日本語の声と話者の性別
VOICEJS = _rd('voice.js').replace("/*RELAY_URL*/''", json.dumps(relay_url())) + "\n" + _rd('azvoice.js').replace('/*AZV_MAP*/{sp:{},pitch:{},rate:{}}', json.dumps(AZV_PAYLOAD, ensure_ascii=False, separators=(',', ':'))) + "\n" + _rd('dvoice.js') + "\n" + _rd('ownvoice.js')   # 自分の声のお手本(試作): 端末に取り込んだ声パックだけを使う(通信なし)。タスク116: 賢者が声を預かる(端末の中だけ)
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'pm', 'deliverables'); os.makedirs(_p, exist_ok=True)
open(os.path.join(_p, '127-voice-speakers.md'), 'w', encoding='utf-8').write(voice_data.report_md(AZV_REP))
VOICECSS = _rd('voice.css')
DIAGJS = _rd('diag.js')
SPW = "SP.desk_rtw={pitch:1.05,m:[[trav({hair:'long'}),P(2,{o:'#143fb0',p:'#2a2a33',h:'#241a14'})]]};\n"

def rep(s, a, b, cnt=1):
    n = s.count(a)
    if n != cnt: raise SystemExit('PATCH MISS (%d!=%d): %s' % (n, cnt, a[:60]))
    return s.replace(a, b)

# ---------- タスク126: 都市マップ背景(実地理)。920×1610 の画像を加工せず、全体が入る大きさの盤面(縦横比固定)にして敷く ----------
# 画像は縦横比 0.5714。地図の枠(#map)を、使える領域にいっぱいに入る最大の 0.5714 の箱にそろえる(切り取らない・引き伸ばさない)。
# 場所ボタンは盤面の%座標なので、箱が画像と同じ縦横比なら、どの画面でも画像の同じ場所に乗る。読めない・その画面に画像がないときは今までの描画。
CMB_JS = r"""var CMB={f:__SPEC__,ims:{}};
function cityMapBg(){
 var f=CMB.f[MODE]||CMB.f['*']||null,cv=document.getElementById('mapbg'),ms=mapEl.style;
 ms.flex='';ms.width='';ms.height='';ms.alignSelf='';ms.marginTop='';ms.boxSizing='';
 if(cv)cv.style.background='';
 if(!f)return false;
 var im=CMB.ims[f];
 if(!im){im=CMB.ims[f]=new Image();im.onerror=function(){im.bad=1};im.onload=function(){if(G.view==='map')drawMapBg()};im.src=ARTBASE+f}
 if(im.bad||!im.complete||!im.naturalWidth)return false;
 var r=mapEl.getBoundingClientRect(),bw=mapEl.offsetWidth-mapEl.clientWidth,bh=mapEl.offsetHeight-mapEl.clientHeight;
 if(!r.width||!r.height)return true;
 var asp=im.naturalWidth/im.naturalHeight,w=r.width-bw,h=w/asp,ah=r.height-bh;
 if(h>ah){h=ah;w=h*asp}
 w=Math.floor(w);h=Math.round(w/asp);
 ms.boxSizing='content-box';ms.flex='none';ms.width=w+'px';ms.height=h+'px';ms.alignSelf='center';ms.marginTop='auto';
 if(!cv){cv=document.createElement('canvas');cv.id='mapbg';cv.style.cssText='position:absolute;left:0;top:0;width:100%;height:100%;image-rendering:pixelated;z-index:0;pointer-events:none';mapEl.insertBefore(cv,mapEl.firstChild)}
 cv.width=1;cv.height=1;
 cv.style.background="url('"+ARTBASE+f+"') 0 0/100% 100% no-repeat";
 cv.style.imageRendering=(w*(window.devicePixelRatio||1)>=im.naturalWidth)?'pixelated':'auto';
 return true}
"""
# ---------- タスク198: 都市ごとの1枚の地図(道型UI)。到着/街/出発のタブをやめ、全スポットを1枚の地図に置く(tour-src/onemap.js・onemap_data.py) ----------
import onemap_data
def school_patch(o, page, modes_of):
    """タスク208: 英語スクール(先生チェンジ)。そのページの都市に、スクールの場所・先生の場面の絵・入口(enterPlace)・夜の問いを足す。ナイロビは既存の英会話カフェ(eikai)を使う"""
    import teacher_data
    here = [c[0] for c in teacher_data.CITIES if c[2] == page]
    pay = teacher_data.payload(ROOT)
    pay['here'] = here
    modes_of['sch'] = [place('%sschool' % c, '英語スクール', 'cafe', 50, 50, '🏫', [], []) for c in here if c != 'nbo']
    js = _rd('school208.js').replace('/*SCH208DATA*/null', json.dumps(pay, ensure_ascii=False, separators=(',', ':')))
    js += "\ntry{SCH208.init()}catch(e){}"
    import cafe242_data   # タスク242: ルルの案内・英会話カフェのメニュー/レッスン・その国のカフェ(cafe242.js)
    js += "\n" + _rd('cafe242.js').replace('/*CAF242DATA*/null', json.dumps(cafe242_data.payload(page), ensure_ascii=False, separators=(',', ':'))) + "\ntry{CAF242.init()}catch(e){}"
    import stalk_data   # 知らない人との雑談・フリートーク(地元のカフェ2回目から)・再訪の任意会話・きっかけ帳(stalk.js)
    js += "\n" + _rd('stalk.js').replace('/*STALKDATA*/null', json.dumps(stalk_data.payload(page), ensure_ascii=False, separators=(',', ':'))) + "\ntry{STALK.init()}catch(e){}"
    import enc1220_data   # 2026-12-20: ルル呼び出しの出来事のうち、カール以外の回(友達とばったり・知らない人の声かけ)。enc1220.js
    import walk1222_data   # 2026-12-22: 知らない人・友達の「横から歩いて登場」(walkin1222.js)。ENC より先に入れる(ENC が WK1222 を使う)
    js += "\n" + _rd('walkin1222.js').replace('/*WK1222DATA*/null', json.dumps(walk1222_data.payload(), ensure_ascii=False, separators=(',', ':'))) + "\ntry{WK1222.init()}catch(e){}"   # ENC.init より先(場面の始まり・絵・文字・▶の入口に重ねる。ENC の差しこみが外側に来る)
    import arr1222_data   # 2026-12-22夜: 到着場面の「その国の人の層」(arr1222.js。ARTframe が ARR1222.push を呼ぶ)
    js += "\n" + _rd('arr1222.js').replace('/*ARR1222DATA*/null', json.dumps(arr1222_data.payload(), ensure_ascii=False, separators=(',', ':')))
    js += "\n" + _rd('enc1220.js').replace('/*ENCDATA*/null', json.dumps(enc1220_data.payload(), ensure_ascii=False, separators=(',', ':'))) + "\ntry{ENC.init()}catch(e){}"
    js += "\n" + _rd('shop1221.js')   # 2026-12-21夜: ナイロビ市場の店番で、店の人の頼みのあとに気持ちの選択肢(日本語・文字だけ)
    if '.ftbox{' not in o:   # タスク247(キング実機 2026-12-15): 都市の英語スクールのフリートークは freetalk.css が入っておらず、Bye が左上に小さく・自分の声の文字が小さく出ていた。ナイロビ(tour/index.html)以外にも入れる
        o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + _rd('freetalk.css'))
    o = rep(o, "(G.scene.d&&(G.scene.d.freetalk||G.scene.d.camp78))", "(G.scene.d&&((G.scene.d.freetalk&&!G.scene.d.cafe242)||G.scene.d.camp78))")   # タスク242: 英会話カフェ(あいさつ・レッスン)では、紫色の聞き返しを残す(フリートークの最中は今までどおり出さない)
    o = rep(o, "function enterPlace(id){var pl=PBY[id];", "function enterPlace(id){var pl=PBY[id];if(pl&&pl.school&&typeof SCH208!=='undefined'){SCH208.open(pl);return}")
    o = rep(o, "if(pl.hub){enterHub(pl);return}startVid(pl,pickV(pl),null)}", "if(pl.hub){if(typeof STALK!=='undefined'&&STALK.place(pl))return;enterHub(pl);return}if(typeof STALK!=='undefined'&&STALK.place(pl))return;startVid(pl,pickV(pl),null)}")   # 再訪(2回目から)の任意会話: ルルが「見て回る?」と聞く(stalk.js)   # タスク208: スクールの入口(先生を選ぶ)
    return rep(o, "\nvar phoQ", "\n" + js + "\nvar phoQ")
def apt_patch(o, page, modes_of):
    """2026-12-17 空港イベント: 都市の寄り道2か所(MODES.apt)・場面の絵(既存の ART のキーを借りる)。台本は apt_<都市>.py。必須の進行・クリアには入れない"""
    import apt_data
    code = [c for c in apt_data.CODES if apt_data.PAGE[c] == page]
    pl = apt_data.places(code[0]) if code else []
    if not pl: return o
    modes_of['apt'] = pl
    am = apt_data.art_map(code[0])
    import citybg1223_data; am.update(citybg1223_data.vids(code[0]))   # 2026-12-23: 9都市の平面の背景(art.js の CITYBG1223 と同じ表)
    js = ("(function(){var A=%s,M=%s,X=%s;A.forEach(function(p){PBY[p.id]=p});"
          "X.forEach(function(m){try{var b=ART[m[1]],s=null,k;for(k in ART){var q=ART[k];if(q&&q.dep&&q.dep.npcS&&q.dep.npcS[m[2]]&&typeof q.dep.npcS[m[2]]==='object'&&(k===m[3]||!s)){s=q.dep.npcS[m[2]];if(k===m[3])break}}"
          "if(!b||!s)return;var o=JSON.parse(JSON.stringify(b)),bn=b.dep&&b.dep.npcS,f=bn&&Object.keys(bn)[0],np=JSON.parse(JSON.stringify(s));"
          "if(f&&bn[f]&&typeof bn[f]==='object'){np.x=bn[f].x;np.by=bn[f].by}if(m[4]){for(k in m[4])np[k]=m[4][k]}o.dep.npcS={};o.dep.npcS[m[2]]=np;ART[m[0]]=o}catch(e){}});"
          "MODES.apt={p:A,b:'✈',h:'%sの空港<small>お店・街への行き方・出発前</small>',snd:MODES.arr.snd};"
          "var f0=artIdFor;artIdFor=function(S){if(S&&S.hub&&S.pl&&S.pl.hub1220&&S.pl.menu&&S.pl.menu[0])return artIdFor({vid:S.pl.menu[0][1],pl:S.pl});var v=String(S&&S.vid||'');return M[v]||f0(S)};"
          # 2026-12-20 キング「地図の項目は全部行ける場所だけ」: 出発前の出来事(ゲートの変更など)は丸にせず、起きる場所の▶選択に入れる(apt_data.MERGE)。
          # もとから▶の場所(ドーハのゲート)は行を足す。そうでない場所は、いつもの場面と出来事の2行の▶にする(ハブの画面の絵は、いつもの場面の絵)
          "var MG=%s;MG.forEach(function(g){var P=PBY[g.into];if(!P)return;if(P.hub&&P.menu){P.menu.push([g.ev,g.v[0]]);return}"
          "var d0=DLG[P.v[0]]||{};P.hub=true;P.hubMap=1;P.hubBg=d0.bg||'room';P.hubHero='blue';P.hubEn=g.en;P.hubMsg=P.name;P.hub1220=1;P.menu=[[g.main,P.v[0]],[g.ev,g.v[0]]]});"
          "var eh0=enterHub;enterHub=function(pl){if(pl&&pl.hub1220){try{pl.menu[0][1]=pickV(pl)}catch(e){}}return eh0.apply(this,arguments)}})();"
          % (J(pl), J(am), J(apt_data.art_mix(code[0])), apt_data.CITY_JA[code[0]], J(apt_data.merges(code[0]))))
    hall = apt_data.hall(code[0])
    if hall:   # 2026-12-25 キング: ドーハの到着ホールは、入ると▶で3つ(カラクの店・SIMのブース・メトロの駅)から選ぶ
        js += "\n" + _rd('hall1225.js').replace('/*HALL1225*/null', J(hall))
        o = rep(o, "if(window.__lob241&&plh.id==='hsong')first=__lob241.first(plh);", "if(window.__lob241&&plh.id==='hsong')first=__lob241.first(plh);if(typeof HALL1225!=='undefined'&&HALL1225&&HALL1225.is(plh))first=HALL1225.first(plh);")
    o = rep(o, "if(window.__lob241&&plh.id==='hsong')first=__lob241.first(plh);", "if(window.__lob241&&plh.id==='hsong')first=__lob241.first(plh);if(plh.first1228!=null){first=plh.first1228;plh.first1228=null}")   # 2026-12-28: 寄り道の行のあと、本編の行を選んだ形でもどる(onestop1228.js)
    return rep(o, "\nvar phoQ", "\n" + js + "\nvar phoQ")
def onemap_patch(o, page, modes_of):
    modes_of = dict(modes_of)
    o = school_patch(o, page, modes_of)
    o = apt_patch(o, page, modes_of)
    mo = dict((k, [p['id'] for p in v if 'x' in p]) for k, v in modes_of.items())
    cfg = onemap_data.config(page, mo)
    if cfg['maps'] and any(m.get('inh') for m in cfg['maps']):   # 2026-12-25: ホテルの丸は、場面へ直接入らず、ホテルの中を選ぶ画面へ(hotel1225.js)
        o = rep(o, "if(pl.hub){if(typeof STALK!=='undefined'&&STALK.place(pl))return;enterHub(pl);return}", "if(pl.hin&&typeof HOTEL1225!=='undefined'&&HOTEL1225){enterHub(pl);return}if(pl.hub){if(typeof STALK!=='undefined'&&STALK.place(pl))return;enterHub(pl);return}")
        o = rep(o, "plh=G.scene&&G.scene.pl;\n", "plh=G.scene&&G.scene.pl;\n if(typeof HOTEL1225!=='undefined'&&HOTEL1225&&HOTEL1225.menu(plh))return;\n")
    js = _rd('onemap.js').replace('/*OMCFG*/null', json.dumps(cfg, ensure_ascii=False, separators=(',', ':'))).replace("/*OMCSS*/''", json.dumps(_rd('onemap.css'), ensure_ascii=False))
    js += "\nif(OM198){try{refreshCityBtn();if(G.view==='map'){buildMap();refreshMap();placeWalkers(G.at,true)}}catch(e){}}"
    js += "\n" + hotel1225_js(page, modes_of)   # 2026-12-25: ホテルの中を選ぶ画面(同じホテルの中の場所を、地図では1つにまとめる)
    js += "\n" + _rd('onestop1228.js').replace("/*ONECITY*/''", "'" + ('' if page == 'tour' else page) + "'")   # 2026-12-28(キング実機): 1か所は1回で終わる
    if page != 'tour': o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}", "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(ONE1228.depEnd(S))return;")
    js += "\n" + pocketmap_js()   # ルルのポケットの世界マップ(キング 2026-12-20)。ナイロビと14都市。ポケット🎒の中、設定には入れない
    js += "\n" + itemget_js()   # アイテムを手に入れた時の画面(キング 2026-12-29)
    js += "\n" + verbcompass_js()   # 動詞のコンパス(キング 2027-01-02)。IGET と PKMAP のあとに置く
    return rep(o, "\nvar phoQ", "\n" + js + "\nvar phoQ")
def hotel1225_js(page, modes_of):
    """2026-12-25(キング実機指摘): 地図で離れていたホテルの中の場所を、ホテルの丸から選ぶ。その都市に該当する場所がなければ空"""
    import hotel1225_data as h
    if page not in h.HOTELS: return ''
    h.check(page, dict((p['id'], p['v']) for v in modes_of.values() for p in v))
    d = {'h': h.HOTELS[page], 't': h.TEXT}
    return _rd('hotel1225.js').replace('/*HOTEL1225*/null', json.dumps(d, ensure_ascii=False, separators=(',', ':')))
def itemget_js():
    import itemget1229_data as ig
    return _rd('itemget1229.js').replace('/*ITEMGET*/null', json.dumps(ig.js(), ensure_ascii=False, separators=(',', ':')))
def verbcompass_js():
    import verbs0102_data as vd
    return _rd('verbcompass0102.js').replace('/*VERBS*/null', json.dumps(vd.js(), ensure_ascii=False, separators=(',', ':')))
def pocketmap_js():
    # 陸の形は 世界マップ(world/index.html・手書き)の LAND をそのまま使う(1か所の正本)
    _w = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
    _i = _w.index("var LAND='"); _j = _w.index("';", _i)
    _land = _w[_i + len("var LAND='"):_j]
    if _land.count('<polygon') < 10 or "'" in _land: raise SystemExit('PATCH MISS (pocketmap LAND)')
    return _rd('pocketmap.js').replace("/*PKLAND*/''", "'" + _land + "'")
OM_CODE = {'doha': 'doh', 'rovaniemi': 'rvn', 'athens': 'ath', 'rome': 'rom', 'zurich': 'zur', 'frankfurt': 'fra', 'honolulu': 'hon', 'sydney': 'syd',
           'singapore': 'sin', 'newyork': 'nyc', 'lisbon': 'lis', 'london': 'lon', 'bangkok': 'bkk'}
def citymap_patch(o, spec):
    """spec: 画像のファイル名(全モード共通)か、{MODE: ファイル名}。ファイルがないモードは今までの描画"""
    if isinstance(spec, str): spec = {'*': spec}
    return rep(o, "function drawMapBg(){\n var cv2=", CMB_JS.replace('__SPEC__', json.dumps(spec)) + "function drawMapBg(){\n if(cityMapBg())return;\n var cv2=")
SNOTE_OLD = '<p class="snote">音声は 保存も 送信も しません。発音の きろくは この端末の中だけに のこります。</p>'
# 2026-12-25(キング「この文で決まり」=同意の画面v3。前は v2): 声と文字の行き先を全部書く(タスク238の短い説明と置きかえ)。同意の1枚(voice.js の CONSENT1224)と同じ中身。
SNOTE_NEW = ('<p class="snote">ふだんの発音の声は、ブラウザの会社のしくみで文字にします（ChromeはGoogleへ送られます。ほかのブラウザは、その会社へ送られることがあります）。'
             '宣言の声も、Microsoftにつながらないときは同じです。'
             '店員やルルの台詞、AIの返事、友だちの手紙、会話で直した英文の文字は、声を作るためにMicrosoftへ送ります。「ルル・あいての こえ」を0にすると、この文字は送りません。'
             'カフェ・英語スクール・街角の自由な会話で話した文字と、友だちの手紙に使う記録は、AI（Cloudflare）へ送ります。'
             '発音の記録、水晶の録音、はじめと終わりを比べる声は、この端末の中だけに置きます。</p>'
             '<p class="pvln"><a href="/*PVURL*/" target="_blank" rel="noopener">プライバシーポリシー</a></p>')   # 2026-12-26(キング OK): ポリシーの入口。せっていのいちばん下

# 機内アナウンスで読んだ声(タスク048)は、その便のあいだだけ端末の中に置く(ナイロビ tour/ だけ。画面に「録音」などの言葉は出さない)
SNOTE_TOUR = SNOTE_NEW.replace('この端末の中だけに置きます。', 'この端末の中だけに置きます。機内アナウンスで読んだ声も、その便のあいだだけ端末に置いて、便が終わると消します。')
assert SNOTE_TOUR != SNOTE_NEW
def trip_patches(o, page):
    """タスク030: 旅の骨組み(DAY・券の束・記録)を、場面のあと・場所の鍵・タブの鍵につなぐ"""
    tj = _rd('trip.js')
    _tz = re.search(r"timeZone:'([A-Za-z/_]+)',hour:'2-digit'", o).group(1)   # タスク117: 場所×時間帯(tod.js)も、その国の現地時刻で判定する
    tj += "\n" + _rd('tod.js').replace('__TZ__', _tz)
    o = rep(o, "function storeSave(){", tj + "\nTRIP.setPage('" + page + "');TRIP.hooks.say=function(t){try{setMsgInstant(t,'LULU')}catch(e){}};TRIP.hooks.at=function(){try{return G.at}catch(e){return null}};TRIP.hooks.sndBack=function(){try{return G.view==='map'?(MODES[MODE].snd||null):(G.snd||null)}catch(e){return null}};   /* 187: 海の日の場面(trip.js)が終わったとき、いまの画面の音楽へ戻す */TRIP.hooks.sparta=function(){try{if(!window.__CHK)TRIP.spartaDone(function(){})}catch(e){}};   /* 174: スパルタの日にフォニックス画面(旧・強化合宿)は開かない(入口の廃止)。その日は朝の1枚のあと夜の1枚で終わる。202: チェックモードからも合宿を呼ばない(チェックモードは旅の骨組みを動かさないので何もしない) */TRIP.hooks.ui=function(){try{if(G.view==='map'&&typeof refreshMap==='function')refreshMap()}catch(e){}};TRIP.hooks.depart=function(){try{var p=MODES.dep&&MODES.dep.p&&MODES.dep.p.filter(function(q){return !placeSeen1228(q)})[0];if(!p){if(MODES.dep&&MODE!=='dep')setMode('dep');return}   /* 2026-12-28: まだの場所の最初へ。前は、済んでいても毎回チェックインに入り直していた。全部済みなら地図のまま(🌏 が光る) */if(typeof OM198!=='undefined'&&OM198&&OM198.on()&&OM198.idx(p.id)>=0)OM198.tap(p.id);else if(MODE!=='dep')setMode('dep')}catch(e){}};   /* 210: 「次の国へ」を選んだ・出発の日の朝: 出発のまだのスポットの最初へ歩いて入る */TRIP.hooks.mode=function(k){try{if((k==='stay'||k==='hret')&&typeof MODES!=='undefined'&&MODES.stay&&MODE!==k)setMode(k)}catch(e){}};   /* 058: 滞在の日(市場・サファリ)の朝の1枚を開いたら、「滞在」タブへ移る。ほかの日は今までどおり(タブは自分で選ぶ) */\nfunction storeSave(){")
    # 場面の昼夜は 旅の中の現地時刻(タスク032 / 020-3)。nightNow(音)と dohNight(ドーハの外の絵)の「いまの時」を TRIP.hourNow に通す。旅の外は本当の時計のまま
    o, n = re.subn(r"var h=\+new Intl\.DateTimeFormat\('en-GB',\{timeZone:'([A-Za-z/_]+)',hour:'2-digit',hourCycle:'h23'\}\)\.format\(new Date\(\)\);",
                   lambda m: "var h=TRIP.hourNow('" + m.group(1) + "');", o)
    if n != 1: raise SystemExit('PATCH MISS (hourNow %s: %d)' % (page, n))
    # 場面が終わったあと: 券・お金・夜の1枚(続きは コールバックで)
    o = rep(o, "storeSave();worldSync();\n if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}",
            "storeSave();worldSync();\n (window.__CHK?function(a,c){c()}:TRIP.afterScene)(S,function(){if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}")
    # タスク210: 設定の記録帳に「いつ閉じても続きから」の1行(終了ボタンは作らない=自動セーブ)
    # 2026-12-22(キング決定): 街の 🌏 は ルルのポケットの世界マップ(PKMAP)を開く。次の区間へ出る入口(搭乗ゲート)は、その世界マップの中の「✈ 搭乗ゲートにいく」
    o, n = re.subn(r"location\.href='((?:\.\./)+world/\?map=1)'(?=(\}\);\$m|\);$|\}\);return b\}|\}\);\n))", r"openWorld1222('\1')", o, flags=re.M)
    if n != 2: raise SystemExit('PATCH MISS (1222 world button %s: %d)' % (page, n))
    o = rep(o, "function mkWorldBtn(){", "function openWorld1222(u){if(typeof PKMAP!=='undefined'&&PKMAP.open)PKMAP.open({gate:u});else location.href=u}\nfunction mkWorldBtn(){")
    _s5 = "var s5=sSec('ルルのポケット');"
    if o.count(_s5) != 1: raise SystemExit('PATCH MISS (210 autosave note %s)' % page)
    o = o.replace(_s5, _s5 + "s5.appendChild(el('div','tt','じどうセーブ：いつ とじても、つづきから はじめられます'));" + OLDMAP1222)
    o = rep(o, "function closeSettings(){$m('setView').hidden=true;", "function closeSettings(){$m('setView').hidden=true;try{FT.hold(0)}catch(e){}")   # 2026-12-25: 閉じたら、自由な会話の続きへ
    # 場所の鍵・タブの鍵
    o = rep(o, "function lockedPlace(id){if(MODE!=='arr'&&MODE!=='dep')return false;",
            "function placeSeen1228(p){return p.v.some(function(v){return save.seen[v]>0||TRIP.alt1228(v).some(function(w){return save.seen[w]>0})})}   /* 2026-12-28: 同じ丸の中の場面は、どれか1つで済み(trip.js の ALT1228) */\nfunction lockedPlace(id){if(window.__CHK)return false;if(TRIP.lockedPlace(id))return true;if(MODE!=='arr'&&MODE!=='dep')return false;")
    o = rep(o, "if(PLACES[k].id===id)return false;if(!PLACES[k].v.some(function(v){return save.seen[v]>0}))return true}", "if(PLACES[k].id===id)return false;if(!placeSeen1228(PLACES[k]))return true}")
    o = rep(o, "b.dataset.m=k;b.addEventListener('click',function(){",
            "b.dataset.m=k;b.addEventListener('click',function(){if(G.view==='map'&&MODE!==k&&!window.__CHK&&TRIP.lockedMode(k)){if(TRIP.refuseTab&&TRIP.refuseTab(k))return;try{Snd.jingle('buzz')}catch(e){}return}")
    # タスク202(キング決定 2026-12-12「消してほしい、テストは本番の見た目をみたいから」): 地図の下の大きな合宿ボタン(boothBtn)は、チェックモードにも出さない。ボタンの絵(HTML)・更新・クリックを全部外す
    o = rep(o, "function refreshBoothBtn(){var n=boothCount();$m('boothBtn').textContent='✈ 強化合宿 ・ 言えなかった単語 '+n+'語'}\n$m('boothBtn').addEventListener('click',function(){if(G.view==='map')startCamp()});",
            "function refreshBoothBtn(){}   /* 202: 地図の合宿ボタンは無い */")
    o = rep(o, '    <button id="boothBtn" class="boothbtn" type="button">✈ 強化合宿</button>\n', '')
    # スパルタ時間(タスク032 / 020-8): 強化合宿(マップから入るもの)を終えたら、スパルタの日はその日が終わる。ふつうの日は何も起きない
    o = rep(o, "location.href='../guam/#w=1';return}showMap();return}\n G.camp={scene:G.scene,ti:G.ti,sp:speaker,lt:luTalk};G.sid++;clearTimers();G.view='scene';$m('sceneView').hidden=false;Snd.go(G.snd||null);campDone()}",
            "location.href='../guam/#w=1';return}showMap();if(!P.sample)TRIP.spartaDone(function(){});return}\n G.camp={scene:G.scene,ti:G.ti,sp:speaker,lt:luTalk};G.sid++;clearTimers();G.view='scene';$m('sceneView').hidden=false;Snd.go(G.snd||null);campDone()}")
    return o


def chat_js(code, base):
    # 世界の友達とスマホチャット(タスク123)。art_js の後ろ(artIdFor が定義されたあと)に置く
    o = _rd('chat.js').replace('FRDATA_JSON', json.dumps(fr_data.chat_data(), ensure_ascii=False)).replace('FRPAGE_ID', code).replace('FRBASE_PATH', base)
    lp = letter_data.payload(); lp['hotel'] = dict((letter_data.vid(pg), h[1]) for pg, h in letter_data.HOTEL.items())
    return o + "\n" + _rd('letters.js').replace('LETTERS_JSON', json.dumps(lp, ensure_ascii=False, separators=(',', ':')))   # タスク148: 友達からの手紙(chat.js のあと。FR・FRD・FRPAGE を使う)
def frm(d, code):
    d = dict(d); d.update(fr_data.page_scenes(dl, code)); d.update(letter_data.page_scenes(dl, code)); return d

def sub(pref): return dict((k, v) for k, v in dl.items() if k.startswith(pref))
KBASE = "K.fountain=K.hall;K.safari=K.ahlan;K.marina=K.s34;K.beach=K.costa;"
# 2026-12-17: 移動音(Snd の中に入れる版。音を出す口は Snd の AC・master・on。音量は「おんがく」のつまみ(PREF.bgm)に合わせる)
MOVESND_SND = _rd('movesnd.js') + ("\nvar MOVE241=makeMove241({ac:function(){return on?(AC||(init()?AC:null)):null},out:function(){return master},on:function(){return on},"
    "vol:function(){var b=70;try{if(typeof PREF!=='undefined'&&PREF&&typeof PREF.bgm==='number')b=PREF.bgm}catch(e){}return Math.max(0,Math.min(1.5,b/70))}});\n")
REC = "b.appendChild(s4);\n $m('setView').hidden=false;"
# 2026-12-22(キング決定): 古い世界マップ画面をなくしたので、そこにしか無かった入口(チケットを みる・しゅっぱつ準備する・タイトルに もどる)を街の ⚙ へ移す
OLDMAP1222 = ("(function(){var wb=/\\/tour\\/[^\\/]+\\/(index\\.html)?$/.test(location.pathname)?'../../world/':'../world/';"
    "function mk(id,t,f){var x=el('button','btn sub',t);x.type='button';x.id=id;x.addEventListener('click',f);s5.appendChild(x)}"
    "if(TRIP.inTrip())mk('setBundle','チケットを みる',function(){closeSettings();TRIP.bundle({},function(){})});"
    "mk('setPrep','しゅっぱつ準備する',function(){location.href=wb+'#set'});"
    "mk('setTitle1222','タイトルに もどる',function(){location.href=wb})})();")
def record(label, memo=False):
    mm = ("var mq=memoLoad();if(mq.length)s5.appendChild(el('div','tt','つぎの たびの メモ：'+mq.join(', ')));" if memo else '')
    return ("b.appendChild(s4);voiceSetSection(b);\n var s5=sSec('ルルのポケット');s5.appendChild(el('div','tt','えらんだ チケット：'+(save.ticket==='star'?'Star Alliance':save.ticket==='ow'?'oneworld':'まだ えらんでいない')));"
            "if(save.keep&&save.keep.hnd1)s5.appendChild(el('div','tt',(save.seen&&save.seen.hnd_return>0?'かえした':'ひろった')+' わすれもの：あおい しっぽの きの ひこうき'));var dn=0;TOUR_IDS.forEach(function(k){if(save.seen[k]>0)dn++});s5.appendChild(el('div','tt','" + label + "の かいわ：'+dn+' / '+TOUR_IDS.length));" + mm + "b.appendChild(s5);CRED1226(b);if(typeof AIRP!=='undefined')AIRP.section(b);try{FT.hold(1)}catch(e){}\n $m('setView').hidden=false;")   # 2026-12-25: AIの返事・手紙を知らせる(せっていのいちばん下。aireport1225.js)。開いているあいだは自由な会話を止める
# ---- 場面の部品(ナイロビ・ドーハ共通) ----
# 分かれ目(opts)・相手の言い分け(by)・持ち越しの差しかえ(vr)・あとの一言(rep)・自動で始まる場面(auto)・単語バトルに入らない場面(win/ev)
# ---- タスク190: GO！(同じ場所の2回目以降は出さない)と、場面の入りの地の文(設定で日本語／英語だけ) ----
#   save.go = {場所の id: 1}(旅のセーブへの足し算。「はじめから」でセーブごと消える)。設定 PREF.intro = 0 日本語 / 1 英語だけ(kd_prefs_v1 の数値1つ)。
#   英語だけ: 日本語の字を含む地の文は出さない(英語の地の文・看板・台詞はそのまま)。看板の無い場面も、代わりの英語は足さず、無言で始める。
GO190_JS = r"""/* タスク190 */
var C190=(function(){var m=/\/tour\/([a-z]+)\//.exec(location.pathname);return m?m[1]:'nbo'})();   /* 都市ページごと(同じ場所の id が別の都市でも使われるため、都市を頭につける)。tour/ はナイロビ */
var GO190={key:function(S){var k=S&&(S.goKey||(S.pl&&S.pl.id));return k?C190+':'+k:''},
 skip:function(S){try{var k=GO190.key(S);return !!(k&&save.go&&save.go[k]===1)}catch(e){return false}},
 mark:function(S){if(S)S.go1217=1;try{var k=GO190.key(S);if(!k)return;if(!save.go||typeof save.go!=='object')save.go={};if(save.go[k]!==1){save.go[k]=1;storeSave()}}catch(e){}}};
if(PREF.intro!==1)PREF.intro=0;
var JP190=/[぀-ヿ㐀-鿿]/,I190=null;
/*EN0102*/
function INTRO190(t){return ((PREF.intro===1||en0102())&&t&&JP190.test(t))?'':t}
function intro190On(raw){I190={sid:G.sid,raw:raw}}
function intro190Off(){I190=null}
function intro190Refresh(){if(!I190||G.sid!==I190.sid||G.view!=='scene'||!G.scene)return;setMsgInstant(INTRO190(I190.raw),'')}"""
assert GO190_JS.count('/*EN0102*/') == 1
GO190_JS = GO190_JS.replace('/*EN0102*/', _rd('enonly0102.js'))   # 2027-01-02: ドーハから先は英語だけ
SHARED = [
 ("var lb=el('span','lab',blind?'':'カンペ');", "var lb=el('span','lab',blind?'':en0102()?'Your line':'カンペ');"),
 ('<span class="setlbl" aria-hidden="true">せってい</span>', '<span class="setlbl" aria-hidden="true">\'+(en0102()?\'Settings\':\'せってい\')+\'</span>'),
 ("if(n.n&&L[i+1]&&L[i+1].y){T.push({npc:n.n,npcJp:n.jp,cue:L[i+1].y,cueJp:L[i+1].jp});i+=2}",
  "if(n.n&&L[i+1]&&L[i+1].y!==undefined){var Y=L[i+1];T.push({npc:n.n,npcJp:n.jp,cue:Y.y,cueJp:Y.jp,by:n.by,vr:n.vr,cueBy:Y.cueBy,opts:Y.opts,diag:Y.diag,dp:Y.dp,df:Y.df,dl:Y.dl,di:Y.di,rep:Y.rep,route:n.route,stp:n.stp,cx:n.cx,fork:Y.fork,cards:Y.cards,ck:Y.ck,feel:Y.feel,kj:Y.kj,rl:Y.rl,dw:n.dw,slow:n.slow,nh:n.nh,todN:n.tod,todY:Y.tod,fast:n.fast,nk:Y.nk,lu:n.lu});i+=2}"),
 (" clearPanel();G.phase='npc';var S=G.scene,T=S.turns[G.ti];\n if(T.ctx)applyCtx(T.ctx);",
  " clearPanel();G.phase='npc';var S=G.scene,T=S.turns[G.ti];\n"
  " if(T.vr&&!T.vd){T.vd=1;for(var vi=0;vi<T.vr.length;vi++){var vv=T.vr[vi];if(window.__CHK||save.seen[vv.s]>0){T.npc=vv.n;T.npcJp=vv.jp;if(vv.y){T.cue=vv.y;T.cueJp=vv.yjp}break}}}\n"
  " var bv=T.by&&S.pick&&T.by[S.pick];if(bv){T.npc=bv.n;T.npcJp=bv.jp}var cv=T.cueBy&&S.pick&&T.cueBy[S.pick];if(cv){T.cue=cv.y;T.cueJp=cv.jp}\n"
  " if((T.todN||T.todY)&&!T.todd){T.todd=1;TOD.turn(T)}\n"
  " if(T.route!=null){var rn0=S.rn||0,rf0=S.rf||0;S.rf=S.rt!=null?Math.min(rn0,rf0+Math.floor((t-S.rt)/.8)):rn0;S.rn=T.route;S.rt=t;if(typeof winRouteSound==='function')winRouteSound(S.rf,S.rn)}\n"
  " if(T.stp!=null)S.stp=T.stp;\n"
  " if(T.dw&&!T.dts)T.dts=Date.now();\n"
  " if(T.ctx)applyCtx(T.ctx);"),
 ("var T=G.scene.turns[G.ti],toks=parseCue(T.cue);clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;",
  "var T=G.scene.turns[G.ti];if(T.opts&&!T.pk){(T.feel?feelOpts:T.cards?cardsTurn:T.fork?forkOpts:((G.scene.d.ev||typeof winOpts!=='function')?evOpts:winOpts))(T);return}var toks=parseCue(T.cue);clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;"),
 ("function advance(){\n",
  "function advance(){\n if(!G.camp){var D0=G.scene.turns[G.ti];if(D0&&D0.rep&&!D0.repd){D0.repd=1;G.phase='rep';stg197(D0.rep.n,D0.rep.who||whoNow(),function(t,cb){(paRep(G.scene,D0.rep)?paSay:(D0.rep.who==='Lulu'?sayLulu:sayNpc))(t,.95,G.scene.pitch,cb)},function(){later(gap213('rep',450),advance)});return}\n"
  " if(D0&&D0.pay&&!D0.payd){D0.payd=1;payStart(D0.pay,advance);return}}\n"),
 ("G.phase='pass';G.tries=0;var th=", "G.phase='pass';G.tries=0;dreamPass();var th="),
 ("G.tries++;\n if(G.tries>=3){if(G.camp){G.phase='assist'", "G.tries++;\n if(dreamGiveUp())return;\n if(G.tries>=3){if(G.camp){G.phase='assist'"),
 ("setMsgInstant('Clear!  ぜんぶ いえた！',whoNow());later(2000,startWords)",
  "var W0=G.scene.d&&(G.scene.d.win||G.scene.d.ev||G.scene.d.conv);var PR0=(typeof grow1222Praise==='function')?grow1222Praise():null;var UQ=G.scene.u212q;setMsgInstant(G.scene.d.dream?'Good night.':PR0?PR0:(W0||UQ)?'Clear!':'Clear!  ぜんぶ いえた！',PR0?'Lulu':whoNow());var NX0=G.scene.d.reveal?startReveal:W0?(typeof FT!=='undefined'&&G.scene.d.freetalk?FT.end:G.scene.d.rule?rule1226:finishScene):startWords;if(PR0&&typeof grow1222Hold==='function')grow1222Hold(PR0,NX0);else later(W0&&!UQ?1300:2000,NX0)"),   # 2026-12-22夜: ルルの一言(PR0)は、声が終わってから少し置いて(またはタップで)次へ(grow1222.js の grow1222Hold)
 ("if(!G.scene||G.phase==='idle'||G.phase==='words'||G.phase==='reveal'||G.phase==='inter'||G.phase==='hub')return;",
  "if(!G.scene||G.phase==='idle'||G.phase==='words'||G.phase==='reveal'||G.phase==='inter'||G.phase==='hub'||G.phase==='sample'||G.phase==='pay')return;"),
 # 英会話カフェの5分自由会話(タスク073): 自由会話の最中に ✕ を押したら、先生が「バイバイ」に返してから出る(それ以外は今までどおり、すぐ出る)
 ("$m('exitBtn').addEventListener('click',function(){showMap()});", "$m('exitBtn').addEventListener('click',function(){if(typeof FT!=='undefined'&&FT.exit())return;showMap()});"),
 # 場所×時間帯(タスク117): ハブの案内の英文と選択肢の行き先を、いまの時間帯で決める(表のない場所は現行のまま)
 ("if(plh.hubEn){msgText.textContent=plh.hubEn;say(plh.hubEn,.9,1)}",
  "var he=TOD.hubEn(plh);if(he){msgText.textContent=he;say(he,.9,1,null,plh.id==='sage'?'sage':undefined)}"),
 ("plh.menu.forEach(function(m){item(m[0],save.seen[m[1]],function(){runStory(m[1])})});",
  "plh.menu.forEach(function(m){var rv=TOD.res(plh,m[1]);item(m[0],save.seen[rv],function(){runStory(rv)})});"),
 # タスク241(キング 2026-12-15): ロビー(hsong)は、プール・バー・部屋のどれかが終わるとロビーに戻る。行った所に ✓、まだの所を最初に選んだ状態に、
 # 戻ってきたときはスタッフの一言を「Welcome back. Where would you like to go next?」(plh.hubBack)に。印は今の遊びの間だけ(保存キーは足さない)。ロビー以外のハブは今のまま
 ("var he=TOD.hubEn(plh);if(he){msgText.textContent=he;",
  "var he=(window.__lob241&&__lob241.back(plh))||TOD.hubEn(plh);if(he){msgText.textContent=he;"),
 ("plh.menu.forEach(function(m){var rv=TOD.res(plh,m[1]);item(m[0],save.seen[rv],function(){runStory(rv)})});",
  "if(window.__lob241&&plh.id==='hsong')first=__lob241.first(plh);plh.menu.forEach(function(m){var rv=TOD.res(plh,m[1]);item(m[0],save.seen[rv]||(window.__lob241&&__lob241.done(plh,m[1])),function(){runStory(rv)})});"),
 # 新しい会話の流れ(タスク061): この場面(d.flow2)だけ、おてほんボタンを置かず、発音の数値・判定の文字を出さない。他の場面は今のまま
 ("row.appendChild(demo);\n demo.addEventListener('click',", "if(blind)row.appendChild(demo);\n demo.addEventListener('click',"),   # タスク197: おてほんボタンは全場面で置かない(決定061)。耳学モードの🔊(文字なしで聞き直す唯一の手段)だけ残す
 ("stat.className='stat ok';stat.textContent=(res.okN===res.n?'Nice!  ':'')+(hideNum()?'':cnt);onPass();return}\n  stat.className='stat ng';stat.textContent=hideNum()?'':cnt+'  7割未満';onFail()}",
  "stat.className='stat ok';stat.textContent=f2()?'':(res.okN===res.n?'Nice!  ':'')+(hideNum()?'':cnt);onPass();return}\n  stat.className='stat ng';stat.textContent=f2()?'':hideNum()?'':cnt+'  7割未満';onFail()}"),
 ("drawFront();if(A0&&A0.fg)A0.fg(p0,S0)}", "drawFront();payFg();if(A0&&A0.fg)A0.fg(p0,S0)}"),
 (" setMsgInstant(S.d.intro||S.pl.tip[0],'');$m('tapHint').textContent='';\n var b=el('button','btn go','GO！');",
  " setMsgInstant(INTRO190(S.d.intro||S.pl.tip[0]),'');$m('tapHint').textContent='';\n if(S.d.auto){if(S.d.fx)evFx(S.d.fx);if(S.d.frmus){try{Snd.go(S.d.frmus)}catch(e){}}later(700,function(){playInter(-1,npcTurn)});return}\n var b=el('button','btn go','GO！');"),
 # ---- タスク190: GO！は同じ場所の2回目以降は出さない(1回目は現行どおり)。場面の入りの日本語の地の文は、設定「場面の説明」で英語だけにできる ----
 ("b.type='button';panel.appendChild(b);setTimeout(function(){if(b.isConnected)b.classList.add('shake')},3000);\n b.addEventListener('click',function(){if(S.d.story)playInter(-1,npcTurn);else npcTurn()})}",
  "b.type='button';var sk190=GO190.skip(S);if(!sk190){panel.appendChild(b);setTimeout(function(){if(b.isConnected)b.classList.add('shake')},3000);intro190On(S.d.intro||S.pl.tip[0])}\n b.addEventListener('click',function(){GO190.mark(S);intro190Off();if(S.d.story)playInter(-1,npcTurn);else npcTurn()});if(sk190)b.click()}"),
 ("function prefApply(){Snd.setBgm(PREF.bgm);Snd.setBeat(PREF.beat);document.body.classList.toggle('big',!!PREF.big)}",
  "function prefApply(){Snd.setBgm(PREF.bgm);Snd.setBeat(PREF.beat);document.body.classList.toggle('big',!!PREF.big);if(typeof intro190Refresh==='function')intro190Refresh()}\n" + GO190_JS),
 ("sSeg([['ふつう',0],['おおきい',1]],'big'));", "sSeg([['ふつう',0],['おおきい',1]],'big'));s4.appendChild(el('div','tt','場面の説明'));s4.appendChild(sSeg([['日本語',0],['英語だけ',1]],'intro'));"),
 ("if(s0&&s0.ev&&typeof s0.ev==='object')save.ev=s0.ev;", "if(s0&&s0.ev&&typeof s0.ev==='object')save.ev=s0.ev;if(s0&&s0.go&&typeof s0.go==='object'){var g190={};Object.keys(s0.go).slice(0,400).forEach(function(k){if(s0.go[k]===1&&k.length<60)g190[k]=1});save.go=g190}"),
]

EVJS = r"""
/* ===== 割りこみ・持ち越し・顔なじみ(タスク014 / 005案 A+B+F) =====
   save.ev = {fired:{枠:1}, streak, last}。「飽きのサイン」は未決定(決定005-3)。いまの仮の定義は EVC.sameN だけ。 */
var EVSLOTS=EVSLOTS_JSON;
var EVC={sameN:2};   /* 未決定: 同じ型の場面が何回つづいたら「飽き」とみなすか(仮に2) */
var EVQ=(location.search.match(/[?&]ev=(\\w+)/)||[])[1]||'';
var EVM=(location.search.match(/[?&]mr=([01])/)||[])[1]||'';   /* 商人(タスク124): 1=必ず出す／0=出さない／なし=確率 */
function evS(){var e=save.ev;if(!e||typeof e!=='object')e=save.ev={};if(!e.fired||typeof e.fired!=='object')e.fired={};if(typeof e.streak!=='number')e.streak=0;if(typeof e.last!=='string')e.last='';return e}
function evFx(k){try{Snd.fx('ding')}catch(e){}}
function evNote(S){
 if(!S||!S.d||S.d.win||S.d.mr)return;var e=evS(),k=S.d.kind||'std';
 if(k==='ev'||k==='short'){e.streak=0;e.last=k}
 else if(k===e.last)e.streak++;else{e.last=k;e.streak=1}
 storeSave()}
function evBored(){return EVQ==='all'||evS().streak>=EVC.sameN}
function evGate(at,key,cont){
 if(EVQ==='off')return false;var e=evS();
 for(var i=0;i<EVSLOTS.length;i++){var x=EVSLOTS[i];
  if(x.at!==at||(x.key!==key&&!(x.keys&&x.keys.indexOf(key)>=0))||e.fired[x.id]||!DLG[x.vid])continue;
  if(x.fr&&!(window.FR&&FR.ok(x,e.fired)))continue;
  if(x.need&&!(save.seen[x.need]>0))continue;
  if(x.sign&&!evBored())continue;
  if(x.p!=null){   /* 商人(タスク124)だけ確率の別枠。置き場ごとに1回だけ抽選して記録。都市ごとに会うのは最大1回。?mr=1 で必ず／?mr=0 で出さない。飽きたサイン(streak/last)には触らない */
   if(EVM==='0'||e.fired['mr_'+x.city])continue;
   e.fired[x.id]=1;if(!(EVM==='1'||Math.random()<x.p)){storeSave();continue}
   e.fired['mr_'+x.city]=1;storeSave();
   var pm=PBY[key]||(G.scene&&G.scene.pl)||PBY[Object.keys(PBY)[0]];
   G.evCont=cont;startVid(pm,x.vid,'ev');return true}
  e.fired[x.id]=1;e.streak=0;e.last='ev';storeSave();
  var pl=PBY[key]||(G.scene&&G.scene.pl)||PBY[Object.keys(PBY)[0]];
  G.evCont=cont;startVid(pl,x.vid,'ev');return true}
 return false}
function evFinish(S){
 if(window.FR&&/^fr_/.test(String(S.vid)))FR.fin(S.vid);
 save.seen[S.vid]=(save.seen[S.vid]||0)+1;storeSave();
 var c=G.evCont;G.evCont=null;if(c)c();else showMap()}
function evOpts(T){
 G.phase='opts';clearPanel();clearInterval(G.typeTimer);msgText.textContent=npcHide()?'':T.npc;var S=G.scene,sid=G.sid;
 var box=el('div','dqbox'),bs=[];
 /* タスク197: 聞き返し(k='again')は▶の行にせず、小さい専用ボタンへ。▶の行は聞き返しを除いた選択肢だけ(3行目が毎回「Sorry, could you say that again?」にならない)。聞き返しだけの場面は今までどおり */
 var AG=T.opts.filter(function(o){return o.k==='again'})[0]||null,MAIN=T.opts.filter(function(o){return o!==AG});if(!MAIN.length){MAIN=T.opts;AG=null}
 MAIN.forEach(function(o){var b=el('button','dq');b.type='button';b.appendChild(el('span','cur','▶'));b.appendChild(el('span','',cueText(o.y)));
  b.addEventListener('click',function(){evPick(T,o)});box.appendChild(b);bs.push(b)});
 panel.appendChild(box);
 if(AG){var ab=el('button','dqagain','↻ Again');ab.type='button';ab.setAttribute('aria-label','Say that again');ab.addEventListener('click',function(){evPick(T,AG)});panel.appendChild(ab)}
 function sel(i){bs.forEach(function(b,j){b.classList.toggle('sel',j===i)})}
 bs.forEach(function(b,i){['focus','pointerenter','pointerdown'].forEach(function(ev){b.addEventListener(ev,function(){sel(i)})})});
 sel(0);
 /* タスク240(キング 2026-12-15「選択肢は文字だけ見せ、1つずつ発音させない。選んだあとに選んだ文だけ発音する」): 読み上げない */}
function evPick(T,o){
 if(G.phase!=='opts')return;stopSay();var S=G.scene;
 S.pick=o.k;T.pk=o.k;T.cue=o.y;T.cueJp=o.jp;if(o.rep)T.rep=o.rep;
 pick240(T)}
/* ===== 放送の読み上げ(タスク034): 機内アナウンス・空港の放送を、英語の声で流す =====
   対象: 場面の fx が 'pa' の相手の台詞 と、あとの一言(rep)のうち話す人が Announcement / Captain のもの。ふつうの会話は今までどおり say()。
   音の設定(kd_snd)がオフなら声は出さず、文だけ出して進む。声が使えない環境でも止まらない(say と同じ保険の時計)。
   2026-12-26(キング実機「アナウンスの声が見本と同じ声で違和感がある。声を変える」「反響、少しこもった放送の音」): 前は端末の読み上げで、お手本(sayD)とまったく同じ声だった。
     いまは Azure の放送専用の声(館内放送=女性・機長=男性。voice_data.PA_VOICE)で、放送の音(azvoice.js の paGraph)を通す。ゲートの係員がマイクで呼びかける行(PAT)は、その係員の声のまま放送の音にする。
     Azure が使えないときは、端末の読み上げに戻さず(お手本と同じ声になるため)字幕だけで進む(賢者222・日本語のスタッフ223と同じ)。
   マイクのダッキング(__ambDuck)には触らない: 放送のあいだ環境音はそのまま、声のほうが大きい。 */
var paEl=null;
function paMark(on){
 try{if(!paEl){paEl=el('span','pa','🔊');paEl.setAttribute('aria-hidden','true')}
  var w=$m('msg');if(on){if(paEl.parentNode!==w)w.appendChild(paEl)}else if(paEl.parentNode)paEl.parentNode.removeChild(paEl)}catch(e){}}
function paOn(){try{return localStorage.getItem('kd_snd')!=='off'}catch(e){return true}}
var PAT={nbo_gate2:[0]};   /* ふつうの5往復の中の放送の行(場面の番号→何番目の台詞か)。部屋全体への呼びかけ(キングの決定 2026-11-18) */
function paTurn(S,T){if(!S||!S.d||!T||T.by)return false;if(S.d.ev&&S.d.fx==='pa')return true;
 var a=PAT[S.vid],i=S.turns?S.turns.indexOf(T):-1;return !!(a&&i>=0&&a.indexOf(i)>=0)}
function paRep(S,r){return !!(S&&S.d&&S.d.ev&&r&&(r.who==='Announcement'||r.who==='Captain'))}
/* だれの声で放送するか: Captain=機長 / Announcement=館内放送 / それ以外(PAT のゲートの係員)=その係員 */
function paWho(text){
 var S=G.scene,T=S&&S.turns&&S.turns[G.ti],r=T&&T.repd&&T.rep&&String(T.rep.n||'').indexOf(text)>=0?T.rep:null,w=(r&&r.who)||(S&&S.d&&S.d.who)||'';
 return w==='Captain'?'pa_cap':w==='Announcement'?'pa_ann':((S&&(S.lastSp||(S.d&&S.d.sp)))||'pa_ann')}
function paSay(text,rate,pitch,done){
 if(!paOn()||typeof AZV==='undefined'||!AZV){var my=++sayTok;setTimeout(function(){if(my===sayTok&&done)done()},Math.min(text.length*26+900,4200));return}
 var w=paWho(text);AZV.paNext=w==='pa_cap'?'cabin':'hall';say(text,.95,pitch,done,w)}
"""
import fr_data
import conv_data, merchant_data
EVJS += _rd('conv.js').replace('DREAMBANK_JSON', json.dumps(dict((k, [v[0], v[1], window_data.star(v[2]), v[3]]) for k, v in conv_data.DREAM.items()), ensure_ascii=False)).replace('DREAMFB_JSON', json.dumps(conv_data.FALLBACK, ensure_ascii=False)).replace('DREAM229_JSON', json.dumps({'first': conv_data.DREAM229_FIRST, 'open': conv_data.DREAM229_OPEN}, ensure_ascii=False)).replace('DREAMTIP1221_JSON', json.dumps(conv_data.DREAM_TIP1221, ensure_ascii=False))
EVJS += _rd('ui197.js')   # タスク197: 設定・✕の位置・窓口の吹き出し1文ずつ
EVJS += _rd('ui244.js').replace("/*MAP244SVG*/''", json.dumps(MAP244_SVG, ensure_ascii=False))   # タスク244: マップにもどるは地図の絵だけ・聞き返された単語を次の発音場面で発音記号つきで出す
EVJS += _rd('ui238.js')   # タスク238: 🌏(世界マップへ)は出発の手続きの間だけ。ホテルのロビー・賢者の広間には出さない
EVJS += _rd('cards.js')   # 新しい会話の流れ(タスク061): 日本語カード・見本の音声先出し・自動おてほん・支払いの演出
import grow1222_data
EVJS += _rd('rule1226.js')   # 2026-12-26: 検疫・税関・海の旗の終わりに、その国の決まりを1つ
EVJS += _rd('grow1222.js').replace('/*GROW1222*/null', json.dumps(grow1222_data.js(), ensure_ascii=False))   # 2026-12-22: キングの成長と気持ち・行動の選択・ルルの応援
EVJS += _rd('fin1222.js')   # 2026-12-22夜: 会話の最後の、相手の締めの一言(場面ごとの d.fin)
EVJS += r"""
/* ===== 店番イベント(タスク120): 詰まったとき客がゆっくり言い直す／ルルがいない間は客が受ける =====
   台本の各ターンの slow=[1回目の言い直し, 2回目, 3回目の「わかりました」]。slow が無いターン・場面は今までどおり(RETRY の定型)。 */
function slowLine(n){var S=G.scene,T=S&&S.turns&&S.turns[G.ti];return (T&&T.slow&&T.slow[n-1])||''}
function shopRescue(){
 var S=G.scene,T=S&&S.turns&&S.turns[G.ti];
 if(!S||!S.d||!S.d.shop||OUT.lvis!==0||!T||!T.slow||!T.slow[2])return false;
 G.phase='help';G.tries=0;noteWeak(T);G.sid++;clearTimers();stopSay();
 Array.prototype.forEach.call(panel.querySelectorAll('button'),function(b){b.disabled=true});
 var st=panel.querySelector('.stat');if(st){st.className='stat';st.textContent=''}
 later(450,function(){npcMsg(T.slow[2],whoNow());spSay=true;sayNpc(T.slow[2],.8,S.pitch,gd(function(){spSay=false;later(500,advance)}))});
 return true}
"""
EVJS += _rd('credits1226.js') + '\n'   # 2026-12-26: せってい「クレジット」(天気・字・部品の権利表示。全文は licenses.txt)
EVJS += _rd('aireport1225.js') + '\n'   # 2026-12-25: AIの返事・手紙を、せっていから知らせる
EVJS += _rd('freetalk.js')   # 英会話カフェの5分自由会話(タスク073): 誘い・聞き取り・中継 /chat・締め。使うのは場面データに freetalk=1 がある場面だけ
EVSLOTS_ALL = json.dumps(pre_first(lost_bag_data.SLOTS + letter_data.SLOTS + fr_data.SLOTS + event_data.SLOTS + doha_data.SLOTS + merchant_data.SLOTS + shop_data.SLOTS), ensure_ascii=False)   # タスク165: 全都市インデックスも同じ出来事の一覧を使う
EVJS = EVJS.replace("||[])[1]||'';", "||[])[1]||(window.__CHK?'off':'');", 1).replace('EVSLOTS_JSON', EVSLOTS_ALL).replace('\\\\w', '\\w')
# タスク148: 友達からの手紙。evGate は lt スロット(保存された手紙があるときだけ通す)・evFinish はフロント場面のあとに手紙の画面を開く
_o1 = "  if(x.fr&&!(window.FR&&FR.ok(x,e.fired)))continue;\n"
assert EVJS.count(_o1) == 1
EVJS = EVJS.replace(_o1, _o1 + "  if(x.lt&&!(window.LT&&LT.ok(x)))continue;\n", 1)
_o2 = " var c=G.evCont;G.evCont=null;if(c)c();else showMap()}"
assert EVJS.count(_o2) == 1
EVJS = EVJS.replace(_o2, " var c=G.evCont;G.evCont=null;if(window.LT&&LT.isFront(String(S.vid))){LT.show(c);return}if(c)c();else showMap()}", 1)


FRK = {'fr_oud': (56, [57,58,61,62,64,62,61,58]), 'fr_bell': (52, [72,76,79,76,74,72,69,67]), 'fr_bouz': (60, [62,64,65,67,69,67,65,64]), 'fr_mando': (64, [64,67,71,72,71,67,64,62]),
       'fr_box': (54, [76,79,83,79,76,74,72,74]), 'fr_polka': (72, [60,64,67,64,60,64,67,72]), 'fr_guitar': (60, [57,60,64,60,62,65,69,65]), 'fr_fado': (50, [57,60,62,64,62,60,59,57]),
       'fr_jazz': (56, [60,63,67,70,67,63,62,58]), 'fr_calm': (44, [60,64,67,72,67,64,60,55]), 'fr_cool': (62, [60,64,67,71,67,64,62,64]), 'fr_penta': (60, [62,64,67,69,67,64,62,59])}
def frk_js():
    # 友達のイベントの音楽(タスク123)。基本は静か。ゆっくりしたつま弾き(音型は国ごとに替える)。シャカシャカした高い音は使わない。実機の音は未確認
    out = ''
    for k, (bpm, n) in FRK.items():
        if k == 'fr_calm':   # ヨガ: つま弾きをほとんど使わず、長く伸びるやわらかい音(呼吸に合わせてゆっくり)
            out += "K.%s={bpm:function(){return %d},amb:function(){loopNoise(300,.5,.008,.05,.004,'lowpass')},st:function(s,t,e){var N=%s;if(s%%16===0)tone(hz(N[(s>>4)%%8]),t,e*15,'sine',.05,.6);if(s%%32===0)tone(hz(36),t,e*30,'sine',.05,.6)}};" % (k, bpm, json.dumps(n))
        else:
            out += "K.%s={bpm:function(){return %d},amb:function(){loopNoise(300,.5,.010,.06,.005,'lowpass')},st:function(s,t,e){var N=%s;if(s%%4===0)pluck(hz(N[(s>>2)%%8]),t,e*3.4,.08);if(s%%16===8)pluck(hz(N[0]-12),t,e*5,.07);if(s%%32===0)tone(hz(36),t,e*30,'sine',.05,.6)}};" % (k, bpm, json.dumps(n))
    return out

def ev_patches(o):
    o = rep(o, KBASE, KBASE + frk_js())
    o = rep(o, KBASE, KBASE + "K.dream={bpm:function(){return 64},amb:function(){loopNoise(400,.6,.015,.08,.01,'lowpass')},"
        "st:function(s,t,e){var N=[72,76,79,84,79,76,74,71];if(s%4===0)pluck(hz(N[(s>>2)%8]),t,e*3,.07);if(s%16===0)tone(hz(48),t,e*16,'sine',.05,.5)}};")
    o = rep(o, "if(s0&&s0.gold)save.gold=1;", "if(s0&&s0.gold)save.gold=1;if(s0&&s0.ev&&typeof s0.ev==='object')save.ev=s0.ev;"
        "if(s0&&s0.keep&&typeof s0.keep==='object'){var kp={};Object.keys(s0.keep).forEach(function(k){if(/^[a-z0-9_]{1,16}$/.test(k)&&s0.keep[k])kp[k]=1});save.keep=kp}")
    o = rep(o, "sign:d.sign,tv:d.tv};", "sign:d.sign,tv:d.tv,lvis:d.lvis};")
    # ---- 店番イベント(タスク120): ルルがいない番はヘルプなし／詰まったら客がゆっくり言い直す／ルルがいない間の3回目は客が受ける ----
    o = rep(o, "function addHelp(T){\n var h=", "function addHelp(T){\n if(T&&T.nh)return;\n var h=")
    o = rep(o, "G.phase='retry';var line=RETRY[Math.min(G.tries-1,RETRY.length-1)];npcMsg(line,whoNow());sayNpc(line,.9,",
            "G.phase='retry';var sl=slowLine(G.tries),line=sl||RETRY[Math.min(G.tries-1,RETRY.length-1)];npcMsg(line,whoNow());sayNpc(line,sl?.72:.9,")
    o = rep(o, "function autoRescue(){\n var T=G.scene.turns[G.ti];", "function autoRescue(){\n if(shopRescue())return;\n var T=G.scene.turns[G.ti];")
    o = rep(o, "OUT.gold=ctx.gold?1:0;OUT.hvis=1;OUT.lvis=1;", "OUT.gold=ctx.gold?1:0;OUT.hvis=1;OUT.lvis=ctx.lvis===0?0:1;")
    o = rep(o, "function finishScene(){\n var S=G.scene;",
            "function finishScene(){\n var S=G.scene;if(typeof carlScene==='function')carlScene(S);if(S.d&&S.d.ev){evFinish(S);return}"
            "if(!S.evd){S.evd=1;evNote(S);if(evGate('after',S.pl.id,function(){G.scene=S;finishScene()}))return}")
    # ---- 放送の読み上げ(タスク034) ----
    o = rep(o, " say(T.npc,.95,S.pitch,gd(function(){spSay=false;if(G.phase==='npc')later(250,showCue)}))}",
            " (paTurn(S,T)?paSay:sayNpc)(T.npc,T.fast||.95,S.pitch,gd(function(){spSay=false;if(G.phase==='npc')later(250,showCue)}))}")
    o = rep(o, "if(T){spSay=true;say(T.npc,.95,G.scene.pitch,gd(function(){spSay=false}))}",
            "if(T&&G.phase==='npc'&&typeof AZV!=='undefined'&&AZV.isJa&&AZV.isJa(T.npc))return;"   # 2026-12-21: 日本語の係員の台詞を読んでいる途中に台詞の枠をタップしても、読み直さない(読み直すと続きの合図が消えて場面が止まっていた。窓口・羽田)
            "if(T){spSay=true;(paTurn(G.scene,T)?paSay:sayNpc)(T.npc,.95,G.scene.pitch,gd(function(){spSay=false}))}")
    o = rep(o, "function stopSay(){sayTok++;try{speechSynthesis.cancel()}catch(e){}}", "function stopSay(){sayTok++;if(typeof SPK!=='undefined')SPK.off();if(typeof AZV!=='undefined')AZV.stop();paMark(0);try{speechSynthesis.cancel()}catch(e){}}")
    o = rep(o, ".win .tag{position:absolute;", ".win .pa{position:absolute;top:-12px;right:12px;border-radius:4px;padding:0 8px;font-size:12px;font-weight:800;border:2px solid var(--line);background:var(--win);animation:paBlink 1s steps(2) infinite}@keyframes paBlink{50%{opacity:.35}}\n.win .tag{position:absolute;")
    o = rep(o, "function enterPlace(id){var pl=PBY[id];", "function enterPlace(id){var pl=PBY[id];if(evGate('enter',id,function(){enterPlace(id)}))return;")
    o = rep(o, "function startVid(pl,vid,from){\n", "function startVid(pl,vid,from){\n if(from!=='ev'&&evGate('vid',vid,function(){startVid(pl,vid,from)}))return;\n")
    # ---- タスク239: 場面の ✕ を、文字つきの「マップにもどる」ボタン(舞台の左上)にする。見た目は ui239.css ----
    o = rep(o, '<button id="exitBtn" type="button" aria-label="マップにもどる">✕</button>', '<button id="exitBtn" class="b239 m244" type="button" aria-label="マップにもどる"><span class="ar239" aria-hidden="true">◀</span>' + MAP244_SVG + '</button>')   # タスク244: 文字をやめ、◀と地図の絵だけ(読み上げの名前は残す)
    o = rep(o, "item('マップに もどる',0,function(){showMap()});", "item('マップに もどる',0,function(){showMap()});map244Item(box.lastChild);")   # タスク244: ロビー・賢者の広間のメニューの「マップに もどる」も地図の絵だけ
    # ---- タスク138: カンペ画面の共通UI(世界一周編の全ページ)と、日本語カードの見た目(以前はナイロビのページにしか入っていなかった) ----
    o = rep(o, "body.micfab #panel>.btn.help,body.micfab #panel>.btn.sub{margin-right:96px}", "body.micfab #panel>.btn.help,body.micfab #panel>.btn.sub{margin-right:96px}\n" + _rd('cards.css') + _rd('ui138.css') + _rd('fit158.css') + _rd('ui197.css') + _rd('ui211.css') + _rd('ui213.css') + _rd('ui226.css') + _rd('ui232.css') + _rd('ui239.css') + _rd('ui244.css'))   # タスク226: 設定ボタンの「せってい」の文字(場面の行)。タスク158: fit158.css は ui138.css のあと(カードの上の余白を上書きする)
    o = rep(o, "var act=el('button','btn','もういちど');act.type='button';row.appendChild(act);",
            "var act=el('button','btn','もういちど');act.type='button';row.className+=' microw';row.appendChild(act);")
    # マイク: 押す相手のボタンが隠れた列にいても働く／カンペがある画面では、枠の右下に置く
    o = rep(o, "M.bind=function(b){M.t=b;try{M.tick()}catch(e){}};",
            "M.bind=function(b){M.t=b;try{M.tick();requestAnimationFrame(M.tick)}catch(e){}};\n"
            " function shown(t){if(t.offsetParent!==null)return true;var r=t.closest&&t.closest('.microw'),p=r&&r.closest('#panel');return !!(p&&p.offsetParent!==null)}\n"
            " function place(t,b){var c=t&&t.closest&&t.closest('.microw')?document.querySelector('#panel>.cue:not(.ovf)'):null;document.body.classList.toggle('micin',!!c);\n"   # タスク158: スクロールする長いカンペ(.ovf)の番は、マイクをカードに重ねず、画面の右下(おてほんの列の横)に置く
            "  if(!c){b.style.left=b.style.top=b.style.right=b.style.bottom='';return}\n"
            "  var a=document.getElementById('app'),q=c.getBoundingClientRect();if(a&&a.classList.contains('shake')&&b.style.top)return;\n"
            "  b.style.left=Math.round(q.right-b.offsetWidth-7)+'px';b.style.top=Math.round(q.bottom-b.offsetHeight-11)+'px';b.style.right=b.style.bottom='auto'}\n"
            " window.addEventListener('resize',function(){try{M.tick()}catch(e){}});")
    o = rep(o, "if(t&&t.isConnected&&t.offsetParent!==null)return t;", "if(t&&t.isConnected&&shown(t))return t;")
    o = rep(o, "if(!t){b.classList.remove('on','prep','live');document.body.classList.remove('micfab');M.st='';return}",
            "if(!t){b.classList.remove('on','prep','live');document.body.classList.remove('micfab','micin');M.st='';return}")
    o = rep(o, "b.classList.add('on');document.body.classList.add('micfab');", "b.classList.add('on');document.body.classList.add('micfab');place(t,b);")
    # ---- タスク211(キング指摘 2026-12-13): 四角いマイクボタンをやめ、大きなマイクのイラストをボタンにする。置き場所は場面の絵の右下。話すときは光る(ui211.css) ----
    o = rep(o, "var cv=document.createElement('canvas');cv.width=16;cv.height=16;b.appendChild(cv);M.cv=cv;draw(cv,'idle',0);",
            "var cv=document.createElement('canvas');cv.width=16;cv.height=16;b.appendChild(cv);M.cv=cv;draw(cv,'idle',0);\n"
            "  var im=new Image();im.alt='';im.className='mic211';im.onerror=function(){b.classList.remove('img211');if(im.parentNode)im.parentNode.removeChild(im)};im.src=(typeof ARTBASE!=='undefined'?ARTBASE:'assets/art/')+'mic-large-v1.png';b.insertBefore(im,cv);b.classList.add('img211');")   # 画像が読めないときは、元のドット絵(canvas)を出す
    # タスク213(キング実機 2026-12-14「マイクの位置は下に。今は右上寄りで大きい」): 211 の「場面の絵の右下」(stage211)はやめる。
    #   置き場は 138/158 の形に戻す = カンペのカードがあればカードの中の右下、なければ画面の右下。絵のマイク(mic-large-v1.png)と光り方は211のまま。大きさは ui213.css(88→64px)
    o = rep(o, " function place(t,b){var c=t&&t.closest&&t.closest('.microw')?",
            " function place(t,b){document.body.classList.remove('micstage');var c=t&&t.closest&&t.closest('.microw')?")
    o = rep(o, "if(!t){b.classList.remove('on','prep','live');document.body.classList.remove('micfab','micin');M.st='';return}",
            "if(!t){b.classList.remove('on','prep','live');document.body.classList.remove('micfab','micin','micstage');M.st='';return}")
    # タスク213 追加(キング 2026-12-14「マイクは少し小さめの固定サイズにし、右下に置く。文字量に合わせて大きさが変わるのは気持ち悪いので固定。上にあると発音する番だと気づきにくい」):
    #   置き場を1つに固定 = いつも画面の右下(ヘルプの右どなり)。カンペのカードの中には置かない(カードの長さ・種類で場所が変わるため)。大きさも 64px のまま変えない(光る間の伸び縮みをやめる。ui213.css の body.micfix)。
    #   ほかの物と重ねない: 下の列(ヘルプ・ボタンの列)は右を 76px あける(ui213.css)。下の列が無い番は、パネルの下をマイクの高さだけあける。
    o = rep(o, " function place(t,b){document.body.classList.remove('micstage');var c=t&&t.closest&&t.closest('.microw')?",
            " function fix213(b){b.style.left=b.style.top=b.style.right=b.style.bottom='';var bd=document.body.classList;bd.remove('micin','micstage');bd.add('micfix');\n"
            "  var p=document.getElementById('panel');if(p&&p.offsetParent!==null){var k=p.lastElementChild;while(k&&(k.offsetParent===null||k.offsetHeight<4))k=k.previousElementSibling;\n"
            "   var need=k&&!(k.classList.contains('btn')||k.classList.contains('row'))?(b.offsetHeight+6)+'px':'';if(p.style.paddingBottom!==need){p.style.paddingBottom=need;var c=p.querySelector('.cue');if(c&&typeof fitCue==='function'){try{fitCue(c)}catch(e){}}}}\n"
            "  return true}\n"
            " function place(t,b){if(fix213(b))return;document.body.classList.remove('micstage');var c=t&&t.closest&&t.closest('.microw')?")
    o = rep(o, "if(!t){b.classList.remove('on','prep','live');document.body.classList.remove('micfab','micin','micstage');M.st='';return}",
            "if(!t){b.classList.remove('on','prep','live');document.body.classList.remove('micfab','micin','micstage','micfix');var p213=document.getElementById('panel');if(p213&&p213.style.paddingBottom)p213.style.paddingBottom='';M.st='';return}")
    o = rep(o, "if(blind)lb.appendChild(MICFAB.icon());", "")   # 耳学のカードの小さなマイク印(絵のマイクと2つになる)は出さない
    # タスク148: マイクが使えないとき(拒否・音声認識なし)は単語タップ(setupChips)に落ちる。長押し判定は撤去したので、大きなマイクのつなぎ直しは要らない
    # ---- タスク158: カンペの文字表示(B2・B3・B8)。元の fitCue(0.45倍まで縮めるだけ・中央ぞろえのまま)を fit158.js に置きかえる ----
    o = rep(o, "function fitCue(card){", "function fitCueOld(card){")
    o = rep(o, "function showCue(){", _rd('fit158.js') + "\nfunction showCue(){")
    o = rep(o, "b.classList.add('used');spans[pos].classList.add('on');pos++;skip();", "b.classList.add('used');spans[pos].classList.add('on');fitShow(spans[pos]);pos++;skip();")
    # ---- タスク158: 単語チップが多すぎて画面に入らない長い文(窓口の読み上げ win_rb_star など)は、文の区切りごとにチップを出す(カンペの全文は、カードにそのまま出す) ----
    o = rep(o, """  var idx=[];keys.forEach(function(k,i){if(k)idx.push(i)});
  var sub=idx.map(function(i){return keys[i]}),ord=chipShuffle(idx.length,sub);
  ord.forEach(function(o){var i=idx[o],b=el('button','wchip',toks[i].txt);b.type='button';b.setAttribute('data-k',keys[i]);
   b.addEventListener('click',function(){tap(b)});tray.appendChild(b);btns.push(b)});
  if(pos>=n&&!diag)done()}""", """  ORD={};PGE=null;chipFill(pos);
  if(pos>=n&&!diag)done();
  else requestAnimationFrame(function(){if(alive())chipPager()})}
 var PGE=null;   /* タスク158: チップを区切って出すときの、各ページの終わりの位置(null=全部いっしょに出す) */
 var ORD={};     /* 2026-12-18 CI: 同じチップの組の並びは、ターンの間(言い直しの並べ直しまで)おぼえておく。前は chipFill のたびに並べ直していたので、ページ分けで「入る」と測った並びと、実際に出す並びが別になり、チップが3段に折り返してカードが縮み、文字がカードの下にはみ出すことがあった(test_kanpefit158 が通ったり落ちたりした原因) */
 function chipFill(lo){
  tray.textContent='';btns=[];var hi=n;if(PGE){for(var p=0;p<PGE.length;p++)if(PGE[p]>lo){hi=PGE[p];break}}tray.__hi=hi;
  var idx=[];keys.forEach(function(k,i){if(k&&i>=lo&&i<hi)idx.push(i)});
  var sub=idx.map(function(i){return keys[i]}),ok=idx.join(','),ord=ORD[ok]||(ORD[ok]=chipShuffle(idx.length,sub));
  ord.forEach(function(o){var i=idx[o],b=el('button','wchip',toks[i].txt);b.type='button';b.setAttribute('data-k',keys[i]);
   b.addEventListener('click',function(){tap(b)});tray.appendChild(b);btns.push(b)})}
 function chipPager(){
  var pn=card.parentNode;if(!pn||!card.isConnected||PGE)return;
  function over(){return pn.scrollHeight>pn.clientHeight+1||card.clientHeight<CHIP_MINC}
  tray.classList.add('t1','t2');
  if(!over()){fitCue(card);return}
  var ends=[],i,j;for(i=0;i<n;i++)if(/[.!?]['")\]]*$/.test(toks[i].txt)||i===n-1)ends.push(i+1);
  var pages=[],lo=0;
  while(lo<n){
   var cand=ends.filter(function(e){return e>lo}),best=0;
   for(j=0;j<cand.length;j++){PGE=[cand[j]];chipFill(lo);if(over())break;best=cand[j]}
   if(!best){var a=lo+1,b=cand[0];while(a<b){var m=Math.ceil((a+b)/2);PGE=[m];chipFill(lo);if(over())b=m-1;else a=m}best=a}
   pages.push(best);lo=best}
  PGE=pages.length>1?pages:null;
  chipFill(pos);fitCue(card)}""")
    o = rep(o, """   b.classList.add('used');spans[pos].classList.add('on');fitShow(spans[pos]);pos++;skip();
   if(pos>=n){done();return}""", """   b.classList.add('used');spans[pos].classList.add('on');fitShow(spans[pos]);pos++;skip();
   if(pos>=n){done();return}
   if(PGE&&pos>=tray.__hi){chipFill(pos);fitCue(card);fitShow(spans[Math.max(0,pos-1)])}""")
    # 2026-12-18: ページ分け(chipPager)は build() の中から呼ぶ(上の置きかえ)。言い直しで並べ直すときも、並べ直した並びで測り直す
    # ---- タスク158: 強化合宿の「たんご」(段階2)のカードの本文が空だった(単語と発音記号を上のボードにしか出していなかった)。フォニックス(段階1)と同じく、カードにも単語と発音記号を出す ----
    o = rep(o, "  }else{\n   var al=el('div','atts');",
            "  }else{\n   var b2=el('div','big w2'),bb2=el('b');bb2.appendChild(el('i',null,w));b2.appendChild(bb2);var ip3=ipaOf(w);if(ip3)b2.appendChild(el('span',null,ip3));card.appendChild(b2);\n   var al=el('div','atts');")
    o = gap213_patches(o)
    return o

# ---- タスク213(キング実機 2026-12-14「会話の間が気持ち悪い。先生が喋ったらすぐ会話に入りたいのに一テンポ遅れる」): 全場面共通の会話の間合いを詰める ----
# 間(ms)は1か所(GAP213)にまとめる。左が元の値。音声の「読み終わり」の合図のあとの待ちだけを詰める(読み上げの速さ・台詞・流れの順番は変えない)
GAP213 = dict(cue=(250, 60),      # 相手の台詞を読み終わる → カンペ(自分の番)を出す
              mic=(500, 120),     # カンペを出す → マイクを開く(聞き取りを始める)
              live=(1500, 900),   # 聞き取りを始めたのに録音開始の合図が来ない端末で、光る表示に切りかえるまで(合図が来れば その時すぐ光る。134)
              ok=(350, 150),      # 言えた(相槌のあと／相槌なし) → 次へ
              rep=(450, 150),     # 相手の一言(rep) → 次の番
              sent=(350, 200),    # 窓口の係員の複数文を1文ずつ読むときの文と文のあいだ(197)
              sample=(350, 120),  # 選んだあとの見本の音声 → カンペ(061)
              opt=(300, 150),     # ▶の選択肢を順に読み上げるときの、1つと次のあいだ
              pick=(None, 0))     # 先生との会話で選んだ → 先生の一言(新規。読み上げ・見本・発音なし)
def gap213_patches(o):
    js = 'var GAP213=' + json.dumps(dict((k, v[1]) for k, v in GAP213.items()), separators=(',', ':')) + ';function gap213(k,d){var v=GAP213[k];return typeof v===\'number\'?v:d}\nwindow.gap213=gap213;   /* 追加: cards.js・conv.js・freetalk.js・ui197.js・window.js・diag.js は「window.gap213 があれば使う」と書いてあるが、この関数はページの本体(閉じた関数の中)にあるので window からは見えず、元の値(350・300ms など)のまま動いていた(ブラウザで測って分かった: 選んだあとの番だけ 474ms)。window に出して、表の値が効くようにする */\nif(window.__GAP213OLD)GAP213={};   /* 点検・テスト用(window.__CARDALL と同じ位置づけ。ふつうの遊びでは立たない): 213より前の間合いで動かす。213より前に書いたブラウザのテストは「自分の番が出てから0.5秒のあいだに次の合図を仕込む」段取りなので、間合いそのものを見ないテストは前の間合いで回す(間合いは test_feel213.py が見る) */\n'
    o = rep(o, "function later(ms,fn){", js + "function later(ms,fn){")
    o = rep(o, "gd(function(){spSay=false;if(G.phase==='npc')later(250,showCue)}))}", "gd(function(){spSay=false;if(G.phase==='npc')later(gap213('cue',250),showCue)}))}")
    o = rep(o, "else if(SR&&!PREF.silent)later(500,function(){if(G.kick)G.kick()});", "else if(SR&&!PREF.silent)later(gap213('mic',500),function(){if(G.kick)G.kick()});")
    o = rep(o, "micPrep(act);later(1500,function(){if(rec===r&&listening&&", "micPrep(act);later(gap213('live',1500),function(){if(rec===r&&listening&&")
    o = rep(o, " if(!th){later(350,advance);return}", " if(!th){later(gap213('ok',350),advance);return}")
    o = rep(o, "gd(function(){spSay=false;later(350,advance)}))}\n", "gd(function(){spSay=false;later(gap213('ok',350),advance)}))}\n")
    return o

def ja223_patches(o):
    """タスク223: 日本語で話す場面(ja=1)の聞き返し・相槌・耳学モード・ルルの合いの手(文字だけ)"""
    o = rep(o, "function npcTurn(){", _rd('ja223.js') + "\nfunction npcTurn(){")
    o = rep(o, "line=sl||RETRY[Math.min(G.tries-1,RETRY.length-1)]", "line=sl||(ja223On()?RETRYJA:RETRY)[Math.min(G.tries-1,RETRY.length-1)]")
    # 2026-12-23: 途中の番の相づち。場面に ackSoft の印があれば硬い4語を選ばない(ack1223_data.py。ドーハの砕けた人物)
    o = rep(o, "function pickAck(){", "function pickAck(){var a1223=pickAck0();try{var d1223=G.scene&&G.scene.d;if(d1223&&d1223.ackSoft){for(var i1223=0;i1223<8&&ACKSOFT1223.test(a1223);i1223++)a1223=pickAck0();if(ACKSOFT1223.test(a1223))a1223='Okay.'}}catch(e1223){}return a1223}\nvar ACKSOFT1223=/^(?:understood|very well|noted|certainly)\\./i;\nfunction pickAck0(){")
    o = rep(o, "var th=G.ack||(ackSkip()?'':pickAck());", "var th=ja223On()?ja223Ack():(G.ack||(function(){var f1222=(typeof fin1222==='function')?fin1222():null;return f1222!=null?f1222:(ackSkip()?'':pickAck())})());")   # 2026-12-22夜: 最後の番は、場面ごとの締め(fin1222.js)
    o = rep(o, "function clarLine(heard){return CLAR_PRE+heard+'?'}", "function clarLine(heard){return ja223On()?ja223Clar(heard):CLAR_PRE+heard+'?'}")
    o = rep(o, " if(!npcHide())msgText.appendChild(document.createTextNode(CLAR_PRE));\n msgText.appendChild(el('span','clw',heard+'?'))}",
            " if(ja223On()){msgText.appendChild(document.createTextNode('すみません、'));msgText.appendChild(el('span','clw',heard));msgText.appendChild(document.createTextNode(' ですか？'));return}\n"
            " if(!npcHide())msgText.appendChild(document.createTextNode(CLAR_PRE));\n msgText.appendChild(el('span','clw',heard+'?'))}")
    o = rep(o, "function npcHide(){", "function npcHide(){if(ja223On())return false;")
    o = rep(o, "function setMsg(text,w){", "function setMsg(text,w){ja223LuClear();")
    o = rep(o, "function setMsgInstant(text,w){", "function setMsgInstant(text,w){ja223LuClear();")
    o = rep(o, " msgText.textContent='';if(!npcHide())typeText(T.npc);\n spSay=true;panel.appendChild(el('div','stat',''));\n (paTurn(S,T)?paSay:sayNpc)(T.npc,T.fast||.95,S.pitch,gd(function(){spSay=false;if(G.phase==='npc')",
            " msgText.textContent='';ja223LuClear();if(!npcHide())typeText(T.npc);\n spSay=true;panel.appendChild(el('div','stat',''));\n (paTurn(S,T)?paSay:sayNpc)(T.npc,T.fast||.95,S.pitch,gd(function(){spSay=false;ja223Lu(T);if(G.phase==='npc')")
    return o


def lulu_cx_patch(o):
    """ドーハ・ロヴァニエミ(2026-12-24 キング「2つとも直す」): 番ごとに話す人を替える部品(T.cx)がこの2ページだけ抜けていて、寄り道の会話のルルの一言が相手の名札と声で出ていた。
    名札・声・「…」だけルルにして、相手の人とふたりの立ち姿は今までの絵のまま(ルルの番だけ相手が消えて、ふたりが正面を向くのを防ぐ)"""
    o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
    o = rep(o, "luTalk=(k==='lulu');\n if(np!==speaker||S.lastSp!==k)spX=360;", "luTalk=(k==='lulu');\n var st1224=S.d&&S.d.stalk&&S.d.sp!=='lulu';if(luTalk&&st1224)np=SP[S.d.sp]||null;\n if(np!==speaker||(S.lastSp!==k&&!(st1224&&(luTalk||S.lastSp==='lulu'))))spX=360;")
    return o   # 相手の「…」をルルの番に出さない分(SAYN240)は、talk240.js が入ったあと(carl168_city)


def common(o, tz):
    # ---- 2026-12-25(キングの条件「こえをださないモードではマイクを使わず、声をどこへも送らない」): 音声認識を開く所を1か所の守り(voice.js の micGate1224)に通し、切りかえたらその場で止める ----
    o = rep(o, "var SR=window.SpeechRecognition||window.webkitSpeechRecognition;", "var SR=micGate1224(window.SpeechRecognition||window.webkitSpeechRecognition);")
    o = rep(o, "PREF[key]=PREF[key]?0:1;b.setAttribute('aria-pressed',PREF[key]?'true':'false');prefSave();", "PREF[key]=PREF[key]?0:1;b.setAttribute('aria-pressed',PREF[key]?'true':'false');prefSave();if(PREF.silent)micStop1224();")
    # ---- 2026-12-20(ニューヨークのフェリーで先に進めない件): 音声認識は「every day」を「everyday」と1語で返すことが多い。
    #      カンペの隣どうしの2語をつなげた1語が聞こえたら、2語として数える(everyday・anymore・maybe・cannot・into など)。聞こえた語がカンペにそのままあるときは分けない ----
    o = rep(o, "function analyze(tgToks,heardText){", "function splitJoined1220(tg,hd,hown){var j,i,w;for(j=hd.length-1;j>=0;j--){w=hd[j];if(tg.indexOf(w)>=0)continue;for(i=0;i+1<tg.length;i++){if(tg[i]+tg[i+1]===w){hd.splice(j,1,tg[i],tg[i+1]);hown.splice(j,1,hown[j],hown[j]);break}}}}\nfunction analyze(tgToks,heardText){")
    o = rep(o, " normHeard134(tg,hd,hown);\n var al=alignWords(tg,hd)", " splitJoined1220(tg,hd,hown);normHeard134(tg,hd,hown);\n var al=alignWords(tg,hd)")
    # ---- タスク231: マップの音楽の部品(メロディ・低音・楽器)を全ページの Snd に入れる。都市の K は MM231.k で作る ----
    o = rep(o, KBASE, KBASE + MM231.js() + MM1218.js())
    # ---- 2026-12-17: 移動音(タクシー・電車・路面電車・バス・船・歩き)。環境音(amb236)とは別の層。部品は movesnd.js(Snd の中に入れ、Snd.move で使う) ----
    o = rep(o, KBASE, KBASE + MOVESND_SND)
    # ---- タスク140: 絵(art.js)が無い場面のドットのルルも、声が出ている間は光る ----
    o = rep(o, "sp2(ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4);", "pxLit('lulu',ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4);sp2(ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4);")
    o = rep(o, "function drawFront(){", "function pxLit(who,map,pal,x,y,px){\n if(!(typeof SPK!=='undefined'&&SPK.lit(who)))return;\n var k=.5+.5*Math.sin(t*6.2832/1.6),yl={},q,LC=typeof ARTLITC!=='undefined'?ARTLITC:{col:'#ffe600',spread:1.25};for(q in pal)yl[q]=LC.col;\n c.save();c.globalAlpha=.55+.45*k;c.shadowColor=LC.col;c.shadowBlur=(6+6*k)*LC.spread;[[2,0],[-2,0],[0,2],[0,-2]].forEach(function(d){sp2(map,yl,x+d[0],y+d[1],px)});c.restore()}\nfunction drawFront(){")
    o = rep(o, "timeZone:'Asia/Dubai'", "timeZone:'%s'" % tz)
    o = rep(o, "SAVEKEY='kanpe-dubai-save-v2'", "SAVEKEY='kanpe-tour-save-v1'")
    o = rep(o, "if(s0&&s0.gold)save.gold=1;", "if(s0&&s0.gold)save.gold=1;if(s0&&(s0.ticket==='star'||s0.ticket==='ow'))save.ticket=s0.ticket;")
    # ---- タスク167: カールおじさん。裏の数え(carl_count.js)は全ページ。遭遇そのもの(carl.js)は tour/ だけ(161の練習の部品があるページ) ----
    o = rep(o, "if(s0&&(s0.ticket==='star'||s0.ticket==='ow'))save.ticket=s0.ticket;", "if(s0&&(s0.ticket==='star'||s0.ticket==='ow'))save.ticket=s0.ticket;if(s0&&s0.carl&&typeof s0.carl==='object'&&!Array.isArray(s0.carl))save.carl=s0.carl;")
    # ---- タスク192: 単語カードを出した「選択の種類」の記録(save.ck)を読み戻す。種類の名前は英小文字だけ・上限40 ----
    o = rep(o, "save.carl=s0.carl;", "save.carl=s0.carl;if(s0&&s0.ck&&typeof s0.ck==='object'&&!Array.isArray(s0.ck)){var ck0={};Object.keys(s0.ck).slice(0,40).forEach(function(k){if(/^[a-z]{1,12}$/.test(k)&&s0.ck[k]===1)ck0[k]=1});save.ck=ck0}")
    o = rep(o, "function storeSave(){", _rd('carl_count.js') + "\nfunction storeSave(){")
    o = rep(o, "function luSayCue(T){\n later(450,", "function luSayCue(T){\n carlCount();\n later(450,")   # ルルが代わりに言った(ヘルプ・自動救済)を裏で数える
    # 旧「ルル5回で合宿」をやめる: ヘルプは回数なし・使い切りなし(「強化合宿へ」に変わらない)。タスク199: チェックモードも通常と同じ(「残り○回」を出さない。分岐なし)
    o = rep(o, r"""function addHelp(T){
 var h=el('button','btn help'),left=save.help;h.type='button';
 if(left>0){h.textContent='ヘルプ\u3000残り'+left+'回';h.addEventListener('click',function(){useHelp(T)})}
 else{h.classList.add('camp');h.textContent='\u2708 強化合宿へ(ヘルプが もどる)';h.addEventListener('click',function(){startCamp()})}
 panel.appendChild(h)}""", r"""function addHelp(T){
 var h=el('button','btn help');h.type='button';h.textContent='ヘルプ';if(en0102())h.textContent='Help';h.addEventListener('click',function(){useHelp(T)});
 panel.appendChild(h)}""")
    o = rep(o, "if((G.phase!=='cue'&&G.phase!=='retry'&&G.phase!=='assist')||save.help<=0)return;\n G.phase='help';save.help--;", "if(G.phase!=='cue'&&G.phase!=='retry'&&G.phase!=='assist')return;\n G.phase='help';")
    o = rep(o, r"""var hb=panel.querySelector('.btn.help');if(hb)hb.textContent=save.help>0?'ヘルプ\u3000残り'+save.help+'回':'ヘルプ\u3000つかいきった';""", "")
    o = rep(o, "st.textContent='るるが かわりに いうよ(ヘルプ のこり '+save.help+'回)'", "st.textContent='るるが かわりに いうよ'")
    # ---- タスク171: 通常モード(?check=1 なし)のプレイヤー向けの画面に「合宿」の語・ヘルプの回数を出さない(チェックモードは点検用に従来どおり) ----
    #      通常モードで残っていた入口: スパルタの日(trip.js の hooks.sparta → startCamp)のフォニックス画面・設定の音量の名前・設定の「いま ひらいている ところ」
    o = rep(o, "function phoTitleFor(){return PHO.stage===1?'強化合宿 ・ フォニックス':(PHO.stage===2?'強化合宿 ・ たんご':'強化合宿 ・ ぶん')}",
            "function phoTitleFor(){return (PHO.stage===1?'フォニックス':(PHO.stage===2?'たんご':'ぶん'))}")
    o = rep(o, '<span id="phoTitle">強化合宿 ・ フォニックス</span>', '<span id="phoTitle">フォニックス</span>')
    o = rep(o, "if(v==='pho')return '強化合宿 ① フォニックス';if(v==='scene')return G.camp?'強化合宿':'会話の場面';",
            "if(v==='pho')return 'フォニックス';if(v==='scene')return '会話の場面';")
    o = rep(o, "sSlider('リズムの おと(強化合宿)','beat')", "sSlider('リズムの おと','beat')")
    # ---- タスク174: 発音練習の入口はカールの遭遇だけ(通常モード)。土台(ドバイ編)から来た「?camp=1 で合宿をすぐ始める」口は、世界一周編では
    #      チェックモードだけにする(グアム編のボタンの行き先は dubai/ で、tour/ へのリンクは無い。URL を打った時だけの入口だった)。土台を持たないページは何もしない
    a174 = "if(/[?&]camp=1/.test(location.search))setTimeout("
    if a174 in o: o = rep(o, a174 + "function(){if(G.view===\'map\')startCamp()},400);", "")   # タスク202: チェックモードの ?camp=1 の口も廃止(合宿を始める入口は無い)
    o = rep(o, "setMsgInstant('強化合宿 '+list.length+'もん','Lulu 先生');", "setMsgInstant(list.length+'もん','Lulu 先生');")
    o = rep(o, "st.textContent='強化合宿おわり！ ヘルプが '+HELPMAX+'回 ふっかつ'", "st.textContent='おわり！'")
    # 場所の移動(地図で別の場所へ歩いたあと)に、カールが現れるか聞く(carl.js があるページだけ)
    o = rep(o, "setTimeout(function(){enterPlace(id)},800)}", "setTimeout(function(){if(typeof carlMove==='function'&&carlMove(id))return;enterPlace(id)},800)}")
    # 短い音の並びを鳴らす口(カールのテーマ carl_theme.js が使う。効果音と同じ部品・BGM と同じ出口・音オフなら鳴らない)
    o = rep(o, "return {go:go,duck:duck,fx:fx,jingle:jingle,beatStart:beatStart,beatStop:beatStop,setBgm:setBgm,setBeat:setBeat};",
            "function notes(L){try{if(!on||!init())return false;try{AC.resume()}catch(e){}var t=AC.currentTime+.03;L.forEach(function(n){jn(n[1],t+n[0],n[2],n[3]||'square',n[4]||.08)});return true}catch(e){return false}}\n"
            " return {go:go,duck:duck,fx:fx,jingle:jingle,beatStart:beatStart,beatStop:beatStop,setBgm:setBgm,setBeat:setBeat,notes:notes};")
    o = rep(o, "return {go:go,duck:duck,fx:fx,", "return {move:MOVE241,go:go,duck:duck,fx:fx,")   # 2026-12-17: Snd.move(移動音)
    # 2026-12-22(マップ演出の試作): 演出の効果音を鳴らす口。音はすべてコード(mapfx1222.js)。出口は master(音オフ・マイクの前のフェード・音量がそのまま効く)。音オフなら鳴らさない
    o = rep(o, "return {move:MOVE241,go:go,", "function fxp1222(f){try{if(!on||!init())return false;try{AC.resume()}catch(e){}f(AC,master);return true}catch(e){return false}}\n return {move:MOVE241,go:go,fxp:fxp1222,")
    # ---- 場面の絵は枠なし・フルブリード(タスク028): 画面の横と上にぴったり。会話欄とカンペは下のまま ----
    o = rep(o, '<canvas id="scene" width="320" height="150" aria-label="場面"></canvas>',
            '<canvas id="scene" width="320" height="150" aria-label="場面"></canvas>\n      <canvas id="sceneA" width="1536" height="960" aria-hidden="true" hidden></canvas>')
    o = rep(o, "#scene{display:block;width:100%;aspect-ratio:320/150;image-rendering:pixelated;border:3px solid var(--line);border-radius:6px;background:#222}", FULLBLEED_CSS)
    # ---- 天気(タスク122): 場面の屋外の絵に 色づけ＋雨/雪の重ね絵、室内は窓だけ。時刻の色づけはしない(旅の中の時刻=タスク117/032 のまま)。置き場所は tour-src/weather.js ----
    o = rep(o, "function storeSave(){", _rd('weather.js') + "\nWX.setPage('" + tz + "');\nfunction storeSave(){")
    # ---- 場面の環境音の口(対応表は art.js)。ミュート・マイク中の停止は今ある音の設定に合わせる ----
    o = rep(o, " function go(kind){want=kind||null;if(!AC)return;", " function go(kind){want=kind||null;if(window.__ambGo)window.__ambGo(want);if(!AC)return;")
    o = rep(o, "  if(!AC)return;clearTimeout(duckT);", "  if(window.__ambDuck)window.__ambDuck(flag);if(!AC)return;clearTimeout(duckT);")
    o = rep(o, "try{localStorage.setItem('kd_snd',v?'on':'off')}catch(e){}if(v){", "try{localStorage.setItem('kd_snd',v?'on':'off')}catch(e){}if(window.__ambSync)setTimeout(window.__ambSync,0);if(v){")
    o = rep(o, " var S=G.scene;\n if(d.story){S.turns.forEach(", " var S=G.scene;if(window.__ambScene)window.__ambScene(G.snd,d.bg);WX.scene(S);\n if(d.story){S.turns.forEach(")
    # ---- タスク236: 環境音の音量は「おんがく」のつまみに合わせる。「まわりの おと」(PREF.amb、はじめは ON)で消せる ----
    o = rep(o, " function setBgm(v){mv=.85*v/70;if(AC&&master)master.gain.value=mv}", " function setBgm(v){mv=.85*v/70;if(AC&&master)master.gain.value=mv;if(window.__ambSync)window.__ambSync()}")
    o = rep(o, "var PREF={bgm:70,beat:80,", "var PREF={bgm:70,amb:1,beat:80,")
    o = rep(o, "s2.appendChild(sSlider('おんがく(BGM・まちの おと)','bgm'));", "s2.appendChild(sSlider('おんがく(BGM・まちの おと)','bgm'));s2.appendChild(sToggle('まわりの おと','くうこう・えき・まち・うみの おと','amb'));")
    # ---- 正式な絵(PNG)の相手(タスク131): 背景がコード描画の場面。speaker.png があって読めたら、その絵を足もと(pby)に描く。読めなければ今までのドット絵 ----
    # タスク247(キング実機 2026-12-15): 正式な絵が読み込み中のあいだ(初回)に、旧いドット絵の人物が出ていた。読み込み中は何も描かず待ち、読めなかったとき(bad)だけドット絵にする
    o = rep(o, "  for(var i=0;i<n;i++){var map=speaker.m[i][0],pal=speaker.m[i][1],x=baseX+i*gap,y=147-map.length*4+(i===0?bob:0);\n   c.globalAlpha=.22;R('#000',x+4,145,44,4);c.globalAlpha=1;sp2(map,pal,x,y,4)}\n  if(spSay){var bx=baseX+22,by2=147-speaker.m[0][0].length*4-10;",
            "  var pimg=speaker.png&&typeof artImg==='function'?artImg('npc/'+speaker.png+'.png'):null;var pwt=pimg&&!pimg.bad&&!artOKimg(pimg)?1:0;if(pimg&&(pimg.bad||!artOKimg(pimg)||(speaker.pnh&&G.scene&&String(G.scene.vid).indexOf('hnd_')===0)))pimg=null;\n"
            "  if(pimg){var pw=pimg.naturalWidth,ph=pimg.naturalHeight,pcx=(speaker.pcx!=null?speaker.pcx:228)+spX,py0=(speaker.pby!=null?speaker.pby:147)-ph+(speaker.sit?0:bob);\n"
            "   if(!speaker.sit){c.globalAlpha=.22;R('#000',Math.round(pcx-pw*.3),145,Math.round(pw*.6),4);c.globalAlpha=1}\n"
            "   c.drawImage(pimg,Math.round(pcx-pw/2),py0);if(spSay){var pbx=Math.round(pcx+pw*.2),pby2=py0-12;R('#05070f',pbx-8,pby2-1,17,12);R('#f4f1e8',pbx-7,pby2,15,10);T('…',pbx,pby2+4,8,'#05070f')}}\n"
            "  else if(!pwt){for(var i=0;i<n;i++){var map=speaker.m[i][0],pal=speaker.m[i][1],x=baseX+i*gap,y=147-map.length*4+(i===0?bob:0);\n   c.globalAlpha=.22;R('#000',x+4,145,44,4);c.globalAlpha=1;sp2(map,pal,x,y,4)}\n  if(spSay){var bx=baseX+22,by2=147-speaker.m[0][0].length*4-10;")
    o = rep(o, "R('#f4f1e8',bx-7,by2,15,10);T('…',bx,by2+4,8,'#05070f')}}}\n\n/* ---------- マップ", "R('#f4f1e8',bx-7,by2,15,10);T('…',bx,by2+4,8,'#05070f')}}}}\n\n/* ---------- マップ")
    # ---- 新しい絵の場面を描く(art.js)。新しい絵でなければ今までの描き方 ----
    o = rep(o, "  if(A0&&A0.tick)A0.tick(p0,S0);\n  if(A0&&A0.bg)A0.bg(p0,S0);else",
            "  if(A0&&A0.tick)A0.tick(p0,S0);\n"
            "  /* 2026-12-22夜: 絵の1コマで例外が出ても、絵のループは止めない(前は1回の例外で止まり、そのあとの場面がぜんぶ止まった絵=背景だけになった)。回数は window.__ARTERR1222(テストが0を確かめる) */\n"
            "  var af1222=false;try{af1222=typeof ARTframe==='function'&&ARTframe(S0,A0,dt)}catch(e1222){af1222=true;window.__ARTERR1222=(window.__ARTERR1222||0)+1;if(window.__ARTERR1222<4)try{console.error('ARTframe',S0&&S0.vid,e1222)}catch(e2){}}\n"
            "  if(af1222){try{if(typeof WK1222!=='undefined')WK1222.draw(S0)}catch(e){}requestAnimationFrame(frame);return}\n  if(A0&&A0.bg)A0.bg(p0,S0);else")   # 2026-12-22: 絵の場面を描いたあと、横から歩いて登場する人を重ねる(walkin1222.js。ARTframe は包まない)
    # 2026-12-22夜: 絵のループ全体の保険。1コマの中で例外が出ても、次のコマを必ず予約する(例外は数えるだけ)
    o = rep(o, " requestAnimationFrame(frame)}\nwindow.addEventListener('resize',function(){if(G.view==='map')drawMapBg()});",
            " requestAnimationFrame(frame)}\nvar frame1222=frame;frame=function(ts){var ok=false;try{frame1222(ts);ok=true}catch(e1222){window.__ARTERR1222=(window.__ARTERR1222||0)+1;if(window.__ARTERR1222<4)try{console.error('frame',e1222)}catch(e2){}}if(!ok)requestAnimationFrame(frame)};\nwindow.addEventListener('resize',function(){if(G.view==='map')drawMapBg()});")
    # ---- 発話のAzure化(タスク127): 従来の say() は sayNative に。新しい say() は voice.js 側(azvoice.js) ----
    o = rep(o, "function say(text,rate,pitch,done,who){", "function sayNative(text,rate,pitch,done,who){")
    # ---- 自分の声のお手本(試作): お手本(sayD)は、端末に声パックがあれば自分の声。無ければ今までどおり(タスク114の端末の読み上げ) ----
    o = rep(o, "function sayD(text,rate,pitch,done){return say(text,rate,pitch,done,'demo')}", "function sayD(text,rate,pitch,done){if(typeof OWNV!=='undefined'&&OWNV&&OWNV.sayD(text,rate,pitch,done,function(){say(text,rate,pitch,done,'demo')}))return;return say(text,rate,pitch,done,'demo')}")
    o = rep(o, "npcMsg(line,whoNow());say(line,.9,G.scene.pitch,", "npcMsg(line,whoNow());sayNpc(line,.9,G.scene.pitch,")
    o = rep(o, " say(clarLine(heard),.9,G.scene.pitch,", " sayNpc(clarLine(heard),.9,G.scene.pitch,")   # タスク141: 聞き返しも話者本人の声。タスク211: 声は画面と同じ全文(clarLine)
    o = rep(o, " say(th,1,G.scene.pitch,gd(", " sayNpc(th,(typeof AZV!=='undefined'&&AZV?AZV.ackRate(th,G.scene.pitch):1),G.scene.pitch,gd(")   # タスク173: 相槌。ルルが話し相手のときだけ決定値(1.15)、人間のNPCは1.0のまま
    o = rep(o, "  say(T.npc,.95,T.pitch||S.pitch,function(){", "  sayNpc(T.npc,.95,T.pitch||S.pitch,function(){")
    o = rep(o, "stopSay();say(text,rate,Math.min(2,PREF.pitch),cb?g(cb):null)}", "stopSay();sayLulu(text,AZV.luStd,Math.min(2,PREF.pitch),cb?g(cb):null)}")   # タスク170: フォニックス(PHO)のルルは .65/.7/.8/.9 の古い速さだった。決定値(.95→1.15)にそろえる(rate 引数は無視)
    o = rep(o, "function luSayRaw(text,rate){say(text,rate||.8,Math.min(2,PREF.pitch))}", "function luSayRaw(text,rate){sayLulu(text,AZV.luStd,Math.min(2,PREF.pitch))}")   # タスク170: 同上(拍に合わせて鳴らす音節・語もルルの決定値の速さ)
    o = rep(o, "say(cueText(T.cue),.85,1.75,gd(function(){later(Math.max(500,1800-(Date.now()-t0))", "say(cueText(T.cue),AZV.luStd,1.75,gd(function(){later(Math.max(500,1800-(Date.now()-t0))")   # タスク170: ルルが代わりに言う(ヘルプ・自動救済)も .85 のままだった。本編の決定値(.95→1.15)にそろえる
    o = rep(o, "say(cueText(T.cue),.6,1,gd(function(){G.tries=0;", "say(cueText(T.cue),AZV.luStd,1,gd(function(){G.tries=0;")   # タスク170: 旧合宿の「Listen, then try again.」のおてほん(.6)も同様
    return o
FULLBLEED_CSS = (
 ".stage{margin:calc(-8px - env(safe-area-inset-top,0px)) calc(-1*max(16px,env(safe-area-inset-right,0px))) 0 calc(-1*max(16px,env(safe-area-inset-left,0px)))}\n"
 "@media (min-width:512px){.stage{margin-left:0;margin-right:0}}\n"
 "#scene,#sceneA{display:block;width:100%;border:0;border-radius:0;background:#222}\n"
 "#scene{aspect-ratio:320/150;image-rendering:pixelated}#sceneA{aspect-ratio:1536/960;image-rendering:-moz-crisp-edges;image-rendering:crisp-edges;image-rendering:pixelated}\n"   # タスク248: 人物のドットを拡大でぼかさない(#sceneA にも #scene と同じ pixelated。人物は NEAREST で #sceneA に描かれるので、あとは表示の拡大・縮小でぼかさなければ粒が保たれる)

 "#sceneView .stage #exitBtn,#sceneView .stage #tip,#sceneView .stage .setbtn{top:calc(6px + env(safe-area-inset-top,0px))}")
def song_js():
    sc = dict(who_en.deep(song_data.SONG_SCENE)); sc['listen'] = 1; sc['lobby'] = who_en.deep(song_data.LOBBY_HUB['lines'])
    rm = dict(who_en.deep(song_data.ROOM_SCENE)); rm['rest'] = 1   # ホテルの部屋(タスク051)
    pool = dict(who_en.deep(song_data.POOL_SCENE)); bar = dict(who_en.deep(song_data.BAR_SCENE))   # タスク077: プール(実在)・バー(枠組みのみ。有効化は BAR_READY の1か所)
    sc['barReady'] = 1 if song_data.BAR_READY else 0
    return _rd('song.js').replace('/*SONGDATA*/null', J(sc)).replace('/*ROOMDATA*/null', J(rm)).replace('/*POOLDATA*/null', J(pool)).replace('/*BARDATA*/null', J(bar)).replace('/*BARQDATA*/null', J(dict(who_en.deep(song_data.BARQ_SCENE))))   # タスク117: 閉まっているバー(朝・昼)
def pa_js():   # CAアナウンス・イベント(タスク048): ナイロビ(tour/)だけ。声は端末の中だけ(外へ送るコードなし)
    return _rd('pa.js').replace('/*PADATA*/null', J(dict((k, {'chunks': pa_data.chunks(k), 'text': pa_data.text(k)}) for k in pa_data.VARIANTS)))
def chant_js(base): return _rd('chant.js').replace('/*CHANTBASE*/', base)   # タイトルのチャント(タスク050): world/(開始・ループ)と tour/(続きから)に同じものを入れる
def art_js(base, sel): return _rd('art.js').replace("/*ARTBASE*/", base).replace("/*ARTSEL*/", sel).replace("/*AMB236*/null", J(amb236_data.js_table())) + "\n" + _rd('art240.js') + "\n" + _rd('sage1221.js')   # 2026-12-21: 賢者の広間・夢を縦長の全画面に。タスク236: 場面ごとの環境音の表

# ---- タスク168: 161の練習(合宿の場面 camp_demo1 と口の形 mth)を動かすための差しこみ。tour/ と13都市ページの両方で使う(同じ文字列を機械的に配る) ----
def break184_patches(o):
    # タスク184(後半10都市の型破り): 番ごとの条件 nk=カンペを出さない。耳学モードのカード(cueBlind)を、その番だけ使う。
    #   ・出るのは最初の1回だけ。1回つまずくと(失敗ルールのおてほんのあと)カンペを出して聞き直す=耳学(サポートカンペ付き)2 と同じ流れ。
    #   ・「こえを ださない モード」(単語タップ)と、音声認識のないブラウザ(SR なし=単語タップになる)では使わない(カンペが無いと押す単語が出せないため)。合宿・宣言(diag)でも使わない。
    #   ・耳学モード(2・3・4)では、もともとカンペが出ない番なので何も変わらない。
    o = rep(o, "function npcMsg(text,w){if(npcHide()){",
            "function nkOn(T){return !!(T&&T.nk&&SR&&!PREF.silent&&G.tries<1&&!G.camp&&G.scene&&G.scene.d&&!G.scene.d.camp78&&!T.diag)}\n"
            "var cueBlind0=cueBlind;cueBlind=function(T){return cueBlind0(T)||nkOn(T)};\n"
            "function npcMsg(text,w){if(npcHide()){")
    o = rep(o, "if(((PREF.mode===3&&G.tries===2)||(PREF.mode===4&&G.tries>=1))&&!G.camp&&!T.diag){showCue();return}",
            "if(((PREF.mode===3&&G.tries===2)||(PREF.mode===4&&G.tries>=1)||(T.nk&&SR&&!PREF.silent&&PREF.mode<2&&G.tries===1))&&!G.camp&&!T.diag){showCue();return}")
    o = rep(o, "var blind=cueBlind(T),card=el('div','cue'+(blind?' blind':'')", "var blind=cueBlind(T),card=el('div','cue'+(blind?' blind':'')+(blind&&nkOn(T)?' nk':'')")   # nk の番のカードに印(class nk)。見た目は耳学のカードと同じ
    return o

def camp161_patches(o, hub=True):   # hub=False: 都市のページ(窓口の差しこみ consent/desk が無い形の startScene)
    if not hub: o = rep(o, "function startScene(){\n clearPanel();var S=G.scene;\n", "function startScene(){\n clearPanel();var S=G.scene;if(S.d.camp78){gsReady();return}\n")
    else: o = rep(o, "function startScene(){\n clearPanel();var S=G.scene;if(S.d.hook==='consent'){consentScene(S);return}if(S.d.hook==='desk'){deskScene(S);return}", "function startScene(){\n clearPanel();var S=G.scene;if(S.d.camp78){gsReady();return}if(S.d.hook==='consent'){consentScene(S);return}if(S.d.hook==='desk'){deskScene(S);return}")
    o = rep(o, "function advance(){\n", "function advance(){\n if(G.scene&&G.scene.d&&G.scene.d.camp78){gsAfter();return}\n")
    if not hub: o = rep(o, "function onPass(){\n", "function onPass(){\n if(G.scene&&G.scene.d&&G.scene.d.camp78){gsRecDrop();Snd.jingle('pass');G.phase='pass';G.tries=0;later(450,advance);return}\n")   # 都市の onPass には diag の行が無い。入れる一文は hub と同じ
    else: o = rep(o, "function onPass(){\n var Td=G.scene&&G.scene.turns[G.ti];if(Td&&Td.diag){diagDone();return}\n", "function onPass(){\n if(G.scene&&G.scene.d&&G.scene.d.camp78){gsRecDrop();Snd.jingle('pass');G.phase='pass';G.tries=0;later(450,advance);return}\n var Td=G.scene&&G.scene.turns[G.ti];if(Td&&Td.diag){diagDone();return}\n")
    o = rep(o, "function onFail(){\n", "function onFail(){\n if(G.scene&&G.scene.d&&G.scene.d.camp78){gsFail();return}\n")   # 083: 合宿の失敗は専用の流れ(自分の声→お手本→言い直し)
    o = rep(o, "try{Snd.duck(1);r.start();listening=true;", "try{Snd.duck(1);if(G.scene&&G.scene.d&&G.scene.d.camp78)gsRecOn();r.start();listening=true;")   # 083: 聞き取りと同時に、自分の声を端末のメモリにだけ録る
    o = rep(o, "if(G.scene&&G.scene.d&&G.scene.d.camp78){gsRecDrop();Snd.jingle('pass');", "if(G.scene&&G.scene.d&&G.scene.d.camp78){if(GS&&GS.cur&&GS.cur.take&&typeof mthTakeEnd==='function'){mthTakeEnd(GS.cur);return}gsRecDrop();Snd.jingle('pass');")   # タスク161: ビフォー/アフターの録音(チェックモード限定)は、合否の音を鳴らさず、録れた声を受けとって先へ
    # ---- タスク164: 口の形の流れ(mth)の聞き取り。どれも mthOn()(口の形の流れの最中)のときだけ働く。通常の場面・ジムの合宿は今のまま ----
    o = rep(o, "  stopSay();resetCard();heardEl.className='heard live';heardEl.textContent='…';stat.className='stat';stat.textContent='';\n  var r;try{r=new SR()}catch(e){blocked('マイクが使えません');return}\n",
     "  stopSay();resetCard();heardEl.className='heard live';heardEl.textContent='…';stat.className='stat';stat.textContent='';\n"
     "  if(typeof mthOn==='function'&&mthOn()){\n"
     "   if(mthMicWait(start))return;   /* 直前の声が鳴りやんでから、少し空けてマイクを開く */\n"
     "   if(mthRecNow()){   /* ビフォー/アフター: 認識を使わず録音だけ(同時にマイクを2つ開かない) */\n"
     "    var q=mthRecListen(function(){if(rec===q&&listening){micLive(act);if(typeof mthBeep==='function')mthBeep()}},function(res){if(rec!==q)return;rec=null;listening=false;Snd.duck(0);if(!alive())return;setIdle();mthTakeDone(GS.cur,res)});\n"
     "    if(q){rec=q;listening=true;micPrep(act);Snd.duck(1);return}}}\n"
     "  var r;try{r=new SR()}catch(e){blocked('マイクが使えません');return}\n")
    o = rep(o, "   if(rs.isFinal){got=true;finish(alt.transcript,alt.confidence)}\n   else{lastInt=alt.transcript;heardEl.textContent=lastInt}};",
     "   if(rs.isFinal){got=true;if(typeof mthAlt==='function')alt=mthAlt(rs,tgToks)||alt;finish(alt.transcript,alt.confidence)}\n   else{lastInt=alt.transcript;heardEl.textContent=lastInt}};")
    o = rep(o, "   setIdle();if(got)return;\n   if(errCode==='network')",
     "   setIdle();if(got)return;\n   if(!lastInt&&!r.__aud&&(!errCode||errCode==='no-speech'||errCode==='aborted')&&typeof mthGhost==='function'&&mthGhost()){later(300,function(){if(alive()&&!rec&&(G.phase==='cue'||G.phase==='retry'||G.phase==='assist'))start()});return}   /* 164: 認識が始まらないまま終わったときは、黙って聞き直す */\n   if(errCode==='network')")
    o = rep(o, "r.onaudiostart=function(){if(rec===r&&listening)micLive(act)};", "r.onaudiostart=function(){r.__aud=1;if(rec===r&&listening)micLive(act)};")
    o = rep(o, "function noteWeak(T){if(!T||G.camp)return;var c=T.cue;", "function noteWeak(T){if(!T||G.camp)return;try{G.pcLast={cue:T.cue,ts:Date.now(),v:G.scene&&G.scene.vid}}catch(e){}var c=T.cue;")
    o = rep(o, "function npcHide(){if(!(PREF.mode>=1)||G.camp||!G.scene)return false;", "function npcHide(){if(!(PREF.mode>=1)||G.camp||!G.scene||(G.scene.d&&G.scene.d.camp78))return false;")
    o = rep(o, "function cueBlind(T){return (PREF.mode===2||(PREF.mode===3&&G.tries<2)||(PREF.mode===4&&G.tries<1))&&!G.camp&&", "function cueBlind(T){return (PREF.mode===2||(PREF.mode===3&&G.tries<2)||(PREF.mode===4&&G.tries<1))&&!G.camp&&!(G.scene&&G.scene.d&&G.scene.d.camp78)&&")
    o = rep(o, "function showMap(){\n G.view='map';", "function showMap(){\n if(typeof gsOff==='function')gsOff();\n G.view='map';")
    o = rep(o, "function showMap(){\n if(typeof gsOff==='function')gsOff();", "function showMap(){\n if(window.__lob241)__lob241.drop();\n if(typeof gsOff==='function')gsOff();")   # タスク241: 外(マップ)へ出たら、ロビーへ戻る印を消す
    o = break184_patches(o)
    o = ja223_patches(o)
    # ---- タスク240: 話している人を明るく・少し動かし、相手を暗くする。メッセージ欄の色分け(全ページ同じ) ----
    o = rep(o, "function drawFront(){", _rd('talk240.js') + "\nfunction drawFront(){")
    return o

# ---------- ナイロビ(tour/index.html) ----------
dn = dict(sub('sage_')); dn.update(sub('ticket_')); dn.update(sub('win_')); dn.update(sub('nbo_')); dn.update(sub('hnd_')); dn.update(sub('camp_'))
dn.update(fr_data.page_scenes(dl, 'nbo'))   # タスク242: ナイロビの歌手と友達になる場面(fr_nbo_meet。歌のショーのあと)
main = MAIN % dict(dlg=J(dn), sp=SPJS + SPW, bg=BGJS + BGN, world=WORLDJS, voice=VOICEJS, diag=DIAGJS, ev=EVJS, win=WINJS, sage=J(SAGE), arr=J(ARR), stay=J(STAY), air=J(AIR), dep=J(NDEP), hdep=J(HND_DEP), hret=J(HRET), eikai=J(EIKAI), camp=J(CAMP), nroom=J(NROOM), ids=J(TOUR_IDS))
main += _rd('check.js', main, 'nbo')
main += art_js('assets/art/', "function artIdFor(S){var g=S&&S.d&&S.d.bg,h=S&&S.hub&&S.ctx&&S.ctx.bg,v=String(S&&S.vid||''),k=/2$/.test(v)?'2':'1';if(g==='rtdesk')return'deskrtw';if(v==='nbo_ev_shop1')return'nzakka';if(/^nbo_/.test(v)){if(g==='checkinQ')return'ncheckin'+k;if(g==='security')return'nsec'+k;if(g==='duty')return'nduty'+k;if(g==='lounge')return'nlounge'+k;if(g==='gate')return'ngate'+k;if(g==='cabinQ')return'cabinQ';if(g==='javaK')return'javaK';if(g==='artK')return'artK'}if(/^hnd_/.test(v)){if(g==='checkinT')return'hcheckin_st';if(g==='checkinQ')return'hcheckin_ow';if(g==='security')return'hsec';if(g==='immigH')return'hexit';if(/^hnd_plane_/.test(v)){if(g==='cabinQ')return'hcabin_ow';if(g==='cabinT')return'hcabin_st'}}if(/^doh_/.test(v)&&g==='dimmig')return v==='doh_immig2'?'dimmig2':'dimmig';if(/^hnd_ev_ca_/.test(v))return 'cabinseat';if(/^hnd_ev_meal_/.test(v))return 'cabinmeal';if(g==='eikaiK')return'eikai';if(g==='campK')return'camp';return g==='npool'?'npool':g==='npoolq'?(TOD.isDay()?'npoolD':'npoolq'):g==='nbar'?'nbar':g==='nbarq'?'nbarQ':(h==='nlobby'||g==='nlobby')?'nlobby':g==='nsong'?'nsong':g==='safariK'?'nsafari':g==='marketK'?'nmarket':g==='nroom'?'nroom':g==='sim'?'simshop':(g==='sage'||h==='sage')?'sage':((g==='tdesk'||g==='rtmap')?'ticket':(g==='taxi'?'nairobi':(g==='immig'?'immig':(g==='baggage'?'bagclaim':(g==='hgateOW'?'hgate_ow':(g==='hgateST'?'hgate_st':null))))))}")   # 羽田の出発(タスク067): vid が hnd_ のとき bg checkinQ→hcheckin_ow・security→hsec・immigH→hexit、機内の会話(hnd_plane_)は cabinQ→hcabin_ow・cabinT→hcabin_st(hnd_ev_ca_/hnd_ev_meal_ の cabinseat・cabinmeal は従来どおり)。本編側だけ。# ナイロビ出発まわり(タスク054: bg が checkinQ/security/duty/lounge/gate で vid が nbo_ のとき。羽田・ドーハの同名の bg は対象外。末尾の 2 で2つ目の配置)・羽田の出発ゲート(タスク043。券で絵が出し分け)・賢者の広間(sage_1〜3の会話・賢者のメニュー)・チケット売り場(窓口の全場面 ticket_*・win_*。bg が tdesk か rtmap。タスク041)・ナイロビ到着(タクシー乗り場)・入国審査・手荷物受け取り(bg が baggage。ナイロビだけ。タスク045)
main += chat_js('hnd', 'assets/art/')   # タスク123: 世界の友達とスマホチャット
main += _rd('phocard.js').replace('/*PCDATA*/null', J(phocard_data.pick_payload()))   # タスク128: 失敗した音→フォニックスカード(43枚)の選び方(画面・通信・保存に触らない部品。camp.js が使う)
main += _rd('camp.js').replace('/*CAMPDATA*/null', J(camp_data.payload()))   # タスク078: 合宿デモ(ナイロビ tour/ だけ)
main += _rd('rhythm.js')   # タスク155: 合宿リズムタップ(チェックモード限定のテスト版。camp.js の GS を使う)
main += _rd('mouth.js') + _rd('overlay.js') + _rd('carl_theme.js') + _rd('carl.js')   # タスク167: カールおじさんの突然登場(161の練習を包む。mouth.js のあと)。タスク161: 口の形アニメ＋ルルの実演(チェックモード限定の試作版。camp.js の GS を使う)
main += chant_js('assets/song/') + song_js() + pa_js()   # 宣言文ソング(タスク049): テーマ(ホテルのロビーの歌手イベント)。チャントはタイトルの曲(タスク050)で再生は chant.js だけ。ナイロビ(tour/)だけ
main += _rd('crystal.js').replace('/*CRYSJPT*/null', json.dumps(window_data.CRYS_JP_TEXT, ensure_ascii=False)).replace('/*CRYSLU*/null', json.dumps(window_data.CRYS_LU, ensure_ascii=False)).replace('/*CRYSEN*/[]', json.dumps([window_data.DECL_SENT[i] for i in (0, 1, 6, 7, 8)], ensure_ascii=False)).replace('/*CRYSJP*/[]', json.dumps([window_data.DECL_SENT_JP[i] for i in (0, 1, 6, 7, 8)], ensure_ascii=False))   # 未来の声の水晶(試作・キング 2026-12-15): 宣言A(5文)。ナイロビ(tour/)だけ。声は端末の中だけ。声を作る部品は ../ptts/(pocket-tts-js, MIT)
main += _rd('crystal_cmp.js')   # 水晶の聞き比べ(チェックモード専用。window.__CHK が無ければ何もしない。入口は check.js の点検パネルだけ)
main += _rd('stumble1221.js')   # 2026-12-21(羽田の短縮 候補3)
main += _rd('wplane228.js')   # タスク228: 木の飛行機を拾う場面の絵(ゲートの絵の上に重ねる。ANIM.wp228)。ANIM と art.js のあと
o = ev_patches(common(src, 'Africa/Nairobi'))
o = rep(o, "(S.d.inter||[]).forEach(function(n){if(n.set&&n.set.gold)save.gold=1});storeSave();worldSync();",
        "(S.d.inter||[]).forEach(function(n){if(n.set&&n.set.gold)save.gold=1});if(S.d.keep&&/^[a-z0-9_]{1,16}$/.test(S.d.keep)){if(!save.keep||typeof save.keep!=='object')save.keep={};save.keep[S.d.keep]=1}storeSave();worldSync();")
# ---- 窓口フロー(タスク012)のためのエンジン側の追加。ナイロビ(tour)だけに入れる。ドバイ・ドーハは変えない ----
o = rep(o, "if(s0&&(s0.ticket==='star'||s0.ticket==='ow'))save.ticket=s0.ticket;",
        "if(s0&&(s0.ticket==='star'||s0.ticket==='ow'))save.ticket=s0.ticket;if(s0&&s0.win&&typeof s0.win==='object')save.win=s0.win;")
# 数字: 100万円台(1,074,300)と「5th」を言葉に直す(これまでは999まで)
o = rep(o, " if(n<1000)return [ONES[Math.floor(n/100)],'hundred'].concat(n%100?numWords(n%100):[]);return null}",
        " if(n<1000)return [ONES[Math.floor(n/100)],'hundred'].concat(n%100?numWords(n%100):[]);\n"
        " if(n<1e6)return numWords(Math.floor(n/1000)).concat(['thousand'],n%1000?numWords(n%1000):[]);\n"
        " if(n<1e9)return numWords(Math.floor(n/1e6)).concat(['million'],n%1e6?numWords(n%1e6):[]);return null}")
o = rep(o, "  if(/^[0-9]+$/.test(p)){var nw=numWords(parseInt(p,10));",
        "  var om=/^([0-9]+)(st|nd|rd|th)$/.exec(p);if(om&&ORD[+om[1]]){out=out.concat(ORD[+om[1]].split(' '));return}\n"
        "  if(/^[0-9]+$/.test(p)){var nw=numWords(parseInt(p,10));")
for _a, _b in SHARED: o = rep(o, _a, _b)   # 場面の部品(窓口・割りこみ・持ち越しで共有。ドーハ版にも同じものを入れる)
o = rep(o, "card=el('div','cue'+(blind?' blind':''));", "card=el('div','cue'+(blind?' blind':'')+(T.diag?' diag':''));")
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!T.diag&&!G.scene.d.nohelp)addHelp(T)}")
# タスク089: 宣言の文ごとの番(T.dp)では、大きいマイクを出す。話す人を番ごとに替える(T.cx)。clearPanel でマイクを消す
o = rep(o, " if(!G.camp&&!T.diag&&!G.scene.d.nohelp)addHelp(T)}", " if(!G.camp&&!T.diag&&!G.scene.d.nohelp)addHelp(T);\n if(T.dp&&typeof declMic==='function')declMic(act)}")
o = rep(o, "function clearPanel(){panel.textContent=''}", "function clearPanel(){panel.textContent='';if(typeof declMicOff==='function')declMicOff()}")
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
o = rep(o, " G.mute=null;var card=spans.length?spans[0].parentNode:null;",
        " G.mute=null;var card=spans.length?spans[0].parentNode:null;\n if(T.diag&&PREF.silent&&card){setupChips(act,stat,toks,spans,T);return}\n if(T.diag&&!PREF.silent&&card){var AZ=(T.diag==='decl'||T.diag==='decl_end')&&voiceAzureOn();if(AZ||SR){(AZ?setupDiagAz:setupDiag)(act,stat,toks,spans,T,card);return}}")
# 長いカンペは、ブザーも合格音もなく、いつも先へ進む
o = rep(o, "function onFail(){\n Snd.jingle('buzz');", "function onFail(){\n var Td=G.scene&&G.scene.turns[G.ti];if(Td&&Td.diag){diagDone();return}\n Snd.jingle('buzz');")
o = rep(o, "function onPass(){\n Snd.jingle('pass');", "function onPass(){\n var Td=G.scene&&G.scene.turns[G.ti];if(Td&&Td.diag){diagDone();return}\n Snd.jingle('pass');")
o = rep(o, "function finishScene(){\n var S=G.scene;",
        "function finishScene(){\n var S=G.scene;if(S.d&&S.d.win){save.seen[S.vid]=(save.seen[S.vid]||0)+1;storeSave();winAfter(S);return}")
o = rep(o, "function startScene(){\n clearPanel();var S=G.scene;", "function startScene(){\n clearPanel();var S=G.scene;if(S.d.hook==='consent'){consentScene(S);return}if(S.d.hook==='desk'){deskScene(S);return}")
o = rep(o, "if(evGate('enter',id,function(){enterPlace(id)}))return;if(pl.hub){enterHub(pl);return}",
        "if(evGate('enter',id,function(){enterPlace(id)}))return;if(pl.win&&!save.ticket){winStart();return}if(pl.hub){enterHub(pl);return}")
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + WINCSS + VOICECSS)
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ナイロビ</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, "worldMark('dubai')", "worldMark('nairobi')")
o = rep(o, "function runStory(vid){startVid(G.scene.pl,vid,'hub')}",
        "function runStory(vid){if(vid==='ticket_star'||vid==='ticket_ow'){save.ticket=vid==='ticket_star'?'star':'ow';storeSave()}startVid(G.scene.pl,vid,'hub')}")
# 場面のあと: 窓口→到着 / 搭乗ゲート→出発(機内の前) / 機内→世界マップの飛ぶ画面→ドーハ
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}"
        "if(S.pl.id==='qplane'){worldAt('nairobi');Snd.go(null);location.href=window.__CHK?'doha/?check=1':'../world/?fly=doha';return}"
        "if(S.pl.id==='hplane'){worldAt('haneda');Snd.go(null);location.href=window.__CHK?'./?check=1':'../world/?fly=nairobi';return}"
        "if(S.pl.id==='ticket'&&save.ticket){setMode('hdep');showMap();return}showMap();"
        "}")
o = rep(o, KBASE, KBASE + "K.sage=K.hall;K.tdesk=K.info;K.rtdesk=K.info;"
        + MM231.k('nbo', 'nbo') + MM231.k('hnd', 'hnd'))   # タスク231: ナイロビと羽田は別の楽器(羽田は今までナイロビの音 nbo をそのまま使っていた)。メロディは全都市同じ
o = rep(o, "if(G.view==='map'&&MODE!==k)setMode(k)",
        "if(G.view==='map'&&MODE!==k){if(k!=='sage'&&!save.ticket&&!window.__CHK){setMode('sage');G.at='ticket';placeWalkers('ticket',true);return}setMode(k)}")
o = rep(o, REC, record('ナイロビ', True))
# ---- タスク188: 冒頭の再構成。最初の賢者は逆再生の固定音声＋日本語字幕(window.js の revScene)。チケットはプレイヤーが選ぶ(pickScene)。
#      通常モードで賢者の広間に入ると、メニュー(英語の会話 sage_1・sage_3 と英語の呼びかけ)ではなく、逆再生の4行から。チェックモードは従来のメニュー＋「188」の入口 ----
o = rep(o, "if(S.d.hook==='desk'){deskScene(S);return}", "if(S.d.hook==='desk'){deskScene(S);return}if(S.d.hook==='rev'){revScene(S);return}if(S.d.hook==='pick'){pickScene(S);return}")
o = rep(o, "function enterHub(pl){\n", "function enterHub(pl){\n if(pl&&pl.id==='sage'&&!window.__CHK&&!save.ticket){revStart();return}\n")
o = trip_patches(o, 'tour')
o = rep(o, "if(MODE!=='arr'&&MODE!=='dep')return false;", "if(MODE!=='arr'&&MODE!=='dep'&&MODE!=='hdep')return false;")   # 羽田の出発も、上から順に開く
o = rep(o, "setMode('hdep');showMap();return}showMap();", "setMode('hdep');showMap();return}showMap();})")
o = rep(o, "function refreshMap(){\n", "/* 券ごとに場面が分かれる場所は、いまの券の場面だけを数える */\nfunction vv(p){return (p.tkv&&p.tkv[save.ticket])||p.v}\nfunction refreshMap(){\n")
o = rep(o, "TOTALV=PLACES.reduce(function(a,p){return a+p.v.length},0)", "TOTALV=PLACES.reduce(function(a,p){return a+vv(p).length},0)", 2)
o = rep(o, "p.v.forEach(function(){dd.appendChild(el('i'))})", "vv(p).forEach(function(){dd.appendChild(el('i'))})")
o = rep(o, "p.v.forEach(function(v,i){var on=(save.seen[v]||0)>0;dots[i].classList.toggle('on',on);if(on)c0++});n.classList.toggle('done',c0===p.v.length)",
        "var vs=vv(p);vs.forEach(function(v,i){var on=(save.seen[v]||0)>0;if(dots[i])dots[i].classList.toggle('on',on);if(on)c0++});n.classList.toggle('done',c0===vs.length)")
o = rep(o, "PLACES.forEach(function(p){p.v.forEach(function(v){if(save.seen[v])d++})});for(var i=0;i<TOTALV", "PLACES.forEach(function(p){vv(p).forEach(function(v){if(save.seen[v])d++})});for(var i=0;i<TOTALV")
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;", "function pickV(pl){\n var ids=(pl.tkv&&pl.tkv[save.ticket])||pl.v,min=1e9;")
# 羽田の出発のタブ: 券を買って、まだ羽田にいるあいだだけ出す。最初の画面も、そのあいだは羽田の出発
# 券を買ったあとは 賢者のタブを出さない(賢者と窓口は 出発前の場面)
o = rep(o, "b.classList.toggle('on',b.dataset.m===MODE)});", "b.classList.toggle('on',b.dataset.m===MODE);if(b.dataset.m==='sage')b.hidden=!!save.ticket&&!window.__CHK;if(b.dataset.m==='hdep')b.hidden=!hdepOn()&&!window.__CHK;if(b.dataset.m==='hret')b.hidden=!hretOn()&&!window.__CHK;if(b.dataset.m==='camp')b.hidden=true});")
o = rep(o, "dep:['#e9e2f2','#d9d0e8','#8a7ac0']}[MODE]", "dep:['#e9e2f2','#d9d0e8','#8a7ac0'],sage:['#e4dff2','#d3cbe8','#8a7ac0'],hdep:['#dfe6f2','#cdd7ea','#8a98c0'],hret:['#dfe6f2','#cdd7ea','#8a98c0'],stay:['#efe4c4','#e2d3a6','#c9a05a'],eikai:['#efe4c4','#e2d3a6','#c9a05a'],camp:['#efe4c4','#e2d3a6','#c9a05a']}[MODE]")   # 058: 滞在タブの地図の色(明るい砂色。暗くしない)
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#2f7a4a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
# タスク126: 賢者・羽田・ナイロビの地図は実地理の背景(sage / haneda / nairobi。920×1610)。賢者は 055 の引き伸ばし(960×1536・100%×100%)をやめ、全体が入る盤面にそろえる(下の citymap_patch)。
o = citymap_patch(o, {'sage': 'sage-map-bg-v1.png', 'hdep': 'haneda-map-bg-v1.png', 'hret': 'haneda-map-bg-v1.png', 'arr': 'nairobi-map-bg-v1.png', 'stay': 'nairobi-map-bg-v1.png', 'air': 'nairobi-map-bg-v1.png', 'dep': 'nairobi-map-bg-v1.png', 'eikai': 'nairobi-map-bg-v1.png'})   # camp(場所なしのデモ)は今までの描画
# タスク055: ノードの余白。カード=内側に8px(アイコンが枠に触れない)、札=縦に余白(下を厚め)
o = rep(o, ".node{position:absolute;width:66px;height:66px;margin:-33px 0 0 -33px;padding:0;", ".node{position:absolute;width:66px;height:66px;margin:-33px 0 0 -33px;padding:8px;")
o = rep(o, "border:2px solid var(--brown);border-radius:6px;padding:0 6px}", "border:2px solid var(--brown);border-radius:6px;padding:4px 10px 6px;line-height:14px}")
o = rep(o, "#map.dense .node .nm{top:51px;font-size:10px;padding:0 4px}", "#map.dense .node .nm{top:51px;font-size:10px;padding:3px 8px 5px;line-height:13px}")
# 札が縦に伸びた分、進捗ドットを札の下(5px あけて)へ。札は行の高さを固定(14px/dense 13px)して、フォントで高さが変わらないようにする
o = rep(o, ".node .dots{position:absolute;bottom:-14px;", ".node .dots{position:absolute;top:103px;")
o = rep(o, "#map.dense .node .dots{bottom:-12px}", "#map.dense .node .dots{top:81px}")
o_pre = o   # 終わりの場面の土台(エンジンの部品はナイロビと同じ)
# ---- 宣言文ソング(タスク049): ナイロビ(tour/)だけ。終わりの場面・ドーハには入れない ----
# 場所に入る: ホテルのロビー(listen)は「聴くだけ」の場面へ(出来事の割りこみ・発音の流れは通らない)
o = rep(o, "function runStory(vid){", "function runStory(vid){if(window.__lobbyPick&&window.__lobbyPick(vid))return;")   # タスク066: ロビーの案内の3択(ショータイム・プール・Balcony Bar)
o = rep(o, "function enterPlace(id){var pl=PBY[id];if(evGate(", "function enterPlace(id){var pl=PBY[id];if(pl.listen){songListen(pl);return}if(pl.rest){roomRest(pl);return}if(evGate(")
# 場所を上から順に開く決まり: 場面の数が空の場所(ホテルのロビー・ホテルの部屋。任意)は「遊んだか」の数に入れず、飛ばして次の場所を開く(タスク051)
o = rep(o, "if(!placeSeen1228(PLACES[k]))return true}return false}", "if(PLACES[k].v.length&&!placeSeen1228(PLACES[k]))return true}return false}")
# オープニングのチャント: 賢者の広間の最初の会話の「GO！」(最初の操作)を押したあとに鳴らす
o = rep(o, "b.addEventListener('click',function(){GO190.mark(S);intro190Off();if(S.d.story)playInter(-1,npcTurn);else npcTurn()});if(sk190)b.click()}", "b.addEventListener('click',function(){GO190.mark(S);intro190Off();if(window.__songGo)window.__songGo(S);if(S.d.story)playInter(-1,npcTurn);else npcTurn()});if(sk190)b.click()}")
# 場面が変わったら、曲を鳴らしてよい場面にいるかを確かめる(離れたらすぐ止める)
o = rep(o, "function clearTimers(){G.timers.forEach(clearTimeout);G.timers=[];clearInterval(G.typeTimer)}", "function clearTimers(){G.timers.forEach(clearTimeout);G.timers=[];clearInterval(G.typeTimer);if(window.__songWatch)setTimeout(window.__songWatch,0)}")
# 場面の数が空の場所(ホテルのロビー)に「済」の印を出さない
o = rep(o, "n.classList.toggle('done',c0===vs.length)", "n.classList.toggle('done',vs.length>0&&c0===vs.length)")
# 記録(kanpe-tour-save-v1)がない初回だけ: マップでなく 賢者の広間に入り、賢者の最初の会話(sage_1)を開く(タスク022)
o = rep(o, "function storeSave(){", "var TOUR_FRESH=(function(){try{return localStorage.getItem(SAVEKEY)===null}catch(e){return false}})();\nfunction storeSave(){")
# ---- CAアナウンス・イベント(タスク048): ナイロビ(tour/)だけ ----
# 設定の注意書き(声の扱い)と、マイク画面のカンペの見た目。終わりの場面(o_pre のあと)には入れない
o = rep(o, SNOTE_NEW, SNOTE_TOUR)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + _rd('pa.css') + _rd('freetalk.css') + _rd('camp.css') + _rd('carl.css') + _rd('karaoke.css'))
o = camp161_patches(o)   # タスク078・083・161・164 の差しこみ(タスク168で関数にまとめた。中身は変えていない)
# ---- タスク116: 賢者が声を預かる(賢者の水晶の残響)。sage_1 の d.echo の番だけ効く。声は端末のメモリにだけ置き、保存しない ----
o = rep(o, "if(G.scene&&G.scene.d&&G.scene.d.camp78)gsRecOn();r.start();listening=true;", "if(G.scene&&G.scene.d&&G.scene.d.camp78)gsRecOn();if(typeof DREC!=='undefined')DREC.echoArm();r.start();listening=true;")
o = rep(o, "function onPass(){\n if(G.scene&&G.scene.d&&G.scene.d.camp78){", "function onPass(){\n if(typeof DREC!=='undefined'&&DREC.echoPass(onPass))return;\n if(G.scene&&G.scene.d&&G.scene.d.camp78){")
o = rep(o, "function onFail(){\n if(G.scene&&G.scene.d&&G.scene.d.camp78){gsFail();return}\n", "function onFail(){\n if(typeof DREC!=='undefined')DREC.echoFail();\n if(G.scene&&G.scene.d&&G.scene.d.camp78){gsFail();return}\n")
o = rep(o, " Snd.jingle('buzz');A_shake();G.tries++;\n", " Snd.jingle('buzz');A_shake();G.tries++;try{stumble1221()}catch(e){}\n")   # 2026-12-21(羽田の短縮 候補3): 初めてつまずいたときに1回だけ「言えないときは、ルルが助けてくれます。」   # 083: 聞き取りと同時に、自分の声を端末のメモリにだけ録る
# ---- 合宿のカード(タスク128): 「ヘルプを使い切ったあとの強化合宿へ」の入口は、タスク199で ヘルプの回数ごと無くなった(addHelp はいつも『ヘルプ』。camp.js の gsFromHelp は呼ばれない)。
o = rep(o, "if(typeof gsOff==='function')gsOff();\n G.view='map';", "if(typeof gsOff==='function')gsOff();if(typeof DREC!=='undefined')DREC.off();\n G.view='map';")   # 116: 地図に出るとき、録音と再生をやめる
# 羽田の機内の会話が終わったとき、ほかの出来事より先に差しこむ(最初の長距離便で1回)
o = rep(o, "if(evGate('after',S.pl.id,function(){G.scene=S;finishScene()}))return}",
        "if(window.PA&&PA.gate(S,function(){G.scene=S;finishScene()}))return;if(evGate('after',S.pl.id,function(){G.scene=S;finishScene()}))return}")
# 食事の場面(pre='own')は、最初の台詞の前に チャイム→自分の声の放送 を流す
o = rep(o, "later(700,function(){playInter(-1,npcTurn)});return}", "var go0=function(){playInter(-1,npcTurn)};if(S.d.pre==='own'&&window.PA)PA.pre(S,go0);else later(S.d.idelay||700,go0);return}")   # 116: 夢の導入(idelay)は少し長く見せる
# 機内のチャイム(自作の3音。搭乗案内と同じ音)
o = rep(o, "else if(k==='sparkle'){tone(1568", "else if(k==='pachime'){chime(t0,.08)}else if(k==='sparkle'){tone(1568")
# 便が終わる(ナイロビへ・ドーハへ飛ぶ)とき、声を消す
o = rep(o, "if(S.pl.id==='qplane'){worldAt('nairobi');", "if(S.pl.id==='qplane'){if(window.PA)PA.discard();worldAt('nairobi');")
o = rep(o, "if(S.pl.id==='hplane'){worldAt('haneda');", "if(S.pl.id==='hplane'){if(window.PA)PA.discard();worldAt('haneda');")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode(save.ticket?(hdepOn()?'hdep':(hretOn()?'hret':'arr')):'sage');\n"
        "if(/[?&]pho=/.test(location.search)||window.__CHK){}else {CHANT.resume(TOUR_FRESH&&!save.ticket);TRIP.enter(function(){if(TOUR_FRESH&&!save.ticket){revStart()}},'tour')}if(window.__CHK){try{PBY.sage.menu.unshift(['(211) Sage: first words','sage_rev'],['(221) Ticket choice','pick221'])}catch(e){}}\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056: ?check=1 のときだけ効く(専用の記録)
# ---- タスク211: 羽田の日本語チュートリアル(場面ごとにルルのヒントを1つ。GO！が出る回=その場所の1回目だけ) ----
o = rep(o, "function startScene(){", _rd('hint211.js') + "\nfunction startScene(){")
o = rep(o, "if(!sk190){panel.appendChild(b);", "if(!sk190){hint211(S);panel.appendChild(b);")
o = onemap_patch(o, 'tour', {'hdep': HND_DEP, 'hret': HRET, 'arr': ARR, 'stay': STAY, 'air': AIR, 'dep': NDEP, 'eikai': EIKAI})   # タスク198
os.makedirs(os.path.join(ROOT, 'tour'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'index.html'), 'w', encoding='utf-8').write(o)
print('nairobi built', len(o), 'bytes; dialogues', len(dn), 'words', sum(len(v['words']) for v in dn.values()))

# ---------- ドーハ(tour/doha/index.html) ----------
dd = sub('doh_')
# ドーハの外の絵の昼夜(dohNight)も 旅の中の現地時刻(タスク032 / 020-3)
BGD_T = rep(BGD, "var h=+new Intl.DateTimeFormat('en-GB',{timeZone:'Asia/Qatar',hour:'2-digit',hourCycle:'h23'}).format(new Date());", "var h=TRIP.hourNow('Asia/Qatar');")
main = MAIN_DOH % dict(dlg=J(frm(dd, 'doh')), sp=SPD, bg=BGD_T, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(DARR), city=J(DCITY), dep=J(DDEP), ids=J(DOH_IDS))
main += _rd('check.js', main, 'doha')
main += art_js('../assets/art/', "function artIdFor(S){var g=S&&S.d&&S.d.bg,v=String(S&&S.vid||'');if(/^doh_/.test(v)&&g==='dimmig')return v==='doh_immig2'?'dimmig2':'dimmig';if(v==='doh_city_h1')return'hotel';if(v==='doh_city_c1'||v==='doh_city_c2'||v==='doh_city_c3'||v==='doh_ev_j_ask')return'dcorn';if(/^doh_city_t[123]$/.test(v)||v==='doh_ev_h_prayer'||v==='doh_city_s2')return'dalley';if(/^doh_city_s[13]$/.test(v))return'dsouq';if(v==='doh_sim2')return'dsim2';if(v==='doh_city_h4')return'hotel2';var m={dbag:'dbag',dsim:'dsim',dtaxi:'dtaxi',dmetro:'dmetro',chotel:'dlobby',crest:'drest',cbreak:'dbreak',dcheck:'dcheck',dsouth:'dsouth',dtrain:'dtrain',dorch:'dorch',dlng:'dlng',dgate:'dgate',dcabin:'dcabin'};if(/^doh_/.test(v)&&g&&m[g])return m[g];var h=S&&S.hub&&S.ctx&&S.ctx.bg;if(h==='dtaxi'||h==='dgate')return h;return null}")   # 残り23場面+ハブ2つ(タスク133): 場面の bg で振り分け(doh_sim2 は列のとなりの人=dsim2・doh_city_h4 のチェックアウトは h1 と同じフロントの絵=hotel2)。ハブ(乗り場 dtaxi・ゲート dgate)は S.hub の ctx.bg。# ホテルのフロント / 入国審査・出国審査の実画(タスク064。bg が dimmig で vid が doh_ のとき) / コルニーシュ(タスク070) / スークの路地(夜。t1〜t3と割りこみ「祈り」。タスク071) / スークの広場(昼。店の3場面を店先の広場の絵で統一。タスク071)
main += chat_js('doh', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Asia/Qatar'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ドーハ</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('doha')")   # タスク023: 出発の場所を全部あそんだら印(PLACES_AIR=PLACES_DDEP)
# 地図: 市内は湾の弧、出発は2つの広場＋列車。地図のあとの音楽はモードの曲(ドーハの曲)
o = rep(o, "if(cty){g.fillStyle='#e8f0f4';g.fillRect(0,ch-8,cw,8);g.fillStyle='#9ad0e4';g.fillRect(0,ch-6,cw,6);return}",
        "if(cty){dohCityBg(g,cw,ch);return}if(MODE==='dep')dohDepBg(g,cw,ch);")
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# seq=1 の場所は、場面を上から順に出す(物語の順番: 道をきく→お茶→ルルがいない など)
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
# 場面のあと: 乗り場(タクシー・メトロ)→市内のタブ / 機内→クリアの印をつけて世界マップへ
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}"
        "if(S.vid==='doh_dep_plane'){worldMark('doha');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}"
        "showMap();if(S.pl.id==='dride')setMode('city')}")
o = rep(o, KBASE, KBASE +
        MM231.k('doh', 'doh') + MM231.k('dohc', 'doh'))   # タスク231: 空港も街も、ドーハの楽器で全都市と同じメロディ(街のタブは doh に、dohc は名前だけ残す)
o = rep(o, REC, record('ドーハ'))
o = trip_patches(o, 'doha')
o = rep(o, "showMap();if(S.pl.id==='dride')setMode('city')}", "showMap();if(S.pl.id==='dride')setMode('city')})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#8a1538';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'doha');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
o = onemap_patch(o, 'doha', dict(ORDER_GROUPS[OM_CODE['doha']]))   # タスク198
os.makedirs(os.path.join(ROOT, 'tour', 'doha'), exist_ok=True)
o = lulu_cx_patch(o)   # 寄り道の会話のルルの一言を、ルルの名札と声で出す
o = citymap_patch(o, 'doha-map-bg-v1.png')   # タスク126
open(os.path.join(ROOT, 'tour', 'doha', 'index.html'), 'w', encoding='utf-8').write(o)
print('doha built', len(o), 'bytes; dialogues', len(dd), 'words', sum(len(v['words']) for v in dd.values()))
print('missing IPA:', missing)

# ---------- ロヴァニエミ(tour/rovaniemi/index.html。タスク065) ----------
dr = sub('rvn_')
main = MAIN_RVN % dict(dlg=J(frm(dr, 'rvn')), sp=SPR, bg=BGR, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(RARR), stay=J(RSTAY), dep=J(RDEP), ids=J(RVN_IDS))
main += _rd('check.js', main, 'rovaniemi')
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||'');if(v==='rvn_ev_shop2')return'rsouv';return /^rvn_lobby[12]$/.test(v)?'rvnlobby':/^rvn_village[12]$/.test(v)?'rvillage':/^rvn_post[12]$/.test(v)?'rpostoffice':/^rvn_hotel[12]$/.test(v)?'rhotel':/^rvn_santa[12]$/.test(v)?'rsanta':/^rvn_checkin[12]$/.test(v)?'rchk':/^rvn_sec[12]$/.test(v)?'rsec':/^rvn_shop[12]$/.test(v)?'rshop':/^rvn_ahkio[12]$/.test(v)?'rahk':/^rvn_gate[12]$/.test(v)?'rgate':null}")   # 実画: 到着ロビー(rovaniemi-arrivals-v1.png＋オーロラ strip)・村の広場(072。オーロラ・煙・きらめき)・郵便局(072。暖炉の炎)。ほかはコード描画
main += chat_js('rvn', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
main += _rd('aurora.js')   # タスク179: オーロラの夜(DAY 9。ホテルの夜の場面がその日を終えるとき、夜の1枚の前に全画面で。WebGL。使えないときは静止画)
main += _rd('rvnnight.js')   # ホテルの夜の作り直し(キング 2026-12-15): ホテルの夜の作り直し(ロビーのあと▶オーロラ/部屋・無作為3段階・寝る前の会話。ロヴァニエミのページだけ)
o = ev_patches(common(src, 'Europe/Helsinki'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ロヴァニエミ</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('rovaniemi')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_RARR)
o = rep(o, "dep:['#e9e2f2','#d9d0e8','#8a7ac0']}[MODE]", "dep:['#e9e2f2','#d9d0e8','#8a7ac0'],stay:['#e4eef6','#d3e0ee','#8aa8c8']}[MODE]")   # 滞在タブの地図の色(072。到着・出発は既存の色)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap();/*RVN_END*/}")
# 音: 基本は静か(低い風だけ)。やわらかい弦(カンテレ風)を、ときどき1音。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        "K.rvn={bpm:function(){return 54},amb:function(){loopNoise(220,.5,.010,.06,.005,'lowpass')},"
        "st:function(s,t,e){var KR=[60,62,65,67,69,67,65,62];if(s%8===0)pluck(hz(KR[(s>>3)%8]),t,e*4,ngt?.05:.07);"
        "if(s%32===0)tone(hz(36),t,e*28,'sine',.05,.6)}};"
        + MM231.k('rvnmap', 'rvn'))   # タスク231: 地図はロヴァニエミの楽器で全都市と同じメロディ(rvnmap)。K.rvn(静かな音)はオーロラの場面(aurora.js)のために残す
o = rep(o, REC, record('ロヴァニエミ'))
# ---- タスク159: コード描画の場面(背景の実画が届くまで)のキングとルルを、旧いドット(HEROMAP・BUDDYMAP)から今の絵(前向きの立ち絵を小さくした cd159-*。tour-src/art/prep_codehero159.py)へ。
#      大きさ: キングの頭24px=今までと同じ(相手の n144- は頭25px。比1.04)。足もと y=147・立つ場所の中心も今までと同じ。絵が読めないときは今までのドット。背景は触らない
o = rep(o, "function drawFront(){",
        "function cdWait(n){var i=typeof artImg==='function'?artImg('npc/cd159-'+n+'.png'):null;return !!(i&&!i.bad&&!artOKimg(i))}   /* タスク247: 読み込み中は旧いドットを出さず待つ */\n"
        "function cdImg(n){var i=typeof artImg==='function'?artImg('npc/cd159-'+n+'.png'):null;return i&&!i.bad&&artOKimg(i)?i:null}\n"
        "function cdLit(img,x,y){if(!(typeof SPK!=='undefined'&&SPK.lit('lulu')))return;var k=.5+.5*Math.sin(t*6.2832/1.6),o=cdLit.o||(cdLit.o=document.createElement('canvas'));o.width=img.naturalWidth;o.height=img.naturalHeight;"
        "var g=o.getContext('2d');g.clearRect(0,0,o.width,o.height);g.drawImage(img,0,0);g.globalCompositeOperation='source-in';var LC=typeof ARTLITC!=='undefined'?ARTLITC:{col:'#ffe600',spread:1.25};g.fillStyle=LC.col;g.fillRect(0,0,o.width,o.height);g.globalCompositeOperation='source-over';"
        "c.save();c.globalAlpha=.55+.45*k;c.shadowColor=LC.col;c.shadowBlur=(6+6*k)*LC.spread;[[2,0],[-2,0],[0,2],[0,-2]].forEach(function(d){c.drawImage(o,x+d[0],y+d[1])});c.restore()}\n"
        "function drawFront(){")
o = rep(o, "if(OUT.hvis){c.globalAlpha=.22;R('#000',hx+4+OUT.hdx,145,44,4);c.globalAlpha=1;sp2(hm,hpal,hx+OUT.hdx,147-hh+OUT.hdy,4)}",
        "if(OUT.hvis){c.globalAlpha=.22;R('#000',hx+4+OUT.hdx,145,44,4);c.globalAlpha=1;var cdK=hk?null:cdImg('king');if(cdK)c.drawImage(cdK,Math.round(hx+24-cdK.naturalWidth/2+OUT.hdx),147-cdK.naturalHeight+OUT.hdy);else if(hk||!cdWait('king'))sp2(hm,hpal,hx+OUT.hdx,147-hh+OUT.hdy,4)}")
o = rep(o, "pxLit('lulu',ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4);sp2(ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4);",
        "var cdL=ab?null:cdImg('lulu');if(cdL){var cdx=Math.round(lx+20-cdL.naturalWidth/2),cdy=by+BUDDYMAP.length*4-cdL.naturalHeight;cdLit(cdL,cdx,cdy);c.drawImage(cdL,cdx,cdy)}else if(ab||!cdWait('lulu')){pxLit('lulu',ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4);sp2(ab?BUDDYAB:BUDDYMAP,ab?BPALAB:BPAL,lx,by,4)}")
o = trip_patches(o, 'rovaniemi')
o = rep(o, "showMap();/*RVN_END*/}", "showMap()})}")
# タスク179: ホテルの夜(rhotel)の場面がその日を終えるとき、夜の1枚(TRIP.afterScene)の前にオーロラの場面をはさむ(aurora.js の __aurGate。条件に合わないときは素通し)。進行・セーブには何も書かない
_AUR_OLD = "(window.__CHK?function(a,c){c()}:TRIP.afterScene)(S,function(){if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()})}"
o = rep(o, _AUR_OLD, "var aurK=function(){" + _AUR_OLD[:-1] + "};if(window.__aurGate)window.__aurGate(S,aurK);else aurK()}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#2a5a8a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'rovaniemi');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
o = onemap_patch(o, 'rovaniemi', dict(ORDER_GROUPS[OM_CODE['rovaniemi']]))   # タスク198
o = rep(o, "\nvar phoQ", "\n" + _rd('mapfx1222.js') + "\nvar phoQ")   # 2026-12-22 マップ演出の試作(解放・スタンプ・出発ゲート・歩く2人)。キングの判定まではロヴァニエミのページだけ
os.makedirs(os.path.join(ROOT, 'tour', 'rovaniemi'), exist_ok=True)
o = citymap_patch(o, 'rovaniemi-map-bg-v1.png')   # タスク126
o = lulu_cx_patch(o)   # 寄り道の会話のルルの一言を、ルルの名札と声で出す
open(os.path.join(ROOT, 'tour', 'rovaniemi', 'index.html'), 'w', encoding='utf-8').write(o)
print('rovaniemi built', len(o), 'bytes; dialogues', len(dr), 'words', sum(len(v['words']) for v in dr.values()))
print('missing IPA (all):', missing)

# ---------- アテネ(tour/athens/index.html。タスク090 到着・タスク091 街と出発) ----------
da = sub('ath_')
main = MAIN_ATH % dict(dlg=J(frm(da, 'ath')), sp=SPA + SPMER, bg=BGA, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(AARR), city=J(ACITY), dep=J(ADEP), opt=J(AOPT), ids=J(ATH_IDS))
main += _rd('check.js', main, 'athens')
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||'');if(v==='ath_immig1')return'athimm1';if(v==='ath_immig2')return'athimm2';if(v==='ath_taxi1')return'athtaxi';if(v==='ath_transit1'||v==='ath_transit2')return'athmetro';if(v==='ath_cafe1'||v==='ath_cafe2'||v==='ath_cafe3'||v==='ath_cafe4')return'athcafe';if(v==='ath_shop1')return'athshop';if(v==='ath_hotel1')return'athhotel';/*2026-12-17 完成背景に差し替え(README-指示書.md の対応表)*/var AX={ath_x_acro_ticket:'athacro',ath_x_acro_guard:'athacro',ath_x_acro_view:'athview',ath_x_museum_desk:'athmdesk',ath_x_museum_cafe:'athmcafe',ath_x_anafi_cat:'athanafi',ath_x_lyca_sunset:'athlyca',ath_x_market_olive:'athmarket',ath_x_market_fish:'athmarket',ath_x_mona_flea:'athflea',ath_x_coffee_freddo:'athfreddo',ath_hotel2:'athbfast',ath_hotel3:'athlobby',ath_x_hotel_roof:'athroof'};if(Object.prototype.hasOwnProperty.call(AX,v))return AX[v];if(/^ath_x_/.test(v))return'athcafe';/*寄り道の残りは街の背景(足りない背景は報告書)*/if(v==='ath_checkin1')return'athck';if(v==='ath_depimmig1'||v==='ath_gate1')return'athdep';var h=S&&S.hub&&S.ctx&&S.ctx.bg;if(h==='ataxi')return'cbathtaxi';return null}")   # 実画: 到着(athens-arrival)・街(athens-street / athens-hotel)・出発(athens-departure)。読めないときは BGA(コード描画)にもどる
main += chat_js('ath', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Europe/Athens'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 アテネ</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('athens')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_AARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 客引き→正規の運転手のように、番ごとに話す人を替える(T.cx。タスク089 の宣言と同じ部品。ナイロビ以外のページにも入れる)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(搭乗口)が終わったら世界マップへ(次の寄港地へ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='ath_gate1'){worldMark('athens');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*ATH_END*/}")
# 音: 基本は静か。地中海ふうの、ゆっくりした つま弾き(ブズーキ風)。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        MM231.k('ath', 'ath'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('アテネ'))
o = trip_patches(o, 'athens')
o = rep(o, "showMap();/*ATH_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#1f5aa8';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'athens');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
o = onemap_patch(o, 'athens', dict(ORDER_GROUPS[OM_CODE['athens']], opt=AOPT))   # タスク198(2026-12-16 寄り道 opt を足した)
os.makedirs(os.path.join(ROOT, 'tour', 'athens'), exist_ok=True)
o = citymap_patch(o, 'athens-map-bg-v1.png')   # タスク126
open(os.path.join(ROOT, 'tour', 'athens', 'index.html'), 'w', encoding='utf-8').write(o)
print('athens built', len(o), 'bytes; dialogues', len(da), 'words', sum(len(v['words']) for v in da.values()))
print('missing IPA (athens):', missing)

# ---------- ローマ(tour/rome/index.html。タスク094 到着4・街3・出発3) ----------
dm = sub('rom_')
main = MAIN_ROM % dict(dlg=J(frm(dm, 'rom')), sp=SPM + SPMER, bg=BGM, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(MARR), city=J(MCITY), dep=J(MDEP), opt=J(MOPT), ids=J(ROM_IDS))
main += _rd('check.js', main, 'rome')
_RID = {'rom_bag1': 'rombag', 'rom_info1': 'rominfo', 'rom_taxi1': 'romtaxi', 'rom_train1': 'romtrain', 'rom_cafe1': 'romcafe', 'rom_shop1': 'romshop',
        'rom_hotel1': 'romhotel', 'rom_dep_ticket1': 'romdtick', 'rom_dep_platform1': 'romdplat', 'rom_dep_train1': 'romdtrain',
        # 2026-12-16 ボリューム増量: 街の通り(rome-street)・ホテル(rome-hotel)・テルミニ駅(rome-departure)を借りていた。2026-12-17 完成背景10枚(rome-bg-pack・README-指示書.md)で、借り物だった場面のうち下の14場面を専用の背景に差し替えた(rom_trevi_gelato はトレヴィの『近くの通り』のジェラテリアなので、通りのまま)
        'rom_trat_1': 'romcafe', 'rom_trat_neighbor': 'romcafe', 'rom_trat_bill': 'romcafe', 'rom_bar_standing': 'rombar', 'rom_bar_coperto': 'rombar', 'rom_trevi_gelato': 'romcafe',
        'rom_colo_guide': 'romcafe', 'rom_hotel_breakfast': 'rombfast', 'rom_hotel_checkout': 'rombfast', 'rom_metro_validate': 'rommetro',
        'rom_x_forum_view': 'romforum', 'rom_x_evening_walk': 'romforum', 'rom_x_trevi_coin': 'romtrevi', 'rom_x_ev_lulu_coin': 'romtrevi', 'rom_x_mouth_truth': 'rommouth',
        'rom_x_underground': 'romunder', 'rom_x_keyhole': 'romkey', 'rom_x_market_testaccio': 'rommarket', 'rom_x_hotel_terrace': 'romterrace'}
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_RID) + ";if(Object.prototype.hasOwnProperty.call(m,v))return m[v];var h=S&&S.hub&&S.ctx&&S.ctx.bg;if(h==='mtaxi')return'cbromtaxi';return null}")   # 実画: 到着(rome-arrival)・街(rome-street / rome-hotel)・出発(rome-departure＋発車標の別素材)。読めないときは BGM(コード描画)にもどる
main += chat_js('rom', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Europe/Rome'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ローマ</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('rome')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_MARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 客引き→案内係・乗り場の係→運転手・乗客→車掌のように、番ごとに話す人を替える(T.cx。タスク089 の宣言と同じ部品)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(車内)が終わったら世界マップへ(次の寄港地チューリッヒへ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='rom_dep_train1'){worldMark('rome');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*ROM_END*/}")
# 音: 基本は静か。ゆっくりしたマンドリン風のつま弾き(ナポリ民謡ふうの短い音型)。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        MM231.k('rom', 'rom'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('ローマ'))
o = trip_patches(o, 'rome')
o = rep(o, "showMap();/*ROM_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#8a1538';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'rome');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
o = onemap_patch(o, 'rome', dict(ORDER_GROUPS[OM_CODE['rome']], opt=MOPT))   # タスク198(2026-12-16 寄り道 opt を足した)
os.makedirs(os.path.join(ROOT, 'tour', 'rome'), exist_ok=True)
o = citymap_patch(o, 'rome-map-bg-v1.png')   # タスク126
open(os.path.join(ROOT, 'tour', 'rome', 'index.html'), 'w', encoding='utf-8').write(o)
print('rome built', len(o), 'bytes; dialogues', len(dm), 'words', sum(len(v['words']) for v in dm.values()))
print('missing IPA (rome):', missing)
# ---------- チューリッヒ(tour/zurich/index.html。タスク096 到着・街・出発。アテネの作りと同じ) ----------
dz = sub('zur_')
main = MAIN_ZUR % dict(dlg=J(frm(dz, 'zur')), sp=SPZ + SPMER, bg=BGZ, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(ZARR), city=J(ZCITY), dep=J(ZDEP), opt=J(ZOPT), ids=J(ZUR_IDS))
main += _rd('check.js', main, 'zurich')
_ZID = {'zur_arr1': 'zurarr1', 'zur_locker1': 'zurlock', 'zur_tram1': 'zurtram', 'zur_info1': 'zurinfo', 'zur_cafe1': 'zurcafe', 'zur_shop1': 'zurshop', 'zur_hotel1': 'zurhotel',
        'zur_dep_board1': 'zurboard', 'zur_dep_ticket1': 'zurticket', 'zur_dep_train1': 'zurtrain',
        # 2026-12-16 ボリューム増量: 街の通り(zurich-street)・ホテル(zurich-hotel)を借りる。足りない背景は報告書(zur-volume-report-v1.md)に一覧
        'zur_bahnhofstrasse': 'zurwshop', 'zur_bahnhofstrasse_choc': 'zurwshop', 'zur_fondue_1': 'zurfond', 'zur_fondue_neighbor': 'zurfond', 'zur_fondue_bill': 'zurfond',
        'zur_tram_ticket': 'zurtram', 'zur_tram_lost': 'zurtram', 'zur_hotel_breakfast': 'zurbf', 'zur_hotel_checkout': 'zurlob',
        'zur_x_lindenhof': 'zurlind', 'zur_x_grossmunster': 'zurgross', 'zur_x_fraumunster': 'zurfrau', 'zur_x_altstadt_alley': 'zuralley', 'zur_x_lake_boat': 'zurpier',
        'zur_x_lake_swim': 'zurlakec', 'zur_x_lindt_museum': 'zurchoc', 'zur_x_ev_lulu_choc': 'zurchoc', 'zur_x_market_cheese': 'zurmkt', 'zur_x_hotel_night_quiet': 'zurcorr'}
_ZVIEW = {'zur_x_lake_boat': 'zurpiert'}   # 2026-12-17 豆ちび: 風景を眺める短い場面(導入文とGOの間)=zur-pier-tiny。GOのあとは通常サイズの zurpier
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_ZID) + ";var w=" + json.dumps(_ZVIEW) + ";if(Object.prototype.hasOwnProperty.call(w,v)&&S&&!S.go1217)return w[v];return Object.prototype.hasOwnProperty.call(m,v)?m[v]:null}")   # 実画: 到着(zurich-arrival)・街(zurich-street / zurich-hotel)・出発(zurich-departure)。発車標は zurich-board-fra-v1.png を重ねる。読めないときは BGZ(コード描画)にもどる
main += chat_js('zur', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Europe/Zurich'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 チューリッヒ</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('zurich')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_ZARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 話す人を番ごとに替える(T.cx。例: となりの乗客→車掌。タスク089 の宣言と同じ部品)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(ホームと車内)が終わったら世界マップへ(次の寄港地へ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='zur_dep_train1'){worldMark('zurich');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*ZUR_END*/}")
# 音: 基本は静か。山の国らしい、ゆっくりした 澄んだ つま弾き(シャカシャカした高い音は使わない)
o = rep(o, KBASE, KBASE +
        MM231.k('zur', 'zur'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('チューリッヒ'))
o = trip_patches(o, 'zurich')
o = rep(o, "showMap();/*ZUR_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#d8202a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")   # 地図の左右のふち: スイスの赤
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'zurich');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
o = onemap_patch(o, 'zurich', dict(ORDER_GROUPS[OM_CODE['zurich']], opt=ZOPT))   # 2026-12-16 寄り道 opt を足した(ローマと同じ)   # タスク198
os.makedirs(os.path.join(ROOT, 'tour', 'zurich'), exist_ok=True)
o = citymap_patch(o, 'zurich-map-bg-v1.png')   # タスク126
open(os.path.join(ROOT, 'tour', 'zurich', 'index.html'), 'w', encoding='utf-8').write(o)
print('zurich built', len(o), 'bytes; dialogues', len(dz), 'words', sum(len(v['words']) for v in dz.values()))
print('missing IPA (zurich):', missing)

# ---------- フランクフルト(tour/frankfurt/index.html。タスク097 到着・街・出発) ----------
df = sub('fra_')
main = MAIN_FRA % dict(dlg=J(frm(df, 'fra')), sp=SPF, bg=BGF, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(FARR), city=J(FCITY), dep=J(FDEP), opt=J(FOPT), ids=J(FRA_IDS))
main += _rd('check.js', main, 'frankfurt')
_FID = {'fra_arr1': 'frafarr', 'fra_bakery1': 'frafbakery', 'fra_tram1': 'fratst', 'fra_info1': 'frafinfo', 'fra_cafe1': 'frafcafe', 'fra_shop1': 'frafshop', 'fra_hotel1': 'frafhotel',
        'fra_dep_board1': 'frafboard', 'fra_dep_ticket1': 'frafticket', 'fra_dep_train1': 'fraftrain',
        # 2026-12-17 ボリューム増量: 駅のホール(frankfurt-arrival)・街の広場(frankfurt-street)・ホテルの部屋(frankfurt-hotel)を借りる。足りない背景は報告書(fra-volume-report-v1.md)に一覧
        'fra_bakery_2': 'frafbakery', 'fra_tram_ticket': 'fratst', 'fra_tram_lost': 'fratrm', 'fra_kleinmarkt_1': 'framkt',
        'fra_kleinmarkt_wurst': 'framkt', 'fra_kleinmarkt_cheese': 'framkt', 'fra_sachs_apple': 'fratav', 'fra_sachs_gruene': 'fratav',
        'fra_sachs_neighbor': 'fratav', 'fra_sachs_bill': 'fratav', 'fra_hotel_breakfast': 'frabf', 'fra_hotel_checkout': 'fralob',
        'fra_x_roemer_square': 'fraroem', 'fra_x_ev_lulu_wurst': 'fraroem', 'fra_x_eisernersteg': 'frabridge', 'fra_x_goethe_house': 'fragoeth',
        'fra_x_museum_embankment': 'framus', 'fra_x_main_tower_ticket': 'fratkt', 'fra_x_main_tower_deck': 'fradeck', 'fra_x_hotel_night_skyline': 'franite'}
_FVIEW = {'fra_x_goethe_house': 'fragoethf'}   # 2026-12-17 豆ちび: ゲーテハウスの全景(導入文とGOの間)。GOのあとは入口で通常サイズの fragoeth
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_FID) + ";var w=" + json.dumps(_FVIEW) + ";if(Object.prototype.hasOwnProperty.call(w,v)&&S&&!S.go1217)return w[v];return Object.prototype.hasOwnProperty.call(m,v)?m[v]:null}")   # 実画: 到着=frankfurt-arrival-v1(発車標の中身は別素材)・街=frankfurt-street-v1 / frankfurt-hotel-v1・出発=frankfurt-departure-v1。読めないときは BGF(コード描画)にもどる
main += chat_js('fra', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Europe/Berlin'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 フランクフルト</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('frankfurt')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_FARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える(T.cx。ホームと車内: となりの乗客→車掌。アテネと同じ部品)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(ホームと車内)が終わったら世界マップへ(次の寄港地ロンドンへ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='fra_dep_train1'){worldMark('frankfurt');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*FRA_END*/}")
# 音: 基本は静か。ゆっくりした、やわらかい弦のつま弾き(アコーディオンの代わりに低めの音)。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        MM231.k('fra', 'fra'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('フランクフルト'))
o = trip_patches(o, 'frankfurt')
o = rep(o, "showMap();/*FRA_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#8a1f2a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'frankfurt');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
o = onemap_patch(o, 'frankfurt', dict(ORDER_GROUPS[OM_CODE['frankfurt']], opt=FOPT))   # 2026-12-17 寄り道 opt を足した(ローマ・チューリッヒと同じ)   # タスク198
os.makedirs(os.path.join(ROOT, 'tour', 'frankfurt'), exist_ok=True)
o = citymap_patch(o, 'frankfurt-map-bg-v1.png')   # タスク126
open(os.path.join(ROOT, 'tour', 'frankfurt', 'index.html'), 'w', encoding='utf-8').write(o)
print('frankfurt built', len(o), 'bytes; dialogues', len(df), 'words', sum(len(v['words']) for v in df.values()))
print('missing IPA (frankfurt):', missing)

# ---------- ホノルル(tour/honolulu/index.html。タスク101 到着・街・出発。フランクフルトの作りと同じ) ----------
dh = sub('hnl_')
main = MAIN_HON % dict(dlg=J(frm(dh, 'hon')), sp=SPH, bg=BGH, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(HARR), city=J(HCITY), dep=J(HDEP), cliff=J(HCLIFF), opt=J(HXOPT), ids=J(HON_IDS))
main += _rd('check.js', main, 'honolulu')
_HID = {'hnl_form1': 'honform', 'hnl_bag1': 'honbag', 'hnl_lei1': 'honlei', 'hnl_trolley1': 'hontrolley', 'hnl_hotel1': 'hblobby',
        'hnl_dep_board1': 'honboard', 'hnl_dep_ticket1': 'honticket', 'hnl_dep_gate1': 'hongate', 'hnl_ev_sea': 'honhotel',
        # 2026-12-23 平面の背景20枚(おちゃ制作)。1場面1枚(スーパーとレンタカーだけ2場面で同じ絵)。空港の店2場面の結びは apt_hnl.py
        'hnl_cafe1': 'hbice', 'hnl_malasada': 'hbmala', 'hnl_poke': 'hbpoke', 'hnl_shop1': 'hbsouv', 'hnl_super_snorkel': 'hbmart', 'hnl_super_breakfast': 'hbcash',
        'hnl_hotel_parking': 'hbpark', 'hnl_hotel_checkout': 'hbfront', 'hnl_x_arr_rental': 'hbrentpick', 'hnl_x_dep_rental_return': 'hbrent',
        'hnl_x_beach_relax': 'hbrelax', 'hnl_x_snorkel': 'hbsnork', 'hnl_x_shower': 'hbshow', 'hnl_x_beach_breakfast': 'hbbfast', 'hnl_x_duke': 'hbduke',
        'hnl_x_sunset': 'hbsun', 'hnl_x_hula': 'hbbany', 'hnl_x_diamond': 'hbdiam', 'hnl_x_hanauma': 'hbhana', 'hnl_x_pearl': 'hbpearl', 'hnl_rv_drive': 'hbdrive'}   # 2026-12-24 チェックインはロビー(hblobby)・ドライブの小場面(hbdrive)
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_HID) + ";return Object.prototype.hasOwnProperty.call(m,v)?m[v]:null}")   # 実画: 到着=honolulu-arrival-v1・街=honolulu-street-v1 / honolulu-hotel-v1・出発=honolulu-departure-v1(案内板の中身は別素材 honolulu-board-rows-strip.png)。読めないときは BGH(コード描画)にもどる
main += _rd('cliff.js')   # タスク205: 崖のトランポリン(art_js の ARTBASE を使う。入口は下の enterPlace の1行)
main += _rd('sea1223.js')   # 2026-12-23: 海のミニゲーム「サメから逃げよう」(東の浜辺の寄り道。入口は下の finishScene の1行)
main += chat_js('hon', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Pacific/Honolulu'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ホノルル</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('honolulu')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_HARR)
o = rep(o, "function enterPlace(id){var pl=PBY[id];if(evGate(", "function enterPlace(id){var pl=PBY[id];if(pl&&pl.cliff&&typeof CLIFF205!=='undefined'){CLIFF205.open(pl);return}if(evGate(")   # タスク205: 崖のトランポリンは場面でなくミニゲーム(割りこみ・進行・日付に触れない)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(保安検査)が終わったら世界マップへ(次の寄港地シドニーへ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='hnl_dep_gate1'){worldMark('honolulu');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*HON_END*/}")
# 音: 基本は静か。ゆっくりした、やわらかいウクレレ風のつま弾き(シャカシャカした高い音は使わない)
o = rep(o, KBASE, KBASE +
        MM231.k('hon', 'hon'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('ホノルル'))
o = trip_patches(o, 'honolulu')
o = rep(o, "showMap();/*HON_END*/}", "SEA1223.after(S,showMap)})}")   # 2026-12-23: 東の浜辺のあと、海のミニゲームに入るか ▶ で聞く(ほかの場所はそのまま地図へ。進行・日付・お金に触れない)
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#1f8a8a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
SEA185 = ("(function(){var h0=TRIP.hooks.sparta;TRIP.hooks.sparta=function(){"   # タスク185: ホノルル22日目(スパルタの日=強化合宿の入口は174で廃止済み)。朝の1枚のあと、海の出来事を1回だけ出してから、いつもどおり夜へ
          "try{if(!window.__CHK&&(TRIP.isSparta(TRIP.state().td)||TRIP.seaDay())&&DLG.hnl_ev_sea&&!(save.seen&&save.seen.hnl_ev_sea>0)){var pl=PBY.hnhotel||PBY[Object.keys(PBY)[0]];"
          "G.evCont=function(){TRIP.spartaDone(function(){})};startVid(pl,'hnl_ev_sea','ev');return}}catch(e){}"
          "h0()}})();")
import ow1224_data   # 2026-12-24: oneworld の券のときだけ、出発の行き先の台詞を言いかえる(スター券の台詞は変えない)
o = rep(o, "setMode('arr');\nvar phoQ", main + "\n" + SEA185 + "\n" + ow1224_data.js(J) + "setMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'honolulu');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-18 ホノルル増量(キングの決まり「会話と場面を合わせる」): 朝ごはん2件はホノルルの朝(tod.js の m)だけ、夕日とフラは夕方(e)だけ選ぶ。
# seq=1 の場所は、ほかの都市と同じく場面を上から順に出す(1回目は今までの場面。チェックインの前にチェックアウトが来ない)
import hnl_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(hnl_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
o = onemap_patch(o, 'honolulu', dict(ORDER_GROUPS[OM_CODE['honolulu']], cliff=HCLIFF, opt=HXOPT))   # タスク198・205(寄り道の崖)・2026-12-18 寄り道 opt
os.makedirs(os.path.join(ROOT, 'tour', 'honolulu'), exist_ok=True)
o = citymap_patch(o, 'honolulu-map-bg-v1.png')   # タスク126
o = rep(o, "\nvar phoQ", "\n" + _rd('drive1224.js') + "\nvar phoQ")   # 2026-12-24: レンタカーの ▶ ドライブ(任意。進行・日付・お金・セーブに書かない)
open(os.path.join(ROOT, 'tour', 'honolulu', 'index.html'), 'w', encoding='utf-8').write(o)
print('honolulu built', len(o), 'bytes; dialogues', len(dh), 'words', sum(len(v['words']) for v in dh.values()))
print('missing IPA (honolulu):', missing)
# ---------- シドニー(tour/sydney/index.html。タスク102 到着・街・出発) ----------
ds = sub('syd_')
main = MAIN_SYD % dict(dlg=J(frm(ds, 'syd')), sp=SPS, bg=BGS_SYD, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(SARR), city=J(SCITY), dep=J(SDEP), opt=J(SXOPT), ids=J(SYD_IDS))
main += _rd('check.js', main, 'sydney')
_SID = {'syd_immig1': 'sydimm1', 'syd_immig2': 'sydimm2', 'syd_quarantine1': 'sydquar', 'syd_train1': 'sydtrain', 'syd_cafe1': 'sydcafe', 'syd_shop1': 'sydshop', 'syd_hotel1': 'sydhotel',
        'syd_dep_checkin1': 'sydcheck', 'syd_dep_exit1': 'sydexit', 'syd_dep_gate1': 'syddgate', 'syd_ev_dateline': 'sydimm1',
        # 2026-12-19 増量19場面: シドニー素材パックの完成背景(gen_syd_art1219.py)
        'syd_cafe_coffee': 'svcoffee', 'syd_cafe_pie': 'svpie', 'syd_shop_hat': 'svhat', 'syd_shop_post': 'svpost', 'syd_hotel_breakfast': 'svbfast', 'syd_hotel_checkout': 'svlobby', 'syd_x_arr_lounge': 'svlounge', 'syd_x_wharf_tap': 'svwharf', 'syd_x_opera_tour': 'svsteps', 'syd_x_chair': 'svchair', 'syd_x_manly': 'svmanly', 'syd_x_opera_night': 'svopnight', 'syd_x_bridgewalk': 'svbridge', 'syd_x_market': 'svmarket', 'syd_x_observatory': 'svobs', 'syd_x_coastwalk': 'svcoast', 'syd_x_flags': 'svflags', 'syd_x_chips': 'svchips', 'syd_x_dep_trs': 'svtrs'}
_SVIEW = {'syd_x_flags': 'sydflagsw', 'syd_x_chips': 'sydchipsw'}   # 2026-12-19 豆ちび: ボンダイの広い版(導入文とGOの間)。GOのあとはアップ版・通常サイズの svflags・svchips
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_SID) + ";var w=" + json.dumps(_SVIEW) + ";if(Object.prototype.hasOwnProperty.call(w,v)&&S&&!S.go1217)return w[v];return Object.prototype.hasOwnProperty.call(m,v)?m[v]:null}")   # 実画: 到着=sydney-arrival-v1・街=sydney-street-v1 / sydney-hotel-v1・出発=sydney-departure-v1(案内板の中身は別素材)。読めないときは BGS_SYD(コード描画)にもどる
main += chat_js('syd', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Australia/Sydney'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 シドニー</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('sydney')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_SARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える(T.cx。保安検査の係→出国の係。アテネ・フランクフルトと同じ部品)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(搭乗口)が終わったら世界マップへ(次の寄港地シンガポールへ向かう土台。つなぎはあとの課題)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='syd_dep_gate1'){worldMark('sydney');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*SYD_END*/}")
# 音: 基本は静か。明るく、ゆったりした つま弾き(港の風の低い音。シャカシャカした高い音は使わない)
o = rep(o, KBASE, KBASE +
        MM231.k('syd', 'syd'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('シドニー'))
o = trip_patches(o, 'sydney')
o = rep(o, "showMap();/*SYD_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#1a6a8a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'sydney');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-18 シドニー増量(キングの決まり「会話と場面を合わせる」): 朝だけ・昼だけ・夜だけの場面は syd_vol_data.TODONLY の時間帯にだけ選ぶ。
# seq=1 の場所は、ほかの増量した都市と同じく場面を上から順に出す(1回目は今までの場面。チェックインの前にチェックアウトが来ない)
import syd_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(syd_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
o = onemap_patch(o, 'sydney', dict(ORDER_GROUPS[OM_CODE['sydney']], opt=SXOPT))   # タスク198・2026-12-18 寄り道 opt
os.makedirs(os.path.join(ROOT, 'tour', 'sydney'), exist_ok=True)
o = citymap_patch(o, 'sydney-map-bg-v1.png')   # タスク126
open(os.path.join(ROOT, 'tour', 'sydney', 'index.html'), 'w', encoding='utf-8').write(o)
print('sydney built', len(o), 'bytes; dialogues', len(ds), 'words', sum(len(v['words']) for v in ds.values()))
print('missing IPA (sydney):', missing)

# ---------- シンガポール(tour/singapore/index.html。タスク103 到着・街・出発) ----------
dg = sub('sin_')
main = MAIN_SIN % dict(dlg=J(frm(dg, 'sin')), sp=SPG, bg=BGS_SIN, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(SGARR), city=J(SGCITY), dep=J(SGDEP), opt=J(SGXOPT), ids=J(SIN_IDS))
# チェックモードのリンク: 前はシドニー(102)、次はバンコク(104)
main += _rd('check.js', main, 'singapore')
_GID = {'sin_immig1': 'sinimm1', 'sin_immig2': 'sinimm2', 'sin_customs1': 'sincust', 'sin_mrt1': 'sinmrt', 'sin_hawker1': 'gvhawk1', 'sin_street1': 'gvmerl1',
        'sin_hotel1': 'gvfront', 'sin_ktv1': 'sinktv', 'sin_box1': 'sinbox', 'sin_dep_checkin1': 'sincheck', 'sin_dep_board1': 'sinboard', 'sin_dep_gate1': 'singate',
        # 2026-12-20 シンガポール素材パックの完成背景(gen_sin_art1220.py)。夜景(sin_bay_night)は前からの夕景の絵(sinstreet)のまま
        'sin_hawker_laksa': 'gvlaksa', 'sin_hawker_kopi': 'gvkopi', 'sin_hawker_tray': 'gvtray', 'sin_bay_pose': 'gvpose', 'sin_bay_night': 'sinstreet',
        'sin_hotel_rooms': 'gvroom1', 'sin_hotel_fridge': 'gvroom3', 'sin_hotel_checkout': 'gvcko', 'sin_arr_tickets': 'gvtix', 'sin_x_supertree': 'gvtree',
        'sin_x_cloud': 'gvdome', 'sin_x_rhapsody': 'gvtreen', 'sin_x_cable_ticket': 'gvrope', 'sin_x_cable_ride': 'gvgondola', 'sin_x_sentosa_beach': 'gvbeach',
        'sin_x_mrt_ride': 'gvmrt', 'sin_x_katong': 'gvkatong', 'sin_x_dep_butterfly': 'gvbfly', 'sin_x_dep_jewel': 'gvjewel'}
# 2026-12-20 場面と番で絵を切りかえる(キング「チェックイン=スカーレット吹き抜け(フロント)、部屋3枚は入ってから。客室にスタッフを置かない」):
#   部屋えらび: GO の前=吹き抜けで係の人(gvrooms0) → 番0=バルコニーの部屋・番1=天窓と浴そうの部屋・番2=静かな部屋 → 番3から=選んだ部屋(two=浴そう・three=静かな部屋)。部屋に係の人は描かない(声と字幕)
#   冷蔵庫: GO の前=吹き抜けで荷物を運ぶ係(gvfridge0) → GO のあと=静かな部屋(係の人は描かない)
#   マーライオン(sin_street1・sin_bay_pose): 朝・昼=昼のマーライオン公園(gvmerl1・gvpose)、夕方・夜=前からの夕景のマリーナベイ(sinstreet)
_GSW = ("if(v==='sin_hotel_rooms'){if(!(S&&S.go1217))return'gvrooms0';var i=0;try{i=G.ti||0}catch(e){}return i<=0?'gvroom1':i===1?'gvroom2':i===2?'gvroom3':(S.pick==='two'?'gvroom2':'gvroom3')}"
        "if(v==='sin_hotel_fridge')return(S&&S.go1217)?'gvroom3':'gvfridge0';"
        "if((v==='sin_street1'||v==='sin_bay_pose')&&typeof TOD!=='undefined'&&TOD.now&&/^[en]$/.test(TOD.now()))return'sinstreet';")
main += _rd('jewel1221.js')   # 2026-12-21: ジュエルの滝の「滝を見る」(全画面で眺める)。場面のあとの選択
main += _rd('box.js').replace('/*BOXDATA*/null', J(box_data.table()))   # タスク176: カラオケボックス(選曲・動画と音源の同期再生・掛け合い)
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_GID) + ";" + _GSW + "return Object.prototype.hasOwnProperty.call(m,v)?m[v]:null}")   # 2026-12-20 シンガポール素材パック(gen_sin_art1220.py・_GSW)。実画: 到着=singapore-arrival-v1・街=singapore-street-v1(ホーカーも) / singapore-hotel-v2・出発=singapore-departure-v1(案内板の中身は別素材 singapore-board-bkk-strip.png)。読めないときは BGS_SIN(コード描画)にもどる
main += chat_js('sin', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Asia/Singapore'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 シンガポール</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
# タスク176: カラオケボックス。入ると会話でなく box.js(選曲)へ。地図へ出るときは動画と音源を止める
o = rep(o, "$m('sceneView').hidden=false;\n startScene()}", "$m('sceneView').hidden=false;\n if(S.d.box&&window.__boxStart){clearPanel();window.__boxStart(S,function(){showMap()});return}\n startScene()}")
o = rep(o, "$m('exitBtn').addEventListener('click',function(){if(typeof FT!=='undefined'&&FT.exit())return;showMap()});", "$m('exitBtn').addEventListener('click',function(){if(typeof boxOff==='function')boxOff();if(typeof FT!=='undefined'&&FT.exit())return;showMap()});")
o = rep(o, "var d=DLG[vid];lastId=vid;G.sid++;", "if(typeof boxOff==='function')boxOff();var d=DLG[vid];lastId=vid;G.sid++;")
o = rep(o, "worldMark('dubai')", "worldMark('singapore')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_GARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える(T.cx。シンガポールでは使わないが、ほかのページと同じ部品をそろえる)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(搭乗口の保安検査)が終わったら世界マップへ(次の寄港地バンコクへ向かう土台。つなぎはバンコクのタスクのあと)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='sin_ktv1'&&window.__boxStart){startVid(S.pl,'sin_box1','ev');return}/*タスク178: 受付のあとは部屋(sin_box1)へ。'ev'=友達の割りこみの門(evGate)を通さず、受付から部屋へそのままつなぐ*/if(S.vid==='sin_dep_gate1'){worldMark('singapore');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*SIN_END*/}")
# 音: 基本は静か。ゆっくりした、やわらかい つま弾き(五音の音型。シャカシャカした高い音は使わない)。実機の音は未確認
o = rep(o, KBASE, KBASE +
        MM231.k('sin', 'sin'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('シンガポール'))
o = trip_patches(o, 'singapore')
o = rep(o, "showMap();/*SIN_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#a01c28';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")   # 地図の左右のふち: 国旗の赤
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'singapore');\nvar phoQ")
# 2026-12-21: ジュエルの滝の場面のあとに選択(▶滝を見る)。場面の終わりの処理(save.seen など)は済ませ、TRIP.afterScene の前に __jwGate をはさむ(チェックモードも)
_JW_K = "(window.__CHK?function(a,c){c()}:TRIP.afterScene)(S,function(){"
assert o.count(_JW_K) == 1
_jw_i = o.index(_JW_K); _jw_e = o.index("showMap()})}", _jw_i) + len("showMap()})")
o = o[:_jw_i] + "var jwK=function(){" + o[_jw_i:_jw_e] + "};if(!(window.__jwGate&&window.__jwGate(S,jwK)))jwK()" + o[_jw_e:]
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-19 シンガポール増量(キングの決まり「会話と場面を合わせる」): 朝だけ・夕方と夜だけの場面は sin_vol_data.TODONLY の時間帯にだけ選ぶ。
# seq=1 の場所は、ほかの増量した都市と同じく場面を上から順に出す(1回目は今までの場面。チェックインの前に部屋えらびやチェックアウトが来ない)
import sin_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(sin_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
o = onemap_patch(o, 'singapore', dict(ORDER_GROUPS[OM_CODE['singapore']], opt=SGXOPT))   # タスク198・2026-12-19 寄り道 opt
os.makedirs(os.path.join(ROOT, 'tour', 'singapore'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'singapore', 'index.html'), 'w', encoding='utf-8').write(o)
print('singapore built', len(o), 'bytes; dialogues', len(dg), 'words', sum(len(v['words']) for v in dg.values()))
print('missing IPA (singapore):', missing)

# ---------- ニューヨーク(tour/newyork/index.html。タスク100 到着・街・出発) ----------
dn = sub('nyc_')
main = MAIN_NYC % dict(dlg=J(frm(dn, 'nyc')), sp=SPN + SPMER, bg=BGNYC, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(NYARR), city=J(NYCITY), dep=J(NYDEP), opt=J(NYXOPT), skate=J(NYSKATE), ids=J(NYC_IDS))
# チェックモードのリンク: 前はリスボン(099)、次はホノルル
main += _rd('check.js', main, 'newyork')
_NID = {'nyc_immig1': 'nycimm', 'nyc_bag1': 'nycbag', 'nyc_customs1': 'nyccust', 'nyc_taxi1': 'nyctaxi', 'nyc_cafe1': 'nyccafe', 'nyc_shop1': 'nycshop',
        'nyc_hotel1': 'nychotel', 'nyc_dep_board1': 'nycboard', 'nyc_dep_ticket1': 'nycticket', 'nyc_dep_gate1': 'nycgate',
        # 2026-12-18 増量: 足りない背景は報告書(nyc-volume-report-v1.md)に一覧。今は到着・街・ホテル・出発の4枚を借りる
        'nyc_taxi_ride': 'nvtaxi',
        'nyc_bagel': 'nvbagel',
        'nyc_pizza': 'nvpizza',
        'nyc_hotel_edison': 'nvbell',
        'nyc_hotel_breakfast': 'nvbrk',
        'nyc_hotel_checkout': 'nvout',
        'nyc_x_aladdin_lottery': 'nvusher',
        'nyc_x_aladdin_win': 'nvbox',
        'nyc_x_gospel': 'nvgospel',
        'nyc_x_library_lions': 'nvlions',
        'nyc_x_library_pooh': 'nvpooh',
        'nyc_x_liberty_ferry': 'nvferry',
        'nyc_x_liberty_island': 'nvisland',
        'nyc_x_brooklyn_bridge': 'nvbridge',
        'nyc_x_night_skyline': 'nvnight',
        'nyc_x_central_park': 'nvpark',
        'nyc_x_whisper': 'nvwhisper',
        'nyc_x_arr_welcome': 'nvwelcome',
        'nyc_x_dep_group': 'nvgate'}
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_NID) + ";if(Object.prototype.hasOwnProperty.call(m,v))return m[v];var h=S&&S.hub&&S.ctx&&S.ctx.bg;if(h==='nyliberty')return'nvpier';return null}")   # 2026-12-21 キング「差しかえる」: 自由の女神の▶選択画面(ハブ nyliberty)は完成背景 nyc-liberty-pier.png(ART.nvpier)。読めないときは BGS.nyliberty(コード描画)   # 実画: 到着=newyork-arrival-v1・街=newyork-street-v1(タクシー乗り場も) / newyork-hotel-v1・出発=newyork-departure-v1(案内板の中身は別素材 newyork-board-hnl-strip.png)。読めないときは BGNYC(コード描画)にもどる
import gospel1220_data
main += _rd('gospel1220.js').replace('/*GOSDATA*/null', J(gospel1220_data.table()))   # 2026-12-20: ハーレムの教会の会話のあと、聖歌隊の歌を聞いていっしょに歌う(音はコードで作った自作。録音なし)
main += _rd('skate.js')   # 2026-12-18: スケート場のミニゲーム(art_js の ARTBASE を使う。入口は下の enterPlace の1行)
main += chat_js('nyc', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'America/New_York'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ニューヨーク</title>')
# 2026-12-20 ゴスペルの歌: 地図へ出る(exitBtn)・ほかの場面が始まるときは、歌の音を止める
o = rep(o, "$m('exitBtn').addEventListener('click',function(){if(typeof FT!=='undefined'&&FT.exit())return;showMap()});", "$m('exitBtn').addEventListener('click',function(){if(typeof gos1220Off==='function')gos1220Off();if(typeof FT!=='undefined'&&FT.exit())return;showMap()});")
o = rep(o, "var d=DLG[vid];lastId=vid;G.sid++;", "if(typeof gos1220Off==='function')gos1220Off();var d=DLG[vid];lastId=vid;G.sid++;")
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('newyork')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_NARR)
o = rep(o, "function enterPlace(id){var pl=PBY[id];if(evGate(", "function enterPlace(id){var pl=PBY[id];if(pl&&pl.skate&&typeof SKATE1218!=='undefined'){SKATE1218.open(pl);return}if(evGate(")   # 2026-12-18: スケート場は場面でなくミニゲーム(割りこみ・進行・日付に触れない。ホノルルの崖と同じ)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える(T.cx。今回は使っていないが、他の都市と同じ部品をそろえておく)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(保安検査)が終わったら世界マップへ(次の寄港地ホノルルへ向かう)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='nyc_dep_gate1'){worldMark('newyork');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}if(S.vid==='nyc_x_gospel'&&window.__gos1220Start){window.__gos1220Start(S,function(){showMap()});return}/*2026-12-20 ゴスペル: 会話のあと聖歌隊の歌へ*/showMap();/*NYC_END*/}")
# 音: 基本は静か。ゆっくりした、やわらかい つま弾き(ジャズ風の短い音型。シャカシャカした高い音は使わない)
o = rep(o, KBASE, KBASE +
        MM231.k('nyc', 'nyc'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('ニューヨーク'))
o = trip_patches(o, 'newyork')
o = rep(o, "showMap();/*NYC_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#c28a12';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")   # 地図の左右のふち: タクシーの黄色
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'newyork');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-18 ニューヨーク増量(キングの決まり「会話と場面を合わせる」): 朝食はニューヨークの朝(tod.js の m)だけ、対岸の夜景は夕方と夜(e・n)だけ、橋を歩くのは朝・昼・夕だけ選ぶ。
# seq=1 の場所は、ロンドン・リスボンと同じく場面を上から順に出す(1回目は今までの場面。チェックインの前にチェックアウトが来ない)
import nyc_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(nyc_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
o = onemap_patch(o, 'newyork', dict(ORDER_GROUPS[OM_CODE['newyork']], opt=NYXOPT, skate=NYSKATE))   # 2026-12-18 寄り道 opt を足した(ロンドン・リスボンと同じ)   # タスク198
os.makedirs(os.path.join(ROOT, 'tour', 'newyork'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'newyork', 'index.html'), 'w', encoding='utf-8').write(o)
print('newyork built', len(o), 'bytes; dialogues', len(dn), 'words', sum(len(v['words']) for v in dn.values()))
print('missing IPA (newyork):', missing)

# ---------- リスボン(tour/lisbon/index.html。タスク099 到着・街・出発) ----------
dl_ = sub('lis_')
main = MAIN_LIS % dict(dlg=J(frm(dl_, 'lis')), sp=SPL, bg=BGL, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(LARR), city=J(LCITY), dep=J(LDEP), opt=J(LXOPT), ids=J(LIS_IDS))
main += _rd('check.js', main, 'lisbon')
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||'');var m={lis_immig1:'lisimm1',lis_immig2:'lisimm2',lis_bag1:'lisbag',lis_metro1:'lismetro',lis_cafe1:'liscafe',lis_shop1:'lisshop',lis_hotel1:'lishotel',lis_dep_checkin1:'lisck',lis_dep_exit1:'lisexit',lis_dep_gate1:'lisgate',lis_metro_card:'lsmetro',lis_nata:'lsnata',lis_sardines:'lssard',lis_market:'lsmkt',lis_tinned_fish:'lstins',lis_hotel_breakfast:'lsbf',lis_hotel_checkout:'lslob',lis_x_tram_ticket:'lstrams',lis_x_tram_ride:'lstrami',lis_x_view_luzia:'lsview',lis_x_castle_peacock:'lscastle',lis_x_fado_museum:'lsfadom',lis_x_fado_house:'lsfadoh',lis_x_belem_nata:'lsbnata',lis_x_belem_tower:'lsbtower',lis_x_river_bridge:'lsbridge',lis_x_river_ferry:'lsferry',lis_x_ev_lulu_hill:'lshill',lis_x_arr_info:'lsinfo',lis_x_dep_taxfree:'lstax'};return m[v]||null}")   # 実画: 到着=lisbon-arrival-v1・街=lisbon-street-v1 / lisbon-hotel-v1・出発=lisbon-departure-v1。読めないときは BGL(コード描画)にもどる
main += chat_js('lis', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Europe/Lisbon'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 リスボン</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('lisbon')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_LARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える(T.cx。リスボンでは使わないが、ほかのページと部品をそろえる)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(搭乗口)が終わったら世界マップへ(次の寄港地ニューヨークへ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='lis_dep_gate1'){worldMark('lisbon');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*LIS_END*/}")
# 音: 基本は静か。ゆっくりした、やわらかい弦のつま弾き(ポルトガルギターの代わりに低めの音)。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        MM231.k('lis', 'lis'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('リスボン'))
o = trip_patches(o, 'lisbon')
o = rep(o, "showMap();/*LIS_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#1f6a4a';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'lisbon');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-17 リスボン増量(キングの決まり「会話と場面を合わせる」): 朝食はリスボンの朝(tod.js の m)だけ、ファドの店は夕方と夜(e・n)だけ選ぶ。
# seq=1 の場所は、ロンドンと同じく場面を上から順に出す(1回目は今までの場面。チェックインの前にチェックアウトが来ない)
# 2026-12-17 増量: 足りない背景は報告書(lis-volume-report-v1.md)に一覧。今は到着(lisbon-arrival)・街(lisbon-street)・ホテル(lisbon-hotel)・出発(lisbon-departure)を借りる
import lis_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(lis_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
o = onemap_patch(o, 'lisbon', dict(ORDER_GROUPS[OM_CODE['lisbon']], opt=LXOPT))   # 2026-12-17 寄り道 opt を足した(ロンドンと同じ)   # タスク198
os.makedirs(os.path.join(ROOT, 'tour', 'lisbon'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'lisbon', 'index.html'), 'w', encoding='utf-8').write(o)
print('lisbon built', len(o), 'bytes; dialogues', len(dl_), 'words', sum(len(v['words']) for v in dl_.values()))
print('missing IPA (lisbon):', missing)


# ---------- ロンドン(tour/london/index.html。タスク098 到着4・街3・出発3) ----------
dn = sub('lon_')
main = MAIN_LON % dict(dlg=J(frm(dn, 'lon')), sp=SPLN + SPMER, bg=BGLN, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(LNARR), city=J(LNCITY), dep=J(LNDEP), opt=J(LNOPT), ids=J(LON_IDS))
main += _rd('check.js', main, 'london')
_LID = {'lon_arr1': 'lonarr', 'lon_tube1': 'lontube', 'lon_info1': 'loninfo', 'lon_luggage1': 'lonbag', 'lon_cafe1': 'loncafe', 'lon_shop1': 'lonshop',
        'lon_hotel1': 'lonhotel', 'lon_dep_board1': 'londboard', 'lon_dep_ticket1': 'londtick', 'lon_dep_gate1': 'londgate',
        # 2026-12-17 ボリューム増量: 駅(london-arrival)・街(london-street)・ホテルの部屋(london-hotel)を借りる。足りない背景は報告書(lon-volume-report-v1.md)に一覧
        # 2026-12-18: 完成背景17枚(lon-*.png。キング承認済み v2)の場面は専用の ART(lntube〜lnbus。tour-src/art/gen_lonlis_art1218.py)。案内所(lon_info_rain)・ホテルの夜(lon_x_hotel_night_tea)は背景が無いので今のまま
        'lon_tube_lost': 'lntube', 'lon_info_rain': 'loninfo', 'lon_fish_chips': 'lnfish', 'lon_pub_order': 'lnpub', 'lon_kebab': 'lnkebab', 'lon_borough_cheese': 'lncheese', 'lon_leadenhall': 'lnlead', 'lon_hotel_breakfast': 'lnbf', 'lon_hotel_checkout': 'lnlob', 'lon_x_museum_ticket': 'lnmuse', 'lon_x_museum_lost': 'lngall', 'lon_x_big_ben': 'lnben', 'lon_x_park_squirrel': 'lnpark', 'lon_x_tower_ravens': 'lntower', 'lon_x_tower_bridge': 'lntbr', 'lon_x_taxi': 'lntaxi', 'lon_x_afternoon_tea': 'lntea', 'lon_x_ev_lulu_bus': 'lnbus', 'lon_x_hotel_night_tea': 'lonhotel'}
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_LID) + ";return Object.prototype.hasOwnProperty.call(m,v)?m[v]:null}")   # 実画: 到着(london-arrival)・街(london-street / london-hotel)・出発(london-departure＋出発案内の別素材)。読めないときは BGLN(コード描画)にもどる
main += chat_js('lon', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Europe/London'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 ロンドン</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('london')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_LARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える部品(T.cx。タスク089 の宣言と同じ部品。ロンドンの台本は1場面1人だが、ほかのページと同じ部品を入れておく)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(保安検査と搭乗口)が終わったら世界マップへ(次の寄港地リスボンへ向かう土台)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='lon_dep_gate1'){worldMark('london');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*LON_END*/}")
# 音: 基本は静か。ゆっくりしたオルゴール風のつま弾き(ビッグ・ベンの鐘のような下がる音型)。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        MM231.k('lon', 'lon'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('ロンドン'))
o = trip_patches(o, 'london')
o = rep(o, "showMap();/*LON_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#1f2f55';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'london');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-17 ロンドン増量(キングの決まり「会話と場面を合わせる」): 朝の場面(朝食)は、ロンドンの朝(tod.js の m)にだけ選ぶ。ほかの時間帯はその場所のほかの場面から選ぶ。
# seq=1 の場所は、ドーハと同じく場面を上から順に出す(1回目は今までの場面・チェックインの前にチェックアウトが来ない。ロンドンのページには入っていなかった)
import lon_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(lon_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
o = onemap_patch(o, 'london', dict(ORDER_GROUPS[OM_CODE['london']], opt=LNOPT))   # 2026-12-17 寄り道 opt を足した(フランクフルトと同じ)   # タスク198
os.makedirs(os.path.join(ROOT, 'tour', 'london'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'london', 'index.html'), 'w', encoding='utf-8').write(o)
print('london built', len(o), 'bytes; dialogues', len(dn), 'words', sum(len(v['words']) for v in dn.values()))
print('missing IPA (london):', missing)

# ---------- バンコク(tour/bangkok/index.html。タスク104 到着4・街3・出発3) ----------
dn = sub('bkk_')
main = MAIN_BKK % dict(dlg=J(frm(dn, 'bkk')), sp=SPBK + SPMER, bg=BGBK, world=WORLDJS, voice=VOICEJS, ev=EVJS, arr=J(BKARR), city=J(BKCITY), dep=J(BKDEP), opt=J(BKXOPT), ids=J(BKK_IDS))
main += _rd('check.js', main, 'bangkok')   # タスク103が入ったので、前の寄港地(シンガポール)への点検リンクにした
_BID = {'bkk_immig1': 'bkkimm1', 'bkk_immig2': 'bkkimm2', 'bkk_taxi1': 'bkktaxi', 'bkk_rail1': 'bkkrail', 'bkk_street1': 'bkkpier', 'bkk_cafe1': 'bkkcafe',
        'bkk_dep_tax1': 'bkkdtax', 'bkk_dep_checkin1': 'bkkdcheck', 'bkk_dep_gate1': 'bkkdgate', 'bkk_arr_bus': 'bkktaxi'}   # 前からの絵(到着・船着き場・パッタイの屋台・出発)。空港のパタヤ行きバスは到着の絵
# 2026-12-21 バンコク15枚＋パタヤ11枚の完成背景(キング作成)。場面→絵は tour-src/art/gen_bkkpty_art1221.py の表(E)から作る。ホテルはパタヤだけ(フロント ptfront・ptcko / 客室 ptroom=係の人を置かない / プール ptpool)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'art'))
import gen_bkkpty_art1221 as _BP
for _e in _BP.E:
    if _e[0] != 'ptygrab': _BID[_e[2]] = _e[0]
# Grab の車(キング「Grab車内ではキングとルルを後部ベンチ座面に」): 1往復目(車が来た)は街の道 bkgrab0、2往復目から(乗った)は車内 ptygrab
_BSW = "if(v==='bkk_x_arr_grab'){var i=0;try{i=G.ti||0}catch(e){}return (S&&S.go1217&&i>=1)?'ptygrab':'bkgrab0'}"
main += art_js('../assets/art/', "function artIdFor(S){var v=String(S&&S.vid||''),m=" + json.dumps(_BID) + ";" + _BSW + "if(Object.prototype.hasOwnProperty.call(m,v))return m[v];var h=S&&S.hub&&S.ctx&&S.ctx.bg;if(h==='ktaxi')return'bkktaxi';if(h==='kpattaya')return'ptlarn';return null}")   # 2026-12-21 パタヤの▶選択画面はラン島の浜の絵。実画: 到着(bangkok-arrival)・船着き場とパッタイの屋台(bangkok-street)・出発(bangkok-departure＋出発案内の行と無人電車の別素材)・2026-12-21 の完成背景26枚。読めないときは BGBK(コード描画)にもどる
main += chat_js('bkk', '../assets/art/')   # タスク123: 世界の友達とスマホチャット
o = ev_patches(common(src, 'Asia/Bangkok'))
for _a, _b in SHARED: o = rep(o, _a, _b)
o = rep(o, " if(!G.camp)addHelp(T)}", " if(!G.camp&&!G.scene.d.nohelp)addHelp(T)}")
o = rep(o, '<title>空港えいご物語 ドバイ編</title>', '<title>空港えいご物語 世界一周編 バンコク</title>')
o = rep(o, SNOTE_OLD, SNOTE_NEW)
o = rep(o, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + VOICECSS)
o = rep(o, "'../world/?map=1'", "'../../world/?map=1'", 2)
o = rep(o, "worldMark('dubai')", "worldMark('bangkok')")   # 到着の場所を全部あそんだら印(PLACES_AIR=PLACES_KARR)
o = rep(o, "Snd.go(MODE==='city'?'city':'map')", "Snd.go(MODES[MODE].snd)")
# 番ごとに話す人を替える部品(T.cx。タクシーの案内係→運転手で使う)
o = rep(o, "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);T.pitch=", "S.turns.forEach(function(T,i){T.ctx=ctxAt(d,i);if(T.cx)T.ctx=Object.assign({},T.ctx,T.cx);T.pitch=")
# 最後の場面(無人電車と搭乗口)が終わったら世界マップへ(1周目の最終の寄港地。次は羽田への帰国便で、エンディング・アルバムは別タスク)。チェックモードは同じページにもどる
o = rep(o, "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}showMap()}",
        "if(S.from==='hub'&&!S.pl.hubMap){enterHub(S.pl);return}if(S.vid==='bkk_dep_gate1'){worldMark('bangkok');Snd.go(null);location.href=window.__CHK?'./?check=1':'../../world/?map=1';return}showMap();/*BKK_END*/}")
# 音: 基本は静か。ゆっくりした五音音階のつま弾き(ほら貝・ゴングを思わせる低い持続音)。シャカシャカした高い音は使わない
o = rep(o, KBASE, KBASE +
        MM231.k('bkk', 'bkk'))   # タスク231: マップの音楽は全都市同じメロディ。楽器だけ都市ごと(mapmusic231_data.py)
o = rep(o, REC, record('バンコク'))
o = trip_patches(o, 'bangkok')
o = rep(o, "showMap();/*BKK_END*/}", "showMap()})}")
o = rep(o, "g.fillStyle='#143fb0';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)", "g.fillStyle='#2d2a6e';g.fillRect(0,0,5,ch);g.fillRect(cw-5,0,5,ch)")
o = rep(o, "setMode('arr');\nvar phoQ", main + "\nsetMode('arr');if(!/[?&]pho=/.test(location.search)&&!window.__CHK)TRIP.enter(function(){},'bangkok');\nvar phoQ")
o = rep(o, '<head>', '<head><script>' + _rd('check_shim.js') + '</script>')   # タスク056
# 2026-12-19 バンコク増量(キングの決まり「会話と場面を合わせる」): 朝と昼だけ・夕方だけ・夜だけの場面は bkk_vol_data.TODONLY の時間帯にだけ選ぶ。
# seq=1 の場所は、ほかの増量した都市と同じく場面を上から順に出す(1回目は今までの場面。チェックインの前にチェックアウトが来ない)
import bkk_vol_data
o = rep(o, "function pickV(pl){\n var ids=pl.v,min=1e9;ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n",
        "window.TODONLY=" + J(bkk_vol_data.TODONLY) + ";\nfunction pickV(pl){\n var ids=pl.v,min=1e9;"
        "if(typeof TOD!=='undefined'&&window.TODONLY){var s0=TOD.now(),al=ids.filter(function(i){var t=TODONLY[i];return !t||t.indexOf(s0)>=0});if(al.length)ids=al}"
        "ids.forEach(function(i){min=Math.min(min,save.seen[i]||0)});\n"
        " if(pl.seq){for(var q=0;q<ids.length;q++)if((save.seen[ids[q]]||0)===min)return ids[q]}\n")
# 2026-12-21 パタヤの▶選択画面(kpattaya): '@場所' の行はその場所(ホテル)の次の場面へ・todHide の場所は、その時間に出ない場面(TODONLY)の行を出さない
o = rep(o, "plh.menu.forEach(function(m){var rv=TOD.res(plh,m[1]);item(m[0],save.seen[rv]||(window.__lob241&&__lob241.done(plh,m[1])),function(){runStory(rv)})});",
        "plh.menu.forEach(function(m){if(m[1].charAt(0)==='@'){var hp=PBY[m[1].slice(1)];if(hp)item(m[0],hp.v.every(function(i){return save.seen[i]}),function(){G.at=hp.id;startVid(hp,pickV(hp),null);if(G.scene)G.scene.via1228=plh.id});return}"
        "if(plh.todHide&&window.TODONLY&&typeof TOD!=='undefined'){var tt=TODONLY[m[1]];if(tt&&tt.indexOf(TOD.now())<0)return}"
        "var rv=TOD.res(plh,m[1]);item(m[0],save.seen[rv]||(window.__lob241&&__lob241.done(plh,m[1])),function(){runStory(rv)})});if(plh.todHide)box.className+=' dq8';")
o = rep(o, ".dq .ok{margin-left:auto;", ".dqbox.dq8 .dq{min-height:46px;padding-top:4px;padding-bottom:4px;font-size:20px}\n.dq .ok{margin-left:auto;")   # 行き先が8つまである選択(パタヤ): 390×844 の画面で「マップにもどる」まで見えるよう行を少し低く(46px=指で押せる高さ)
o = onemap_patch(o, 'bangkok', dict(ORDER_GROUPS[OM_CODE['bangkok']], opt=BKXOPT))   # タスク198・2026-12-19 寄り道 opt
os.makedirs(os.path.join(ROOT, 'tour', 'bangkok'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'bangkok', 'index.html'), 'w', encoding='utf-8').write(o)
print('bangkok built', len(o), 'bytes; dialogues', len(dn), 'words', sum(len(v['words']) for v in dn.values()))
print('missing IPA (bangkok):', missing)

# ---------- 終わりの場面(tour/ending/index.html): 旅の一か月後のリビングで、アルバムの白いページを埋める ----------
import window_data
ENDJS = _rd('ending.js').replace("/*DECL*/''", json.dumps(window_data.DECL))
ENDCSS = _rd('ending.css')
e = o_pre
if 'function talk240(' not in e:
    e = rep(e, "function drawFront(){", _rd('talk240.js') + "\nfunction drawFront(){")   # タスク240: アルバムの場面も、話す人の見せ方・メッセージ欄の色分けを同じに
e = rep(e, '<title>空港えいご物語 世界一周編 ナイロビ</title>', '<title>空港えいご物語 世界一周編 アルバム</title>')
e = rep(e, "'../world/?map=1'", "'../../world/?map=1'", 2)
e = rep(e, "worldMark('nairobi')", "void 0")
e = rep(e, "K.sage=K.hall;", "K.sage=K.hall;K.home=K.hall;")
e = rep(e, "else if(k==='poof')whoosh(t0,.5,.07,400,3000);", "else if(k==='poof')whoosh(t0,.5,.07,400,3000);else if(k==='page'){noise(t0,.09,.12,1800,'highpass');noise(t0+.08,.06,.08,2600,'highpass')}")
e = rep(e, ".cue .heard.live{color:#8a7b55}", ".cue .heard.live{color:#8a7b55}\n" + ENDCSS)
e = rep(e, "'ナイロビの かいわ：'", "'アルバムの かいわ：'")
e = rep(e, "setMode('arr');\nvar phoQ", "\n" + VOICEJS + "\n" + DIAGJS + "\n" + EVJS + "\n" + ENDJS + "\nMODES={arr:{p:[],b:'',h:'',snd:'home'}};MODE='arr';PLACES=[];\nendingStart();\nvar phoQ")
# タスク160(B9): このページには ARTBASE が無いので、録音済みの声の一覧は1つ上(tour/assets/voice/)から読む
e = rep(e, "'assets/voice/')}catch(e){return 'assets/voice/'}};", "'../assets/voice/')}catch(e){return '../assets/voice/'}};")
os.makedirs(os.path.join(ROOT, 'tour', 'ending'), exist_ok=True)
open(os.path.join(ROOT, 'tour', 'ending', 'index.html'), 'w', encoding='utf-8').write(e)
print('ending built', len(e), 'bytes')

# ---------- タスク165: 全都市インデックスの「都市ごとの場面数」を、全ページが出来たあとで各ページへ差しこむ ----------
_cnt = json.dumps(chk165_index.COUNTS, ensure_ascii=False, separators=(',', ':'))
for _c, _n in chk165_index.CITIES:
    _f = os.path.join(ROOT, 'tour', 'index.html' if _c == 'nbo' else _c + '/index.html')
    _t = open(_f, encoding='utf-8').read()
    assert _t.count('/*CIDXCNT*/{}') == 1, _f
    open(_f, 'w', encoding='utf-8').write(_t.replace('/*CIDXCNT*/{}', _cnt))
print('chk165 index counts', _cnt)

# ---------- タスク168: カールおじさんの遭遇(167)と161の練習の部品を、13都市のページにも配る ----------
# tour/ と同じ部品(phocard.js・camp.js・mouth.js・carl_theme.js・carl.js・camp.css・carl.css)と、同じ差しこみ(camp161_patches)を、
# 全ページを作ったあとで各都市のページへ機械的に入れる(手で書き写さない・部品の中身は変えない)。
# 都市のページは tour/<都市>/ にあるので、部品の中の 'assets/ だけを '../assets/ に読みかえる(絵の置き場は tour/assets/ の1か所のまま)。
# 都市には合宿のタブを足さない: 練習の場面(camp_demo1)と、その場所(PBY.camp)を、地図に出さずに引けるようにするだけ。
# チェックモードから練習を出す入口(強化合宿へ→合宿のカード gsFromHelp)はつながない(都市のチェックモードは従来のまま。点検パネルの「口の形」「カール」は check.js が部品を見つけて出す)。
CARL168_CITIES = [c for c, _n in chk165_index.CITIES if c != 'nbo']
def carl168_kit(base):
    def rb(js): return js.replace("'assets/", "'" + base + "assets/")
    art = ("if(typeof artIdFor==='function')(function(){var o=artIdFor;artIdFor=function(S){var g=S&&S.d&&S.d.bg;return g==='campK'?'camp':o(S)}})();"   # 練習の場面の背景(campK)は tour/ と同じ camp.png
           "if(!BGS.campK)BGS.campK=function(){airWall('#243050');floorAir('#3a4a78','#2f3e68')};")   # 背景画が出せないときの保険(tour/ と同じ)
    return ("\n/* ===== タスク168: 161の練習＋カールの遭遇(tour/ と同じ部品。build.py が配る) ===== */\n"
            "DLG.camp_demo1=" + J(dl['camp_demo1']) + ";PBY.camp=" + J(CAMP[0]) + ";" + art + "\n"
            + _rd('phocard.js').replace('/*PCDATA*/null', J(phocard_data.pick_payload()))
            + rb(_rd('camp.js').replace('/*CAMPDATA*/null', J(camp_data.payload())))
            + rb(_rd('mouth.js')) + rb(_rd('overlay.js')) + rb(_rd('carl_theme.js')) + rb(_rd('carl.js')) + "\n")
def carl168_city(t):
    if 'function mthEnter' in t: raise SystemExit('carl168: already has 161 parts')
    t = camp161_patches(t, hub=False)
    t = rep(t, ".cue .heard.live{color:#8a7b55}\n", ".cue .heard.live{color:#8a7b55}\n" + _rd('camp.css') + _rd('carl.css'))
    t = rep(t, "\nvar phoQ", carl168_kit('../') + "\nvar phoQ")
    return t
for _c in CARL168_CITIES:
    _f = os.path.join(ROOT, 'tour', _c, 'index.html')
    _t = carl168_city(open(_f, encoding='utf-8').read())
    if _c in ('doha', 'rovaniemi'): _t = rep(_t, "function SAYN240(){return !!spSay||", "function SAYN240(){return (!!spSay&&!luTalk)||")   # lulu_cx_patch の続き: ルルが話すあいだ、相手の人は「…」を出さない
    open(_f, 'w', encoding='utf-8').write(_t)
print('carl168 parts ->', len(CARL168_CITIES), 'city pages')

# ---------- 2026-12-26: 一息ついても切れない聞き取り(tour-src/pause1226.js)。全ページの setupAction の start の直前に差しこみ、長めの文だけ判定のタイミングを変える ----------
def pause1226_patch(t):
    t = rep(t, " function start(){\n  stopSay();resetCard();", _rd('pause1226.js') + " function start(){\n  stopSay();resetCard();")
    t = rep(t, "  var r;try{r=new SR()}catch(e){blocked('マイクが使えません');return}\n  rec=r;r.lang='en-US';", "  if(pzLong()){pzStart();return}\n  var r;try{r=new SR()}catch(e){blocked('マイクが使えません');return}\n  rec=r;r.lang='en-US';")
    t = rep(t, " G.mute=function(){if(rec){var r0=rec;rec=null;try{r0.abort()}catch(e){}}listening=false;Snd.duck(0);if(act.isConnected)setIdle();heardEl.textContent=''};\n function finish(",
               " G.mute=function(){pzOff();if(rec){var r0=rec;rec=null;try{r0.abort()}catch(e){}}listening=false;Snd.duck(0);if(act.isConnected)setIdle();heardEl.textContent=''};\n function finish(")
    t = rep(t, "  if(listening){try{if(rec)rec.stop()}catch(e){}return}\n  start()});", "  if(pzTap())return;\n  if(listening){try{if(rec)rec.stop()}catch(e){}return}\n  start()});")
    return t

# ---------- タスク244: 聞き返された単語の発音記号(CLW244_IPA)。全ページが出来たあとで、そのページの自分の番の文(y・en・cue)に出る単語の分を cmudict(ipa.py)から作る ----------
import clw244_ipa
_n244 = []
for _c, _n in chk165_index.CITIES + [('ending', '')]:
    _f = os.path.join(ROOT, 'tour', 'index.html' if _c == 'nbo' else _c + '/index.html')
    _t = open(_f, encoding='utf-8').read()
    _t, _k = clw244_ipa.fill(_t)
    _t = pause1226_patch(_t)
    _t = _t.replace('/*PVURL*/', '../privacy/' if _c == 'nbo' else '../../privacy/')   # 2026-12-26: ポリシーの入口(せっていのいちばん下)
    open(_f, 'w', encoding='utf-8').write(_t); _n244.append(_k)
print('clw244 ipa ->', len(_n244), 'pages, words', min(_n244), '-', max(_n244))

# ---------- 世界マップ(world/index.html は手書き。trip.js だけ マーカーの間に入れる) ----------
_w = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
_i, _j = _w.index('/*TRIPJS-BEGIN*/'), _w.index('/*TRIPJS-END*/')
_w = _w[:_i] + '/*TRIPJS-BEGIN*/' + _rd('trip.js') + _w[_j:]
# 2026-12-17: 飛ぶ画面の移動音(離陸・巡航・着陸)。世界マップは Snd を持たないので、このページの ac()/sndOn() に つなぐ
_i, _j = _w.index('/*MOVESND-BEGIN*/'), _w.index('/*MOVESND-END*/')
_w = _w[:_i] + '/*MOVESND-BEGIN*/' + _rd('movesnd.js') + "\nvar MV241=makeMove241({ac:function(){return ac()},out:function(a){return a.destination},on:sndOn,vol:function(){return 1}});\n" + _w[_j:]
_i, _j = _w.index('/*PKMAPJS-BEGIN*/'), _w.index('/*PKMAPJS-END*/')   # 2026-12-21夜: 次の国への演出(pocketmap.js の legFly)
_w = _w[:_i] + '/*PKMAPJS-BEGIN*/' + pocketmap_js() + _w[_j:]
open(os.path.join(ROOT, 'world', 'index.html'), 'w', encoding='utf-8').write(_w)
_w = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
_i, _j = _w.index('/*CHANTJS-BEGIN*/'), _w.index('/*CHANTJS-END*/')
_w = _w[:_i] + '/*CHANTJS-BEGIN*/' + chant_js('../tour/assets/song/') + _w[_j:]
open(os.path.join(ROOT, 'world', 'index.html'), 'w', encoding='utf-8').write(_w)
_w = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
_i, _j = _w.index('/*WXJS-BEGIN*/'), _w.index('/*WXJS-END*/')
_w = _w[:_i] + '/*WXJS-BEGIN*/' + _rd('weather.js') + _w[_j:]
open(os.path.join(ROOT, 'world', 'index.html'), 'w', encoding='utf-8').write(_w)
# タスク220: タイトルの説明(字幕)を Azure の女性の声で読む部品(narr220.js)。中継の URL は relay_url() の1か所
import narr220_inject
_w = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
open(os.path.join(ROOT, 'world', 'index.html'), 'w', encoding='utf-8').write(narr220_inject.inject(_w, relay_url()))
print('world trip.js + chant.js + weather.js + narr220.js injected')

# ---------- 自分の声のお手本(試作): 声パックを端末に取り込むページ(/ownvoice/。tour/ の外=都市ページ扱いの検査に入れない。同じサイトなので端末の保存はゲームと共通)。通信しない。声はこのページにもリポジトリにも置かない ----------
import ownvoice_page
os.makedirs(os.path.join(ROOT, 'ownvoice'), exist_ok=True)
open(os.path.join(ROOT, 'ownvoice', 'index.html'), 'w', encoding='utf-8').write(ownvoice_page.html(_rd('ownvoice.js')))
print('ownvoice page -> ownvoice/index.html')

# ---------- 2026-12-25: ネットにつながらないときの1枚(sw.js)。ゲームの中身はためない。全ページが出来たあとで、登録の1行を入れる ----------
import offline1225_build
offline1225_build.build()
