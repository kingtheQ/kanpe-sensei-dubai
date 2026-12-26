# -*- coding: utf-8 -*-
"""タスク225(恒常テスト・ブラウザ不要): 羽田の場面は、日本の空港のスタッフと羽田の背景にそろえる。
  キングの指示 2026-12-14:「羽田の場面は日本の空港のスタッフと背景にそろえる。他の都市の絵やスタッフが混ざっていないか確認。
  背景に他の都市のスタッフが焼き込まれていれば描き直し、スタッフは日本の空港スタッフの別素材に。無ければ足りない素材の一覧を報告」
  「羽田の出発ゲートでゲートスタッフが見えない。スタッフを表示する」
    A 背景: 羽田の場面の背景は決めた絵(人が焼き込まれていないと目で確かめた版。ハッシュで固定)。保安検査・出国審査は日本語が上の看板に描き直した v2 で、
      v1 とちがうのは看板の枠の中だけ(人は足していない)。2×2 のドット。古い v1 は羽田の場面で使わない
    B スタッフ: 羽田の場面に出る人の絵は、ルル・キング・日本人スタッフ(5枚)・例外(機内の客室乗務員・賢者)だけ。
      ほかの都市の係官・旅行者の絵(o2-front-officer-blue・hexit-officer・a-back-*・tk-clerk・tk-clerk-star)は出ない。
      日本人スタッフの絵はほかの都市の場面に出ない。色をかえた3枚は、元の絵と制服の色のほかは同じ(形・顔は同じ)
    C ゲート: 羽田の出発ゲート(Qatar・Turkish)に係員が全身で出る。話し相手ごとに絵があり、性別が声と一致。
      ゲートの会話・搭乗の会話の話し相手は全員、絵が出る(落とし物の持ち主 hnd_return は係員でないので出さない)。キングより奥・キングより大きくない
    D 声と登録: チェックイン・保安検査・出国審査の係員の登録が、出る絵と一致し、性別が声と同じ(2026-12-22 に保安検査・出国審査の絵を設置)
    E 足りない絵の一覧が docs/pm/deliverables/art-fix-list-v1.md にある(保安検査・出国審査・並ぶ旅行者)
  画面の見え方(ブラウザ・実機)は確かめていない(未確認)。実行: python3 -I -B tour-src/tests/test_haneda225.py(先に python3 tour-src/build.py)"""
import hashlib, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
from PIL import Image
import speaker_gender as SG
import haneda_data as HD
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)
ART_DIR = os.path.join(ROOT, 'tour', 'assets', 'art'); NPC = os.path.join(ART_DIR, 'npc')
SRC = open(os.path.join(ROOT, 'tour-src', 'art.js'), encoding='utf-8').read()
ART = json.loads(subprocess.run(['node', os.path.join(HERE, 'art225_harness.js'), os.path.join(ROOT, 'tour-src', 'art.js')], capture_output=True, text=True, check=True).stdout)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]

# 羽田の場面(本編の artIdFor が hnd_ の場面・チケット売り場・世界一周の窓口・賢者の広間・機内の席に結ぶ ART)と、その背景(人が焼き込まれていないと目で確かめた版)
# 2026-12-26: hgate_ow・hgate_st は、機体の社名と尾翼のマークを消した版(art/logofix1226.py)。人の焼き込みは前と同じく無い
HANEDA = {
    'ticket': ('ticket-office-bg-clean-noroute.png', 'd214dd2258ae0dc7'), 'deskrtw': ('ticket-place-v1.png', '9111cdf775143744'),
    'sage': ('sage-hall-bg-v2.png', '8d3db60b3802b2a9'),
    'hcheckin_ow': ('haneda-checkin-qatar-v1.png', 'b4588603eb2723ff'), 'hcheckin_st': ('haneda-turkish-checkin-v1.png', 'bd54f99c54afc79a'),
    'hsec': ('haneda-security-v2.png', 'a137382076dabe94'), 'hexit': ('haneda-exit-immigration-v2.png', '7ba86415822de7e8'),
    'hgate_ow': ('haneda-departure-gate-v2-ow.png', '5c1fbef3ab05cb22'), 'hgate_st': ('haneda-departure-gate-v2-star.png', '9541cb78ce72bc25'),
    'hcabin_ow': ('haneda-cabin-qatar-pax-v1.png', '76e6151c408a0bf9'), 'hcabin_st': ('haneda-cabin-turkish-pax-v1.png', 'b12f245f338fd467'),
}
HERO = {'hall-lulu-back', 'hall-king-back', 'tk-lulu-back', 'tk-king-back', 'hexit-suitcase'}
JP_STAFF = {'n139h114-desk_star': None, 'n139h114-desk_ow': None,
            'hgate-staff-ow-f': ('n139h114-desk_star', (133, 44, 64)), 'hgate-staff-st-m': ('n139h114-desk_ow', (189, 46, 48)),
            'tk-desk-rtw-f': ('n139h114-desk_star', (20, 63, 176)),
            'n262h133-hnd_security': None, 'n262h118-hnd_immig': None}   # 2026-12-22: 保安検査・出国審査の日本の空港スタッフ
EXEMPT = {'ca-front-274': '機内の客室乗務員(空港の人でなく航空会社の人)', 'hall-sage': '賢者(このゲームの人物)'}
OLD = ['o2-front-officer-blue', 'hexit-officer', 'a-back-backpacker', 'a-back-dashiki', 'tk-clerk', 'tk-clerk-star']
NAMES = set(f[:-4] for f in os.listdir(NPC) if f.endswith('.png'))
def sprites(o, s=None):
    s = set() if s is None else s
    if isinstance(o, dict): [sprites(v, s) for v in o.values()]
    elif isinstance(o, list): [sprites(v, s) for v in o]
    elif isinstance(o, str) and o in NAMES: s.add(o)
    return s

# ---- A 背景 ----
for k, (bg, h) in HANEDA.items():
    ok(ART.get(k, {}).get('bg') == bg, 'A %s の背景は %s' % (k, bg), ART.get(k, {}).get('bg'))
    p = os.path.join(ART_DIR, bg); ok(os.path.exists(p) and sha(p) == h, 'A %s は人の焼き込みがないと確かめた版(ハッシュ %s)' % (bg, h), os.path.exists(p) and sha(p))
used_bg = {ART[k].get('bg') for k in HANEDA}
ok('haneda-security-v1.png' not in used_bg and 'haneda-exit-immigration-v1.png' not in used_bg, 'A 英語だけの看板の古い背景(v1)は羽田の場面で使わない')
BOX = {'haneda-security-v2.png': ('haneda-security-v1.png', (480, 150, 1058, 248)), 'haneda-exit-immigration-v2.png': ('haneda-exit-immigration-v1.png', (448, 172, 1090, 256))}
for v2, (v1, (x0, y0, x1, y1)) in BOX.items():
    a = Image.open(os.path.join(ART_DIR, v2)).convert('RGB'); b = Image.open(os.path.join(ART_DIR, v1)).convert('RGB')
    ok(a.size == b.size == (1536, 960), 'A %s は 1536×960' % v2)
    pa, pb = a.load(), b.load()
    out = sum(1 for y in range(0, 960, 2) for x in range(0, 1536, 2) if not (x0 <= x < x1 and y0 <= y < y1) and pa[x, y] != pb[x, y])
    ok(out == 0, 'A %s が v1 とちがうのは看板の枠の中だけ(人は足していない)' % v2, out)
    inside = sum(1 for y in range(y0, y1, 2) for x in range(x0, x1, 2) if pa[x, y] != pb[x, y])
    ok(inside > 1500, 'A %s の看板は描き直してある(枠の中で %d ドットがちがう)' % (v2, inside), inside)
    half = a.resize((768, 480), Image.NEAREST)
    ok(half.resize((1536, 960), Image.NEAREST).tobytes() == a.tobytes(), 'A %s は 2×2 のドット(ほかの背景と同じ粗さ)' % v2)
ok("'保安検査場', 'Security Checkpoint'" in open(os.path.join(ROOT, 'tour-src/art/prep_haneda225.py'), encoding='utf-8').read(), 'A 看板の文字は日本語が上(保安検査場 / Security Checkpoint・出国審査 / Departure Immigration)')

# ---- B スタッフ ----
for k in HANEDA:
    s = sprites(ART[k]); bad = sorted(s - HERO - set(JP_STAFF) - set(EXEMPT))
    ok(not bad, 'B %s に出る人は ルル・キング・日本人スタッフ・例外だけ' % k, bad)
    old = sorted(s & set(OLD)); ok(not old, 'B %s に ほかの都市の係官・旅行者の絵が出ない' % k, old)
for k, v in ART.items():
    if k in HANEDA: continue
    hit = sorted(sprites(v) & set(JP_STAFF)); ok(not hit, 'B 日本人スタッフの絵は ほかの都市の場面(%s)に出ない' % k, hit) if hit else None
outside = [n for n in JP_STAFF if JP_STAFF[n] and SRC.count("'%s'" % n) != sum(json.dumps(ART[k], ensure_ascii=False).count('"%s"' % n) for k in HANEDA)]
ok(not outside, 'B 色をかえた日本人スタッフの絵は、羽田の場面の表のほかで使っていない', outside)
for n, src in JP_STAFF.items():
    ok(n in SG.SPRITE_GENDER, 'B %s は絵ごとの性別表にある' % n)
    if not src: continue
    a = Image.open(os.path.join(NPC, n + '.png')).convert('RGBA'); b = Image.open(os.path.join(NPC, src[0] + '.png')).convert('RGBA')
    ok(a.size == b.size, 'B %s は %s と同じ大きさ' % (n, src[0]), (a.size, b.size))
    pa, pb = a.load(), b.load(); same = diff = 0; alpha = True
    for y in range(a.height):
        for x in range(a.width):
            if pa[x, y][3] != pb[x, y][3]: alpha = False
            if pa[x, y] == pb[x, y]: same += 1
            else: diff += 1
    ok(alpha, 'B %s は %s と形(すき通るところ)が同じ' % (n, src[0]))
    ok(1000 < diff < a.width * a.height * .35, 'B %s は制服の色だけ %s とちがう(%d 画素)' % (n, src[0], diff), diff)
    ok(SG.SPRITE_GENDER[n][0] == SG.SPRITE_GENDER[src[0]][0], 'B %s の性別は元の絵と同じ' % n)

# ---- C ゲート ----
for k in ('hgate_ow', 'hgate_st'):
    st = ART[k]['hall'].get('staff') or {}
    ok(bool(st.get('sp')) and set(st['sp']) >= {'gate_agent', 'gate_agent2'}, 'C %s に係員(gate_agent・gate_agent2 の絵)が出る' % k, st)
    ok('hnd_return' in (st.get('skip') or []), 'C %s: 落とし物の持ち主(hnd_return)の場面では係員を出さない' % k)
    for sp, n in (st.get('sp') or {}).items():
        ok(n in JP_STAFF, 'C %s の %s は日本人スタッフの絵(%s)' % (k, sp, n))
        g = SG.gender_of('hnd:' + sp)
        ok(g and SG.SPRITE_GENDER.get(n, ('?',))[0] == g[0], 'C %s の %s: 絵の性別が声の性別と同じ' % (k, sp), (n, g))
        im = Image.open(os.path.join(NPC, n + '.png')); king = Image.open(os.path.join(NPC, ART[k]['hall']['king']['n'] + '.png'))
        ok(st['by'] < ART[k]['hall']['king']['by'] and im.height * st['z'] <= king.height * 1.1, 'C %s の %s はキングより奥・キングより大きくない(高さ %d / キング %d)' % (k, sp, im.height * st['z'], king.height))
GBG = {'hgateOW': 'hgate_ow', 'hgateST': 'hgate_st'}
gd = [d for d in HD.D if d['bg'] in GBG] if hasattr(HD, 'D') else []
if not gd:
    import data as DATA
    gd = [d for d in DATA.D if d['id'].startswith('hnd_') and d['bg'] in GBG]
ok(len(gd) >= 5, 'C 羽田のゲートの背景の会話が見つかる(%d)' % len(gd), [d['id'] for d in gd])
miss = [(d['id'], d['sp']) for d in gd if d['id'] != 'hnd_return' and d['sp'] not in ART[GBG[d['bg']]]['hall']['staff']['sp']]
ok(not miss, 'C ゲート・搭乗の会話の話し相手は全員、係員の絵が出る', miss)
ok('function artGateStaff(' in SRC and 'artGateStaff(H.staff,exi,S)' in SRC and 'if(cf.hall&&cf.hall.staff)' in SRC, 'C 描く口(artGateStaff)と、絵を読む一覧(artExtra)に係員が入っている')
page = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
ok('function artGateStaff(' in page and "'hgate-staff-ow-f'" in page and "'haneda-security-v2.png'" in page, 'C 生成ページ(本編)に入っている(ビルド済み)')

# ---- D 声と登録 ----
for sp, k in (('qr_checkin', 'hcheckin_ow'), ('tk_checkin', 'hcheckin_st')):
    n = ART[k]['dep']['npcS'][sp]['n']
    ok(SG.SPEAKER_ART.get('hnd:' + sp) == n and n in JP_STAFF, 'D %s の登録と出る絵が同じ日本人スタッフ(%s)' % (sp, n), SG.SPEAKER_ART.get('hnd:' + sp))
    ok(SG.SPRITE_GENDER[n][0] == SG.gender_of('hnd:' + sp)[0], 'D %s の絵の性別が声と同じ' % sp)
for sp, k, n in (('sec_n1', 'hsec', 'n262h133-hnd_security'), ('officer', 'hexit', 'n262h118-hnd_immig')):
    shown = ART['hsec']['dep']['npcS'][sp]['n'] if k == 'hsec' else ART['hexit']['booths'][0]['n']
    ok(shown == n and SG.SPEAKER_ART.get('hnd:' + sp) == n, 'D %s に日本の空港スタッフの絵が出て、登録と同じ' % k, (shown, SG.SPEAKER_ART.get('hnd:' + sp)))
    ok(SG.SPRITE_GENDER[n][0] == SG.gender_of('hnd:' + sp)[0], 'D %s の絵の性別が声と同じ' % sp)
ok('people' not in ART['hsec']['dep'] and 'people' not in ART['hexit'], 'D 保安検査・出国審査に並ぶ人(ほかの都市の旅行者)は出ない')
ok(ART['ticket']['tk']['by'].get('desk_rtw') == 'tk-desk-rtw-f' and ART['ticket']['tk']['clerk']['n'] in JP_STAFF and ART['ticket']['tk']['clerkS']['n'] in JP_STAFF, 'D チケット売り場の係員は全員 日本人スタッフ(世界一周の窓口も)')

# ---- E 足りない絵の一覧 ----
fx = open(os.path.join(ROOT, 'docs', 'pm', 'deliverables', 'art-fix-list-v1.md'), encoding='utf-8').read()
ok('タスク225' in fx and '保安検査' in fx and '出国審査' in fx and '旅行者' in fx, 'E 足りない日本の空港スタッフの絵の一覧が art-fix-list-v1.md にある')

print('NG: %d' % len(fails) if fails else 'ALL OK')
sys.exit(1 if fails else 0)
