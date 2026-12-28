# -*- coding: utf-8 -*-
"""2026-12-28 キング「人名・固有名詞は、発音判定から外してください。言えなくても、言い方が違っても、スルーして次へ進める形に」。
自分の番の文(カンペ)に出る人名・固有名詞・国の言葉の一覧。判定(names1228.js)・一覧の報告・恒常テストが、この1か所を使う。

書き方(1つの区分は「/」区切り):
  ・大文字で始まる語は、その形のときだけ当たる(King は当たる・king は当たらない)。
  ・小文字で始まる語(国の言葉)は、文の頭で大文字になっても当たる(asante / Asante)。
  ・何語かの組は、その並びのときだけ当たる(Big Ben)。[ ] があるときは、[ ] の中の語だけを外し、残りは目印(river [Main])。
  ・'s は付いていても当たる(Lulu's)。
残すもの(これまでどおり判定する語): 種類を表すふつうの言葉(station・airport・market・museum・village・bridge・beach・line・card など)、English、曜日と Christmas、
  英語でふつうに使う食べ物(espresso・gelato・pasta・pretzel・ramen など)、OK・Wi-Fi・SIM・ATM・T-shirt など。
新しい都市や場面で名前を足したら、ここにも足す(足し忘れは tests/test_names1228.py が見つける)。"""
import re

GROUPS = [
 ('person', '人・キャラクターの名前',
  "Khalid / Aino / Eleni / Giulia / Lena / Katja / Oliver / Tiago / Marcus / Leilani / Liam / Mei Ling / Malee / Amani / "
  "Lulu / King / Ken / K-E-N / Tanaka / "
  "Aled / Amber / Aria / Ashley / Brian / Christopher / Clara / Connor / Davis / Elizabeth / Emily / Eric / Hello, [Guy] / Jacob / Jason / Jenny / Libby / "
  "Mia / Michelle / Monica / Natasha / Nia / Roger / Ryan / Sara / Sonia / Thomas / William / "
  "Duke / Max / Haggan / Fanihi / Santa Claus / Santa / Pooh / Eeyore / Aladdin / Goethe / Chagall / Buddha / Buddhas / Ganesha / Caesar / [Patience] and [Fortitude] / [Patience], please / Fortitude"),
 ('place', '国・町・場所・乗り場の名前',
  "Japan / Tokyo / Haneda / Kenya / Nairobi / Qatar / Doha / Dubai / Guam / Tumon / Lapland / Rovaniemi / Helsinki / Greece / Athens / Italy / Rome / Roma / Milan / Switzerland / Zurich / Lucerne / "
  "Frankfurt / Cologne / Mainz / Brussels / London / Lisbon / Portugal / New York / Honolulu / Hawaii / Sydney / Singapore / Thailand / Bangkok / Pattaya / Canada / Istanbul / Tahiti / Asia / Auckland / "
  "Addis Ababa / Bogota / Cusco / Dallas / Houston / Lima / Madrid / Miami / San Francisco / "
  "Maasai / Villa Rosa Kempinski / Souq Waqif / Msheireb / Corniche / JW Marriott Marquis / Arctic Circle / Acropolis / Plaka / Colosseum / Termini / Alps / river [Main] / Roemer / Sachsenhausen / "
  "Heathrow / Paddington / Westminster / Camden / Big Ben / Great Court / [Central] line / Tube / Underground / Alfama / Belem / Belém / Estrela / Tagus / "
  "Manhattan / Brooklyn / Broadway / Jamaica / [Howard] Beach / [Bow] Bridge / [Central] Park / Edison / Waikiki / Diamond Head / Kona / Bronte / Manly / [Opera] House / [Opera] Houses / "
  "Marina Bay Sands / [Marina] Bay / Merlion / Rain Vortex / Katong / Sentosa / Palawan / Siloso / Tanjong / Tanah Merah / "
  "Wat Arun / Wat Saman / Don Mueang / Chachoengsao / Phaya Thai / BTS / SAT-1 / [Red] Line"),
 ('brand', '店・会社・切符・品物の名前',
  "M-Pesa / M-PESA / Uber / Emirates / Nol / Eurostar / ICE / TAP Air Portugal / MetroCard / Opal / EZ-Link / HOLO / [Rabbit] card / ESTA / Hana Tour Guam / Star Alliance / STAR ALLIANCE / oneworld Explorer / "
  "Rivella / Ovomaltine / Spezi / Vegemite / POG / Beefeater"),
 ('people', '国の人・国の言葉の名前(English は残す)',
  "Japanese / Swahili / Kenyan / Arabic / Finnish / Greek / Athenian / Romans / Swiss / British / Hawaiian / Aussie / Thai"),
 ('local', '国の言葉(あいさつ・土地の食べ物や物)',
  "jambo / asante sana / asante / karibu / lala salama / sasa / tamu / Pole / safari njema / rafiki / nyama choma / ugali / kachumbari / dhania / kikoi / chapati / "
  "marhaba / shukran / yalla / salaam alaikum / ma'al salaama / karak / machboos / hammour / balaleet / souq / dhow / kandura / shawarma / "
  "kiitos paljon / kiitos / moi / hyvää matkaa / tervetuloa / sisu / glogi / poro / poronkäristys / salmiakki / "
  "kalimera / efharisto / opa / yassas / souvlaki / freddo / frappe / loukoumades / tirokafteri / mastic / "
  "ciao / buongiorno / buona giornata / buonanotte / arrivederci / salve / grazie mille / grazie / naturale / binario / un caffè / caffe / cacio e pepe / coda alla vaccinara / cornetto / "
  "grüezi / merci / danke schön / danke / uf widerluege / gleis / Geschnetzeltes / "
  "ei gude, wie / gude / tschüss / Grüne Soße / Bembel / "
  "bom dia / obrigado / ola / olá / tudo bem / bica / galao / meia de leite / pastéis de nata / bacalhau / fado / "
  "aloha / mahalo nui loa / mahalo / a hui hou / ohana / ono / lei / lanai / poi / the [poke] / shoyu / malasada / "
  "humu-humu-nuku-nuku-apu-a'a / humuhumunukunukuapuaa / humu-humu / humuhumu / humu / nuku / finadene / kelaguen / "
  "hooroo / g'day / mata ne / "
  "kopi peng / kopi O / kopi C / kopi / ta bao / teh tarik / bak kut teh / bandung / laksa / kaya / terima kasih / selamat jalan / xie xie / chope / "
  "sawasdee khrap / sawasdee / khop khun khrap / khop khun krap / khop khun / khob khun / mai pen rai / mai sai pak chee / Pad Thai / tom yum"),
]

def _w(t):
    """語の前後の記号を落とす(names1228.js の nmW と同じ)"""
    t = t.replace('’', "'").replace('‘', "'").replace('`', "'")
    return re.sub(r"^[^0-9A-Za-zÀ-ɏ]+|[^0-9A-Za-zÀ-ɏ]+$", '', t)

def phrases():
    """[(区分, [語...], [外す=1/目印=0 ...], 元の書き方)]"""
    out = []
    for key, _ja, s in GROUPS:
        for p in s.split(' / '):
            p = p.strip()
            if not p: continue
            br = '[' in p; ws = []; fl = []; on = False
            for t in p.split():
                if '[' in t: on = True
                ws.append(_w(t)); fl.append(1 if (on or not br) else 0)
                if ']' in t: on = False
            out.append((key, ws, fl, p))
    return out

def payload():
    """ページに入れる形: "語 語" / 目印のある組は "語 *語"(* が外す語)。語の数が多い順に当てるのはページ側"""
    out = []
    for _k, ws, fl, p in phrases():
        out.append(' '.join(('*' + w) if (f and not all(fl)) else w for w, f in zip(ws, fl)))
    if len(set(out)) != len(out): raise SystemExit('names1228: 同じ語が2回: ' + ', '.join(sorted(x for x in set(out) if out.count(x) > 1)))
    return out

def _eq(p, w):
    if p == w: return True
    if re.sub(r"'s$", '', w) == p: return True
    return p[:1].islower() and w[:1].lower() + w[1:] == p

def flags(toks):
    """語の並び → 名前なら その組の番号+1、ちがえば 0(names1228.js の nmFlags と同じ)"""
    P = phrases(); ws = [_w(t) for t in toks]; n = len(ws); out = [0] * n
    order = sorted(range(len(P)), key=lambda i: -len(P[i][1]))
    for i in range(n):
        for j in order:
            q, fl = P[j][1], P[j][2]
            if i + len(q) > n or not all(_eq(q[k], ws[i + k]) for k in range(len(q))): continue
            if any(f and out[i + k] for k, f in enumerate(fl)): continue
            for k, f in enumerate(fl):
                if f: out[i + k] = j + 1
            break
    return out

def lines(root):
    """自分の番の文(カンペ・選択肢)を、できあがったページと出来事のデータから集める: {文: {ページの名前, ...}}(* は外してある)"""
    import glob, os
    import clw244_ipa, enc1220_data, conv_data
    pages = {'nairobi': 'tour/index.html', 'dubai': 'dubai/index.html', 'guam': 'guam/index.html'}
    for f in sorted(glob.glob(os.path.join(root, 'tour', '*', 'index.html'))):
        k = f.replace(os.sep, '/').split('/')[-2]
        if k != 'maptest': pages[k] = 'tour/%s/index.html' % k
    S = {}
    def add(s, k):
        s = s.replace('\\"', '"').replace("\\'", "'").replace('*', '')
        s = re.sub(r'\\u([0-9a-f]{4})', lambda m: chr(int(m[1], 16)), s)
        if re.search('[A-Za-z]{2}|^I ', s) and not re.match(r'^#?[0-9a-f]{6}$', s): S.setdefault(s, set()).add(k)
    for k, f in pages.items():
        t = open(os.path.join(root, f), encoding='utf-8').read()
        for a, b in clw244_ipa.PAT.findall(t): add(a or b, k)
        for m in re.findall(r'wst\("((?:[^"\\]|\\.)*)"\)', t): add(m, k)
    E = enc1220_data.payload(); ALL = '全都市(知らない人・友達)'
    def asks(L, k):
        for a in L:
            for o in a[1]: add(o[0], k)
    for x in E['lv']: add(x[1], ALL)
    for x in E['close'] + E['rb']: add(x[1], ALL)
    for x in E['rm']: add(x[0], ALL)
    for tp in E['tp']:
        for o in tp['o']: add(o['y'], ALL)
    asks(E['ra'], ALL)
    for c, r in E['ru'].items():
        k = '全都市(友達の再登場:%s)' % c
        asks(r['hi'], k); asks(r['ask'], k)
        for b in r['bye']: add(b[1], k)
    for c, a in E['ca'].items(): asks(a, '友達の問いかけ:%s' % c)
    for v in conv_data.DREAM.values(): add(v[2], '夢')
    return S
