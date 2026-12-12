# -*- coding: utf-8 -*-
"""タスク194(Istanbul統一・友達の名前)の確認。使い方: python3 tour-src/tests/test_task194.py
 A. 搭乗まわり(スター券の出発ゲート・搭乗の場面・ゲートの看板の絵)に、行き先としての Istanbul / イスタンブール が残っていない(Nairobi になっている)
 B. 友達13人: 名前が物の名前でなく個人名/13人ぜんぶ別/札(友達になる場面・イベント)・チャット(FRD)・手紙(letters.js が FRD の名前を使う・中継の上限内)で同じ名前
 C. 作り直したページ(tour/ の13ページ)の中身も同じ(古い物の名前の札・名乗りが残っていない)
 ビルド済みのページ(tour/)を読む。先に python3 tour-src/build.py をしておくこと。マイク・実機は対象外。"""
import os, sys, re, json, subprocess, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.dirname(HERE)
ROOT = os.path.dirname(SRC)
sys.path.insert(0, SRC)
import data, fr_data as F, letter_data as L
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)

SC = dict((x['id'], x) for x in data.D)
def alltext(x):
    out = [x.get('intro', ''), x.get('who', '')]
    for p in x['pairs']:
        if isinstance(p, dict):
            out += [str(v) for v in p.values() if isinstance(v, str)]
        else:
            out += [str(v) for v in p if isinstance(v, str)]
            for v in p:
                if isinstance(v, (list, tuple)):
                    for o in v:
                        if hasattr(o, 'get') : out += [str(t) for t in o.values() if isinstance(t, str)]
    return ' '.join(out)

# ---------- A. 搭乗まわり ----------
for sid in ('hnd_gate_star', 'hnd_board_star'):
    t = alltext(SC[sid])
    chk('A %s: 行き先に Istanbul / イスタンブール が出ない' % sid, not re.search(r'Istanbul|イスタンブール', t))
    chk('A %s: 行き先は Nairobi / ナイロビ' % sid, 'Nairobi' in t and 'ナイロビ' in t)
t = alltext(SC['hnd_board_star'])
chk('A hnd_board_star: Flight to Nairobi is now boarding.', 'Flight to Nairobi is now boarding.' in t and 'ナイロビ行きの搭乗がはじまりました' in t)
t = alltext(SC['hnd_gate_star'])
chk('A hnd_gate_star: gate for Nairobi / ナイロビ行きのゲート', 'gate for Nairobi' in t.replace('*', '') and 'ナイロビ行きのゲートですか' in t)
# ow(ドーハ)の文は変えていない
chk('A ow の搭乗・ゲートは Doha のまま', 'Flight to Doha is now boarding.' in alltext(SC['hnd_board_ow']) and 'gate for Doha' in alltext(SC['hnd_gate_ow']).replace('*', ''))
# ゲートの看板の絵(スター券の背景)の文字
img = os.path.join(ROOT, 'tour/assets/art/haneda-departure-gate-v2-star.png')
if shutil.which('tesseract'):
    from PIL import Image
    im = Image.open(img).convert('RGB').crop((133, 413, 349, 517)).resize((864, 416), Image.LANCZOS)
    tmp = '/tmp/t194_sign.png'; im.save(tmp)
    txt = subprocess.run(['tesseract', tmp, '-', '--psm', '6'], capture_output=True, text=True).stdout.upper()
    chk('A ゲートの看板の絵(スター券)の行き先は NAIROBI で ISTANBUL ではない', 'NAIROBI' in txt and 'ISTANBUL' not in txt, txt.strip().replace('\n', ' | '))
else:
    print('SKIP A ゲートの看板の絵の文字読み(tesseract が無い)')
# ビルド済みの出発ゲート・搭乗の場面(tour/index.html)
main = open(os.path.join(ROOT, 'tour/index.html'), encoding='utf-8').read()
for sid in ('hnd_gate_star', 'hnd_board_star'):
    m = re.search(r'"%s": \{(.*?)\n' % sid, main)
    seg = m.group(1) if m else ''
    chk('A ビルド済み %s にも Istanbul が出ない' % sid, bool(seg) and not re.search(r'Istanbul|イスタンブール', seg))

# ---------- B. 友達の名前 ----------
OLD = ['Karak Tea', 'Lantern', 'Taverna', 'Gelato', 'Cafe', 'Pretzel', 'Busker', 'Pastel', 'Sax', 'Yoga Teacher', 'Barista', 'Hawker', 'Garland']
THING = set(w.lower() for w in OLD + ['Tea', 'Karak', 'Teacher', 'Yoga', 'Coffee', 'Tart', 'Flower', 'Lamp', 'Song', 'Bread'])
names = [f['name'] for f in F.FRIENDS]
chk('B 友達は13人', len(names) == 13, len(names))
chk('B 名前は13人ぜんぶ別', len(set(n.lower() for n in names)) == 13)
chk('B 物の名前(旧札)が名前に残っていない', not [n for n in names if n in OLD or n.lower() in THING], [n for n in names if n in OLD])
chk('B 名前は大文字で始まる1〜2語の英字(個人名の形)', all(re.fullmatch(r"[A-Z][a-z]+( [A-Z][a-z]+)?", n) for n in names), names)
chk('B 名前は中継の上限(30字)以内', all(len(n) <= 30 for n in names))
for f in F.FRIENDS:
    c, n = f['code'], f['name']
    scn = SC.get('fr_%s_meet' % c)
    chk('B %s %s: 友達になる場面の札=名前' % (c, n), scn is not None and scn['who'] == n, scn and scn['who'])
    if f['evt'] is not None:
        e = SC.get('fr_%s_event' % c)
        chk('B %s %s: イベントの札=名前' % (c, n), e is not None and e['who'] == n, e and e['who'])
cd = F.chat_data()
for f in F.FRIENDS:
    c, n = f['code'], f['name']
    chk('B %s %s: チャットの名前=名前' % (c, n), cd['f'][c]['name'] == n)
    m0 = cd['f'][c]['msgs'][0]
    chk('B %s %s: チャットの最初の吹き出しに同じ名前が入る' % (c, n), n in m0, m0)
    others = [o for o in names if o != n and re.search(r'\b%s\b' % re.escape(o), m0)]
    chk('B %s: チャットの最初の吹き出しに別の友達の名前が混ざらない' % c, not others, others)
    old = [o for o in OLD if re.search(r'\b%s\b' % re.escape(o), m0)]
    chk('B %s: チャットの最初の吹き出しに旧い物の名前が残らない' % c, not old, old)
# 手紙: 名前は FRD.f[c].name をそのまま使う(別の名前の持ち方をしない)・性格メモに旧札を名乗りとして持たない
lj = open(os.path.join(SRC, 'letters.js'), encoding='utf-8').read()
chk('B 手紙(letters.js)の差出人の名前は FRD の名前', 'friend:{name:f.name' in lj and 'FRD.f[c]' in lj)
chk('B 手紙(letters.js)の一覧の名前も FRD の名前', "(FRD.f[r.c]||{}).name" in lj or 'FRD.f[r.c]' in lj)
chk('B 手紙の友達(letter_data)は13人=FRIENDS と同じコード', sorted(L.PERSONA) == sorted(f['code'] for f in F.FRIENDS))
chk('B 手紙の性格メモに旧い札の名乗り(It is 〜 from)がない', not [c for c, p in L.PERSONA.items() if re.search(r'\b(It is|I am|This is) (%s)\b' % '|'.join(map(re.escape, OLD)), p)])

# ---------- C. 作り直したページ ----------
def frd(html):
    i = html.find('FRD=')
    if i < 0: return None
    return json.JSONDecoder().raw_decode(html[i + 4:])[0]
PG = dict(doh='doha', rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hon='honolulu', syd='sydney', sin='singapore', bkk='bangkok')
HOSTPG = dict(rvn='rovaniemi', ath='athens', rom='rome', zur='zurich', fra='frankfurt', lon='london', lis='lisbon', nyc='newyork', hon='honolulu', syd='sydney', sin='singapore', bkk='bangkok')
fd = frd(main)
chk('C tour/index.html の FRD から友達13人の名前が読める', fd is not None and len(fd['f']) == 13)
if fd:
    chk('C FRD の名前=fr_data の名前(13人)', all(fd['f'][f['code']]['name'] == f['name'] for f in F.FRIENDS))
pages = {}
for pg in sorted(set(PG.values())):
    pages[pg] = open(os.path.join(ROOT, 'tour', pg, 'index.html'), encoding='utf-8').read()
for f in F.FRIENDS:
    c, n = f['code'], f['name']
    h = pages[PG[c]]
    m = re.search(r'"fr_%s_meet": \{"who": "([^"]*)"' % c, h)
    chk('C %s: %s ページの友達になる場面の札=%s' % (c, PG[c], n), bool(m) and m.group(1) == n, m and m.group(1))
    if f['evt'] is not None:
        hp = HOSTPG[f['host']]
        m = re.search(r'"fr_%s_event": \{"who": "([^"]*)"' % c, pages[hp])
        chk('C %s: %s ページのイベントの札=%s' % (c, hp, n), bool(m) and m.group(1) == n, m and m.group(1))
for pg, h in pages.items():
    # 友達の場面(fr_)の札だけを見る。シドニーのカフェの店員(who=Barista)は友達ではなくスタッフなので対象外
    left = [o for o in OLD if re.search(r'"fr_[a-z_]+": \{"who": "%s"' % re.escape(o), h) or re.search(r'It is %s from' % re.escape(o), h) or re.search(r'from %s in' % re.escape(o), h)]
    chk('C %s: 物の名前の札・名乗りが残っていない' % pg, not left, left)
print()
print('NG %d件' % len(bad) if bad else '全部OK')
sys.exit(1 if bad else 0)
