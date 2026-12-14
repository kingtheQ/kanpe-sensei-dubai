# -*- coding: utf-8 -*-
"""タスク136・137「ルルの声 聞き比べ(点検モード限定)」は、タスク233(2026-12-14)で外した。このテストは、外したままになっているかを見る(ブラウザ不要)。
理由: ルルの声はタスク171で決まった(voice_data.py の LULU: Ana・ピッチ −6%・速さ 1.15)のに、聞き比べの一覧の「Ana(現行)」が速さ 1.00 のままで、
本番と食い違う古いデモになっていた。BRIEF-216(=タスク233)の「チェック画面の古いデモは消す」に当たる。
(a) 生成した全ページ(点検モードのある tour/ 以下)に、聞き比べの入口・ページ・候補の一覧が無い
(b) 点検モードの元(check.js)にも無い
(c) ゲームの中のルルの声の決定値は voice_data.py の LULU のまま(Ana・−6%・1.15)
使い方: python3 tour-src/tests/test_voicecmp136.py"""
import os, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tour-src'))
bad = []
def chk(n, ok, v=''):
    print(('OK  ' if ok else 'NG  ') + n, v if v != '' else '')
    if not ok: bad.append(n)
GONE = ['ルルの声 聞き比べ', 'chkVc', 'VC_LIST', 'openVoices', 'Ana(現行)', 'Ana(速め 1.10)']
pages = sorted(glob.glob(os.path.join(ROOT, 'tour', '**', 'index.html'), recursive=True))
chk('(a) 生成ページがある', len(pages) >= 14, len(pages))
for p in pages:
    s = open(p, encoding='utf-8').read()
    hit = [w for w in GONE if w in s]
    chk('(a) %s に聞き比べが無い' % os.path.relpath(p, ROOT), not hit, hit)
src = open(os.path.join(ROOT, 'tour-src', 'check.js'), encoding='utf-8').read()
chk('(b) check.js に聞き比べが無い', not [w for w in GONE if w in src], [w for w in GONE if w in src])
import voice_data
chk('(c) ルルの声の決定値', voice_data.LULU.get('voice') == 'en-US-AnaNeural' and voice_data.LULU.get('pitch') == '-6%' and voice_data.LULU.get('rate') == 1.15, voice_data.LULU)
print('失敗', len(bad), bad)
sys.exit(1 if bad else 0)
