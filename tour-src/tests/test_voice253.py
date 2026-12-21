# -*- coding: utf-8 -*-
"""タスク253(恒常テスト・ブラウザ不要): 英語の台詞を読む声は全員 en-*(英語の声)だけ。
  キングの指摘 2026-12-16: ウェールズ出身の先生 Nia の声が英語に聞こえない(teacher_data.py で cy-GB-NiaNeural=ウェールズ語の声に英語の文を読ませていた。Aled も同じ)。
  直し: Nia=en-GB-HollieNeural・Aled=en-GB-ElliotNeural(出身はウェールズのまま。ほかの先生と声が重ならない)。
  このテスト:
   1) tour-src の .py/.js と、できあがった全ページ(tour/**/index.html)に出てくる声名を全部集め、en-* 以外があれば落ちる。
      例外は日本語の台詞専用の ja-JP-NanamiNeural・ja-JP-KeitaNeural だけ(羽田・チケット窓口・説明の日本語。ja223.py/azvoice.js/narr220.js と、ページの "ja":{...} の表)。
   2) 先生30人の声は en-* で、重ならない。Nia・Aled は en-GB で出身 Wales。
  実行: python3 -I -B tour-src/tests/test_voice253.py(先に python3 tour-src/build.py)"""
import glob, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
fails = []; n = [0]
def ok(m, c, info=''):
    n[0] += 1; print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:600]))
    if not c: fails.append(m)
VOICE = re.compile(r'\b[a-z]{2,3}-[A-Z]{2}-[A-Za-z]+Neural\b')
JA = {'ja-JP-NanamiNeural', 'ja-JP-KeitaNeural', 'ja-JP-AoiNeural', 'ja-JP-ShioriNeural', 'ja-JP-DaichiNeural'}   # 2026-12-22(キング判定): Shiori・Daichi = 普通のスタッフの日本語   # 2026-12-21: Aoi = ルルの日本語(羽田より前の案内だけ)とタイトルの説明
JA_SRC = {'ja223.py', 'azvoice.js', 'narr220.js'}
# 2026-12-20(キング「韓国人は普通の韓国人の英語の声」): 知らない人の旅行者のうち、Azure に国の英語の声がない国は、その国の多言語の声に英語を読ませる
# (azvoice.js が <lang xml:lang="en-US"> で包む=英語しか話さない)。例外はこの声だけ・enc1220_data.py の表と、ページの声の表(AZV_MAP.ml の印つき)だけ
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import enc1220_data as _E
ML = set(v for (v, ml) in _E.voices().values() if ml)
ML_SRC = {'enc1220_data.py'}
bad_src = []
for f in sorted(glob.glob(os.path.join(ROOT, 'tour-src', '*.py')) + glob.glob(os.path.join(ROOT, 'tour-src', '*.js'))):
    s = open(f, encoding='utf-8').read(); b = os.path.basename(f)
    for m in VOICE.finditer(s):
        v = m.group(0)
        if v.startswith('en-'): continue
        if v in JA and b in JA_SRC: continue
        if v in ML and b in ML_SRC: continue
        bad_src.append((b, v))
ok('1a tour-src の声名は en-* だけ(日本語の台詞の ja-JP は ja223/azvoice/narr220 だけ)', not bad_src, bad_src[:10])
pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
bad_pg = []; allv = set(); used = 0
for f in pages:
    s = open(f, encoding='utf-8').read(); rel = os.path.relpath(f, ROOT)
    for m in VOICE.finditer(s):
        v = m.group(0); allv.add(v); used += 1
        if v.startswith('en-'): continue
        ctx = s[max(0, m.start() - 40):m.start()]
        if v in JA and ('"ja":{' in ctx or '"ca":{' in ctx or '"m":"' in ctx[-6:] or '"lu":{"v":"' in ctx or 'NanamiNeural' in ctx or '声で読む' in s[max(0, m.start() - 300):m.start()]): continue
        if v in ML and '"ml":{' in s and v.endswith('MultilingualNeural'): continue   # 2026-12-20: 知らない人の多言語の声(英語として読む)
        bad_pg.append((rel, v))
ok('1b できあがった全ページ(%d)の声名(%d か所・%d 種類)は en-* だけ(日本語の台詞の表 "ja" を除く)' % (len(pages), used, len(allv)), pages and not bad_pg, bad_pg[:10])
ok('1c ウェールズ語の声(cy-GB)がどこにも無い', not [v for v in allv if v.startswith('cy-')])
ok('1d 2026-12-20 en-* 以外の多言語の声は、知らない人の声(英語として読む)だけ', all(v.startswith('en-') or v in JA or v in ML for v in allv), sorted(v for v in allv if not (v.startswith('en-') or v in JA or v in ML)))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
import teacher_data as TD
T = TD.TEACHERS
ok('2a 先生30人の声は en-*', len(T) == 30 and all(t['voice'].startswith('en-') for t in T), [t['voice'] for t in T if not t['voice'].startswith('en-')])
ok('2b 先生どうしで声が重ならない', len({t['voice'] for t in T}) == 30)
W = {t['name']: t for t in T if t['name'] in ('Nia', 'Aled')}
ok('2c Nia=en-GB-HollieNeural・Aled=en-GB-ElliotNeural(出身はウェールズのまま)', W.get('Nia', {}).get('voice') == 'en-GB-HollieNeural' and W.get('Aled', {}).get('voice') == 'en-GB-ElliotNeural'
   and all(t['origin'] == 'Wales' for t in W.values()), {k: (v.get('voice'), v.get('origin')) for k, v in W.items()})
ok('2d teacher_data.check() に問題なし', not TD.check(), TD.check()[:5])
print('\n%d 項目中 %d OK' % (n[0], n[0] - len(fails)))
sys.exit(1 if fails else 0)
