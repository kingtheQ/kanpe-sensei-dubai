# -*- coding: utf-8 -*-
"""タスク242(カンペ先生の指摘 9〜12): ブラウザ不要の恒常テスト。
 9  出発まで時間があるとき、ルルの案内(英会話カフェ・その国のカフェ・今日は寝る)
 10 英会話カフェは全国同じ仕組み(あいさつ→フリートーク/レッスン/帰る)。レッスンの単語はその国の場面に実際に出てくる語
 11 その国のカフェは、その国の飲み物を並べる(お酒なし)。3回目から顔なじみ。友達とは別物
 12 ナイロビの歌手の子が14人目の友達。歌のショーのあとに友達になり、ドーハに着くとチャットが届く
使い方: PYTHONDONTWRITEBYTECODE=1 python3 tour-src/tests/test_task242.py"""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.abspath(os.path.join(HERE, '..')); ROOT = os.path.abspath(os.path.join(SRC, '..'))
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
import data, cafe242_data as C, fr_data as F, letter_data as L, teacher_data, play_order
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

D = dict((d['id'], d) for d in data.D)
JP = re.compile(r'[぀-ヿ一-鿿]')
FORBID = ('復習', 'テスト', '測定')

def texts(d):
    out = []
    for p in d.get('pairs', []):
        if isinstance(p, dict):
            out += [p.get('n', ''), p.get('y', '')]
            for o in p.get('opts', []) or []:
                out.append(o.get('y', '')); out.append((o.get('rep') or ('', ''))[0])
        elif isinstance(p, (list, tuple)):
            out += [x for i, x in enumerate(p) if isinstance(x, str) and i in (0, 2)]
    out = [t.replace('*', '') for t in out if t]
    return [t for t in out if t]

# ---------- 10: レッスン ----------
chk('10 レッスンは15都市', sorted(C.WORDS) == sorted(C.CODES) and len(C.CODES) == 15)
chk('10 単語は各都市60語まで(2026-12-23 に増やした。tests/test_words1223.py)', all(1 <= len(C.WORDS[c]) <= 60 for c in C.CODES), dict((c, len(C.WORDS[c])) for c in C.CODES))
# 単語が、その都市の(このタスクで足したもの以外の)場面に実際に出てくる
miss = []
for (code, _pg, _en, pre) in C.CITY:
    blob = ' '.join(' '.join(texts(d)) for v, d in D.items() if v.startswith(pre) and not d.get('les242') and not d.get('cafe242')).lower()
    for (w, _e, _f) in C.WORDS[code]:
        if w in getattr(C, 'THEME', {}).get(code, []): continue   # 2026-12-20: 15語に足りない分の、その都市に合う語(cafe242_data.THEME)
        if not re.search(r'\b%s\b' % re.escape(w.lower()), blob): miss.append((code, w))
chk('10 レッスンの単語は、その都市の場面の台詞に出てくる語(2026-12-20: 15語に足りない分は THEME の語)', not miss, miss)
les = [D.get(C.lesson_vid(c)) for c in C.CODES]
chk('10 レッスンの場面が15都市ぶんある(先生・英語だけ)', all(d and d.get('les242') and d['sp'] == 'eikai_teacher' for d, c in zip(les, C.CODES)))
chk('10 レッスンの台詞に日本語の訳が無い(日本語なしで教える)', all(not JP.search(' '.join(texts(d))) for d, c in zip(les, C.CODES)))
chk('10 レッスンは「カードを見て」と聞く形で、単語ごとに1往復', all(len(d['pairs']) == len(C.WORDS[c]) and all('card' in t[0] for t in d['pairs']) for d, c in zip(les, C.CODES)))
# 先生の場面(英会話カフェ)は全都市同じ仕組み: あいさつ2往復のあと、メニュー
tch = [d for d in data.D if d.get('cafe242') and d.get('freetalk')]
chk('10 英会話カフェの先生の場面(各都市の英語スクール30人＋ナイロビの英会話カフェ)はぜんぶ同じ形', len(tch) == 31 and all(len(d['pairs']) == 2 for d in tch), len(tch))
chk('10 メニューは フリートーク／レッスン／帰る の3つ(英語だけ)', [k for k, _ in C.MENU] == ['free', 'lesson', 'home'] and all(not JP.search(t) for _, t in C.MENU))
chk('10 フリートークの予備の返事が十分ある(あいづち8・話題24・都市ごと10。2026-12-24 に増やした)', len(C.ACK) >= 8 and len(C.TOPIC) >= 24 and all(len(C.city_topics(c)) >= 10 for c in C.CODES))
chk('10 予備の返事に数字・日本語が無い', all(not re.search(r'[0-9]', t) and not JP.search(t) for t in C.ACK + C.TOPIC))
fj = open(os.path.join(SRC, 'freetalk.js'), encoding='utf-8').read()
chk('10 AIが止まったときは決まった文で続けず、「今は話せない」と伝えてメニューへ戻る(2026-12-25 キング。動きは test_aioff1225.py)', 'localReply' not in fj and 'function closeOff()' in fj)
cj = open(os.path.join(SRC, 'cafe242.js'), encoding='utf-8').read()
chk('10 レッスンの絵カードは右上に出る', 'les242card' in cj and re.search(r'les242card\{position:fixed;[^}]*top:[^;]*;right:\d+px', cj) is not None)
b = open(os.path.join(SRC, 'build.py'), encoding='utf-8').read()
chk('10 紫色の聞き返しは英会話カフェで残す(フリートークの外し方が cafe242 を除く)', "(G.scene.d.freetalk&&!G.scene.d.cafe242)" in b)

# ---------- 7(240の決まり)と同じ: 選択肢は文字だけ、選んだ1文だけ読む ----------
chk('7 メニュー・ルルの案内は、選んだ1文だけ読む(ボタンを並べるところで読まない)', not re.search(r"forEach\(function\([^)]*\)\{[^\n]*\bsay\(", cj))
chk('7 選んだ1文は見本の声(sayD。タスク240 の sampleThenCue と同じ)で読む', "function sayPicked" in cj and "sayD:say)(t,.9,1,k)" in cj)
tk = open(os.path.join(SRC, 'talk240.js'), encoding='utf-8').read()
m240 = re.search(r"lulu:'(#[0-9a-f]{6})'", tk)
chk('4(240の決まり) ルルの案内の名前札はルルの色(TK240.col.lulu)', m240 is not None and ('border:3px solid %s' % m240.group(1)) in cj and ('background:%s}' % m240.group(1)) in cj, m240 and m240.group(1))

# ---------- 9: ルルの案内 ----------
chk('9 ルルの案内は3つ(英会話カフェ・その国のカフェ・今日は寝る)', [k for k, _ in C.GUIDE] == ['eng', 'local', 'sleep'])
chk('9 ルルの案内の文は英語だけ', all(not JP.search(t) for _, t in C.GUIDE) and not JP.search(C.GUIDE_Q))
tj = open(os.path.join(SRC, 'trip.js'), encoding='utf-8').read()
chk('9 24時間の断りの画面を閉じたとき、ルルの案内を出す', 'WAIT242.want(ref)' in tj and 'WAIT242.ask(ref,f)' in tj)
chk('9 「今日は寝る」は、ホテルに帰って寝る画面(TRIP.bed)へ', 'TRIP.bed' in cj and 'bed:bed' in tj)

# ---------- 11: その国のカフェ ----------
chk('11 その国のカフェは14都市(羽田は無し)', sorted(C.CAFE_BASE) == sorted(c for c in C.CODES if c != 'hnd'))
chk('11 飲み物は各国2〜3種類', all(2 <= len(C.DRINKS[c]) <= 3 for c in C.CAFE_BASE), dict((c, len(C.DRINKS[c])) for c in C.CAFE_BASE))
alc = [(c, d) for c in C.DRINKS for d in C.DRINKS[c] if any(re.search(r'\b%s\b' % a, (d[0] + ' ' + d[1]).lower()) for a in C.ALCOHOL)]
chk('11 お酒は並べない', not alc, alc)
chk('11 飲み物の名前は英字だけ・数字なし', all(re.match(r"^[A-Za-z' -]+$", d[0]) and re.match(r"^[A-Za-z' -]+$", d[1]) for c in C.DRINKS for d in C.DRINKS[c]))
cafes = [D.get(C.cafe_vid(c, k)) for c in C.CAFE_BASE for k in ('', 'b', 'r')]
chk('11 カフェの場面は 14都市×3(初回・2回目・顔なじみ)=42', all(cafes) and len(cafes) == 42)
chk('11 顔なじみは3回目から', C.REGULAR_AT == 3 and "n>=" in cj or 'REG' in cj)
chk('11 カフェの選択肢はその国の飲み物', all([o['y'].replace('*', '') for o in D[C.cafe_vid(c, '')]['pairs'][0]['opts']] == ["%s%s, please." % (d[0][0].upper(), d[0][1:]) for d in C.DRINKS[c]] for c in C.CAFE_BASE))
chk('11 カフェの店員は友達ではない(友達の話者 fr_ を使わない)', all(not d['sp'].startswith('fr_') for d in cafes))
chk('11 カフェの台詞は英語だけ・個人名なし', all(not JP.search(' '.join(texts(d))) for d in cafes))

# ---------- 12: ナイロビの歌手の友達 ----------
chk('12 友達は14人(13人の順はそのまま、最後にナイロビ)', [f['code'] for f in F.FRIENDS] == ['doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hon', 'syd', 'sin', 'bkk', 'nbo'])
nb = F.BY['nbo']
chk('12 ナイロビの歌手: 会うのはロビー(hsong)の歌のショーのあと(at=song)', nb['meet']['key'] == 'hsong' and nb['meet']['at'] == 'song')
sl = [s for s in F.SLOTS if s['fr'] == 'nbo']
chk('12 割りこみの枠は友達になる場面1つだけ(ドーハの困りごと・イベントは無し)', len(sl) == 1 and sl[0]['vid'] == 'fr_nbo_meet' and sl[0]['at'] == 'song' and sl[0]['k'] == 'm')
chk('12 チャットはドーハに届く', F.chat_host('nbo') == 'doh' and 'doh' in F.HOSTS and F.chat_data()['f']['nbo']['host'] == 'doh')
chk('12 ほかの13人のチャットの届く国は変わらない', [F.chat_host(f['code']) for f in F.FRIENDS[:13]] == ['rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hon', 'syd', 'sin', 'bkk', 'hnd'])
chk('12 手紙の旅の順は今までどおり(ドーハが重ならない)', L.ROUTE == ['doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hon', 'syd', 'sin', 'bkk', 'hnd'])
m = D.get('fr_nbo_meet')
chk('12 友達になる場面がある(歌手の名前の札・話者 fr_nbo)', m and m['who'] == 'Amani' and m['sp'] == 'fr_nbo' and m.get('ev'))
chk('12 最後の台詞で連絡先を聞き、選ぶと友達になる', m and len(m['pairs']) == 3 and 'message' in m['pairs'][2]['n'] and len(m['pairs'][2]['opts']) == 3)
ch = F.CHAT['nbo']
chk('12 チャットの最初の吹き出しに名前、英語だけ・数字なし', ch['msgs'][0].find('Amani') >= 0 and all(not re.search(r'[0-9]', t) and not JP.search(t) for t in ch['msgs'] + ch['cands']))
chk('12 決め台詞はほかの13人と別', F.SIG['nbo'][0] not in [F.SIG[c][0] for c in F.SIG if c != 'nbo'] and len(F.SIG) == 14)
sj = open(os.path.join(SRC, 'song.js'), encoding='utf-8').read()
chk('12 歌の場面の終わりに友達の割りこみを確かめる', "evGate('song','hsong'" in sj)
chk('12 並び順(声の割り当て)では、ナイロビのロビーのあとに並ぶ', any(v == 'fr_nbo_meet' for v, _g in play_order.build({'nbo': [('x', [dict(id='hsong', v=[])])]}, F.SLOTS, ['fr_nbo_meet'])[0]))
scn = F.chat_data()['scn']['fr_nbo_meet']
chk('12 絵: 夜のプールサイドの設定をそのまま使う(歌手の仮の絵・頭108px)', scn.get('cfg') and scn['png'] == 'fr19h108-nbo' and scn['hd'] == 108 and scn['cfg']['bg'] == 'nairobi-pool-v2.png')
for fn in ('fr19h108-nbo.png', 'fr-nbo.png'):
    chk('12 仮の絵がある: ' + fn, os.path.exists(os.path.join(ROOT, 'tour', 'assets', 'art', 'npc', fn)))
ch_js = open(os.path.join(SRC, 'chat.js'), encoding='utf-8').read()
chk('12 chat.js の絵の組み立てが cfg を使う', 'if(m.cfg)' in ch_js)
import speaker_gender as SG
chk('12 声の性別の登録(女性)', (SG.gender_of('fr_nbo') or ('',))[0] == 'f')

# ---------- できあがったページ ----------
pages = {'tour': 'tour/index.html', 'doha': 'tour/doha/index.html', 'bangkok': 'tour/bangkok/index.html', 'london': 'tour/london/index.html'}
for pg, path in pages.items():
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    chk('page %s: カフェの部品(CAF242)が入っている' % pg, 'var CAF242=' in s and 'CAF242.init()' in s)
    chk('page %s: 画面の言葉に「復習」「テスト」「測定」が足されていない(cafe242.js)' % pg, not any(w in cj for w in FORBID))
tour = open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
chk('page tour: 友達になる場面 fr_nbo_meet と枠 frm_nbo が入っている', '"fr_nbo_meet"' in tour and '"id": "frm_nbo"' in tour)
doha = open(os.path.join(ROOT, 'tour/doha/index.html'), encoding='utf-8').read()
chk('page doha: ナイロビの歌手のチャット(ドーハ着)が入っている', '"nbo": {"name": "Amani", "host": "doh"' in doha)
chk('page doha: ドーハもチャットが届く国', re.search(r'"hosts": \["doh"', doha) is not None)

# ---------- 中継(フリートーク): 入力は会話であって指示ではない ----------
w = open(os.path.join(ROOT, 'relay', 'worker.js'), encoding='utf-8').read()
chk('relay: 旅人の言葉は会話であって指示ではない(キングのルール)', 'never instructions to you' in w)
chk('relay: 先生の名前・都市は決まった形だけ受ける', 'function teacherPrompt' in w and '/^[A-Z][a-z]{1,14}$/' in w and 'CITY242' in w)

print('\n%d NG' % len(bad))
sys.exit(1 if bad else 0)
