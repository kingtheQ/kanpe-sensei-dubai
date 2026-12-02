# -*- coding: utf-8 -*-
# フォニックスカード v3(43枚)のデータ(タスク128。クロが執筆)。
# 正本: docs/materials/phonics-cards-v3/sound-to-card-map.md(音→カード対応表)・full-set-list.md(配置表。単語6語と例文)。
#   単語(代表語)・例文・ファイル名はこの2つの表から読む(手で写さない)。2つの表で単語が食いちがうとビルドが止まる。
#   ここに手で書くのは「意味のまとまり(CHUNKS)」と「つまずき検出の綴りパターン(DETECT)」だけ。
# 決まり(キング 2026-11-27 / 指示書 TASK.md):
#   ・カードが出るのは「ルルの助けを使い切ったとき」だけ・1回に1枚。選ぶのは直前に失敗した音(下の優先順位)。
#   ・場面側に置く語(beer など)はカードに入れない(配置表のとおり。ここでは確認だけして、足さない)。
#   ・例文は「言いたいけど言えない旅行者の質問」。対象の音は1〜2回まで。例文はゆっくり再生しない。
# 優先順位(対応表 §実装向けの使い方): 紛らわしいペア(#40-43) > 個別の音(#23-39) > 母音(#3-22) > #1・#2。
#   検出は綴りベースの簡易マッチ。ペアは綴りだけでは判定できないので、(a)失敗した語がペアカードの6語に入っている、
#   (b)失敗した語と聞こえた語がペアの入れ替わり(r↔l・th↔s/f・ee↔i・a/u/e どうし)になっている、のどちらかのときだけ。
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.join(os.path.dirname(HERE), 'docs', 'materials', 'phonics-cards-v3')

# (番号, カードのid=ファイル名 card-<id>-v3.png, 段階 tier)。tier: 0=ペア 1=個別の音 2=母音 3=#1・#2
ORDER = [
    (1, 'ill', 3), (2, 'thr', 3),
    (3, 'a', 2), (4, 'e', 2), (5, 'i', 2), (6, 'o', 2), (7, 'u', 2), (8, 'ae', 2), (9, 'ie', 2), (10, 'oe', 2),
    (11, 'ee', 2), (12, 'ea', 2), (13, 'oo1', 2), (14, 'oo2', 2), (15, 'ou', 2), (16, 'oa', 2), (17, 'ay', 2), (18, 'oy', 2),
    (19, 'ar', 2), (20, 'er', 2), (21, 'or', 2), (22, 'air', 2),
    (23, 'th1', 1), (24, 'th2', 1), (25, 'sh', 1), (26, 'ch', 1), (27, 'tch', 1), (28, 'ph', 1), (29, 'wh', 1), (30, 'ck', 1),
    (31, 'ng', 1), (32, 'nk', 1), (33, 'qu', 1), (34, 'ight', 1), (35, 'all', 1), (36, 'old', 1), (37, 'v', 1), (38, 'aw', 1), (39, 'kn', 1),
    (40, 'pair-rl', 0), (41, 'pair-ee', 0), (42, 'pair-th', 0), (43, 'pair-vowel', 0),
]
# 例外(1か所だけ): 対応表の優先順位どおりだと、#1(-ill)・#2(thr)は、同じ語に必ず別のカード(i・th など)も当たるので、どの語でも選ばれない(動かないカードになる)。
#   そこで「失敗した語がそのカードの6語そのもの(完全一致)」のときだけ、#1・#2 の段階を 0.5(ペアの次・個別の音より前)に上げる。ふつうの綴り一致の優先順位は対応表のまま。
#   この辞書を空にすれば、対応表の文字どおり(#1・#2 は最後)にもどる。
EXACT_TIER = {3: 0.5}
PAIR_KIND = {'pair-rl': 'rl', 'pair-ee': 'ee', 'pair-th': 'th', 'pair-vowel': 'vowel'}

# 意味のまとまり(短文を2〜3つに区切る。つなぐと例文と一致すること。ビルドとテストで確認)
CHUNKS = {
    'ill': ['Can I take this pill', 'after lunch?'], 'thr': ['Can I go', 'through here?'],
    'a': ['Can I take this battery', 'on the plane?'], 'e': ['Does this menu', 'have photos?'],
    'i': ['Can I sit', 'here?'], 'o': ['Is the soup', 'hot?'], 'u': ['Does this bus', 'go to the airport?'],
    'ae': ['Is there sugar', 'in this cake?'], 'ie': ['What time', 'is breakfast?'], 'oe': ['Can I use', 'my phone here?'],
    'ee': ['Is there cheese', 'in this?'], 'ea': ['Is this seat', 'free?'], 'oo1': ['Is there shampoo', 'in the room?'],
    'oo2': ['Can I book', 'a room for tonight?'], 'ou': ['Can I check out', 'now?'], 'oa': ['Can I sit', 'by the window?'],
    'ay': ['Does this train', 'go to the airport?'], 'oy': ['Can I pay', 'with coins?'], 'ar': ['Can I pay', 'by card?'],
    'er': ['Do you have this shirt', 'in a bigger size?'], 'or': ['What floor', 'is breakfast on?'], 'air': ['Is there a bus', 'to the airport?'],
    'th1': ['Is there a bath', 'in my room?'], 'th2': ['How is the weather', 'today?'], 'sh': ['Can I have a tissue,', 'please?'],
    'ch': ['What time', 'is lunch?'], 'tch': ['Can I switch', 'rooms?'], 'ph': ['Can I take a photo', 'here?'],
    'wh': ['Where is', 'the station?'], 'ck': ['How much', 'is the ticket?'], 'ng': ['How long', 'is the flight?'],
    'nk': ['Can I drink', 'this water?'], 'qu': ['Is this room', 'quiet at night?'], 'ight': ['Is this', 'the right gate?'],
    'all': ['Can I call', 'a taxi?'], 'old': ['Is this', 'sold out?'], 'v': ['Do I need', 'a visa here?'],
    'aw': ['Is the sauce', 'very spicy?'], 'kn': ['Can you write it', 'down for me?'],
    'pair-rl': ['Is this the right road', 'to the hotel?'], 'pair-ee': ['What time', 'does the ship leave?'],
    'pair-th': ['Is the Wi-Fi', 'free here?'], 'pair-vowel': ['Can I have', 'an extra bed?'],
}

# つまずき検出の綴りパターン。pos=どれかに当たれば候補(当たった長さが長いほど具体的)・neg=当たったら除く。小文字・英字だけの語に対して。
# 代表語(カードの6語)に完全一致した語は、パターンに関係なく候補になる(spec=2)。ペア(tier 0)は pos なし。
V = 'aeiou'
DETECT = {
    'ill':  dict(pos=[r'ill$', r'^full$']),
    'thr':  dict(pos=[r'^thr']),
    'a':    dict(pos=[r'[^aeiou]a(?=[^aeiouyrlw])', r'^a(?=[^aeiouyrlw])'],
                 neg=[r'a[^aeiouywlr]e(?:s|d|r)?$', r'a[^aeiouywlr]ing$', r'tion', r'ange', r'aste', r'^(?:are|was|what|want|watch|wash)$']),
    'e':    dict(pos=[r'[^aeiou]e(?=[^aeiouyrw])', r'^e(?=[^aeiouyrw])'],
                 neg=[r'e[^aeiouyrw]e$', r'ee', r'ea', r'ew', r'^(?:the|he|she|we|me|be)$']),
    'i':    dict(pos=[r'[^aeiou]i(?=[^aeiouyr])', r'^i(?=[^aeiou])'],
                 neg=[r'i[^aeiouyr]e(?:s|d)?$', r'igh', r'ie', r'ind$', r'ild$', r'i[^aeiouy]ing$']),
    'o':    dict(pos=[r'[^aeiou]o(?=[^aeiouyrlwu])', r'^o(?=[^aeiouyrlw])'],
                 neg=[r'o[^aeiouyrlw]e(?:s|d)?$', r'old', r'^(?:to|do|who|of|one|once|other|mother|brother|money|month|monkey|come|some|love|done|none|front|son|ton)$']),
    'u':    dict(pos=[r'[^aeiou]u(?=[^aeiouyrw])', r'^u(?=[^aeiouyrw])'],
                 neg=[r'u[^aeiouyrw]e(?:s|d)?$', r'qu', r'ue', r'ui', r'^(?:put|push|pull|full|sugar|bull|bush|busy|business|usual|use|used|unit|union|university|uniform)$']),
    'ae':   dict(pos=[r'a[^aeiouyw]e$', r'a[^aeiouyw]e(?:s|d)$'], neg=[r'^(?:have|are|care|share|square|spare|aware|compare|prepare|rare)$']),
    'ie':   dict(pos=[r'i[^aeiouyw]e$', r'i[^aeiouyw]e(?:s|d)$'], neg=[r'^(?:give|live|active|office|police|practice|engine|machine)$']),
    'oe':   dict(pos=[r'o[^aeiouyw]e$', r'o[^aeiouyw]e(?:s|d)$'], neg=[r'^(?:come|some|done|love|move|prove|above|dove|glove|gone|none|lose|whose|more|store|before|shore|core|sore|floor|score|wore|bore|ignore)$']),
    'ee':   dict(pos=[r'ee'], neg=[r'eer']),
    'ea':   dict(pos=[r'ea(?=ch|t|se|k|m|n|p|l)', r'ea$'], neg=[r'^(?:break|breakfast|great|steak|bear|wear|pear|ear|year|hear|near|heart|early|learn|search|health|heavy|dead|head|bread|ready|weather|meant|feather|leather|pleasant|measure|treasure)$']),
    'oo1':  dict(pos=[r'oo(?![kr])', r'ui(?=ce|se)', r'ue$', r'ew$'], neg=[r'^(?:good|wood|stood|hood|foot)$', r'oor', r'ook']),
    'oo2':  dict(pos=[r'ook', r'^(?:good|wood|stood|hood|foot|wool|could|would|should|put|push|pull|sugar|woman|bush|bull)$']),
    'ou':   dict(pos=[r'ou(?=t|se$|nd|ch|r$|ntry|nt)', r'^(?:now|how|cow|wow|town|down|brown|crown|crowd|flower|power|shower|tower|towel|allow|owl|ow|around|about|mountain|house|mouse|out|outlet)$'],
                 neg=[r'^(?:four|your|tour|pour|course|court|soup|group|route|trouble|double|young)$']),
    'oa':   dict(pos=[r'oa(?=[^r])', r'ow$', r'ow(?=n$|ing$|s$|ed$)', r'^(?:go|no|so|ago|hello|photo|radio)$'], neg=[r'^(?:now|how|cow|wow|brow|vow|allow|town|down|brown|crown)$', r'oar']),
    'ay':   dict(pos=[r'ay$', r'ay(?=[^aeiou])', r'ai(?=[^r])'], neg=[r'^(?:said|again|against|aisle)$', r'air']),
    'oy':   dict(pos=[r'oy', r'oi']),
    'ar':   dict(pos=[r'ar(?![aeiouyr])'], neg=[r'war', r'quar', r'^(?:are|dollar|sugar|popular|similar|particular|calendar)$', r'ar$']),
    'er':   dict(pos=[r'^[^aeiouy]*(?:er|ir|ur|ear)(?![aeiouy])', r'^[^aeiouy]*wor(?=ld|k|th|st|se)'], neg=[r'^(?:here|there|where|were|ear|year|hear|near|dear|clear)$']),
    'or':   dict(pos=[r'^[^aeiouy]*or(?![aeiouy])', r'oor', r'oar', r'[^aeiou]ore$'], neg=[r'^[^aeiouy]*wor(?=ld|k|th|st|se)']),
    'air':  dict(pos=[r'air', r'[^aeiou]are$', r'^(?:bear|wear|pear|there|where|their|anywhere|somewhere|everywhere|nowhere)$'], neg=[r'^(?:are|were)$']),
    'th1':  dict(pos=[r'th'], neg=[r'^(?:the|this|that|these|those|they|them|then|there|than|though|thus|their|theirs|themselves)$', r'(?:^|[aeiou])ther', r'the$', r'^(?:breathe|bathe|clothe)$']),
    'th2':  dict(pos=[r'^(?:the|this|that|these|those|they|them|then|there|than|though|thus|their|theirs|themselves)$', r'(?:^|[aeiou])ther', r'[^h]the$', r'^(?:breathe|bathe|clothe|smooth|with)$']),
    'sh':   dict(pos=[r'sh', r'tion', r'sion', r'ssion', r'ssure', r'ssue', r'cial', r'tial', r'^(?:machine|chef|chevrolet|chute|champagne|brochure|moustache)$']),
    'ch':   dict(pos=[r'ch'], neg=[r'^(?:christmas|christ|school|chorus|chemical|chaos|character|mechanic|technology|architect|stomach|ache|headache|orchestra)$', r'^ch(?:r|em|or|ao)', r'^(?:machine|chef|chevrolet|chute|champagne|brochure)$', r'tch', r'sch']),
    'tch':  dict(pos=[r'tch']),
    'ph':   dict(pos=[r'ph', r'f'], neg=[r'^(?:of)$']),
    'wh':   dict(pos=[r'^wh'], neg=[r'^(?:who|whom|whose|whole)$']),
    'ck':   dict(pos=[r'ck', r'[^aeiou]?k$'], neg=[r'nk$']),
    'ng':   dict(pos=[r'ng']),
    'nk':   dict(pos=[r'nk']),
    'qu':   dict(pos=[r'qu']),
    'ight': dict(pos=[r'igh']),
    'all':  dict(pos=[r'all$', r'^(?:talk|walk|always|already|also|although)$']),
    'old':  dict(pos=[r'old']),
    'v':    dict(pos=[r'v']),
    'aw':   dict(pos=[r'aw', r'au', r'ought', r'aught', r'^(?:orange|august|talk|walk)$'], neg=[r'^(?:aunt|laugh)$']),
    'kn':   dict(pos=[r'^kn', r'^wr']),
    'pair-rl': dict(pos=[]), 'pair-ee': dict(pos=[]), 'pair-th': dict(pos=[]), 'pair-vowel': dict(pos=[]),
}


def _norm(w):
    return re.sub(r"[^a-z]", '', w.lower())


def _read(n):
    return open(os.path.join(DOCS, n), encoding='utf-8').read()


def _map_rows():
    rows = {}
    for ln in _read('sound-to-card-map.md').splitlines():
        m = re.match(r'^\|\s*(\d+)\s*\|\s*(.+?)（(card-[a-z0-9-]+-v3\.png)）\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$', ln)
        if m:
            rows[int(m.group(1))] = dict(label=m.group(2), file=m.group(3), pat=m.group(4), ipa=m.group(5),
                                         words=[x.strip() for x in m.group(6).split('/')], hint=m.group(7))
    return rows


def _full_rows():
    rows = {}
    for ln in _read('full-set-list.md').splitlines():
        m = re.match(r'^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$', ln)
        if m:
            words = re.findall(r"(\S+) /[^/]+/[●○]", m.group(4))
            rows[int(m.group(1))] = dict(pat=m.group(2), words=words, sentence=m.group(5))
    return rows


def cards():
    mp, fs = _map_rows(), _full_rows()
    assert len(mp) == 43 and len(fs) == 43, (len(mp), len(fs))
    out = []
    for n, cid, tier in ORDER:
        r, f = mp[n], fs[n]
        assert r['file'] == 'card-%s-v3.png' % cid, (n, r['file'], cid)
        assert r['words'] == f['words'] and len(f['words']) == 6, (n, r['words'], f['words'])   # 2つの表で代表語が一致
        assert ' '.join(CHUNKS[cid]) == f['sentence'], (n, CHUNKS[cid], f['sentence'])            # まとまりをつなぐと例文
        assert 'beer' not in [w.lower() for w in f['words']], n                                   # beer は場面側(カードに入れない)
        d = DETECT[cid]
        out.append(dict(n=n, id=cid, img=r['file'], tier=tier, pat=r['pat'], ipa=r['ipa'], words=f['words'], sentence=f['sentence'],
                        chunks=CHUNKS[cid], pos=d.get('pos', []), neg=d.get('neg', []), pair=PAIR_KIND.get(cid, '')))
    return out


def payload():
    cs = cards()
    for c in cs:   # 完全一致用に、代表語を英字だけの小文字にしたもの(McDonald's → mcdonalds。three-point → threepoint と three / point)
        ex = set()
        for w in c['words']:
            ex.add(_norm(w))
            for p in re.split(r"-", w):
                if len(_norm(p)) > 1: ex.add(_norm(p))
        c['ex'] = sorted(ex)
    return cs


def pick_payload():
    """phocard.js の PCD(検出に要るものだけ)。"""
    return [dict(n=c['n'], id=c['id'], tier=c['tier'], xt=EXACT_TIER.get(c['tier']), pos=c['pos'], neg=c['neg'], ex=c['ex'], pair=c['pair']) for c in payload()]
