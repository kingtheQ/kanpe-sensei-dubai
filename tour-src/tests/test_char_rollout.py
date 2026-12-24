# -*- coding: utf-8 -*-
"""2026-12-23(キング「会話の厚みを残りの都市へ横展開」): 人物メモから相手の台詞を書き直しても、変えてはいけないものが変わっていないか。ブラウザ不要。
基準は書き直す前の main(fixtures/char_rollout_base.json。tools/char_rollout.py --snapshot で作った。書き直したあとも変えない)。
  (1) 13都市の範囲の場面が全部ある(本編・増量の差替と寄り道・空港の寄り道・都市の出来事)
  (2) キングの台詞(カンペ・選択肢・現地カードの返事)は1文字も変わっていない
  (3) 場面の単語5語は同じで、台詞の中に残っている(前から台詞に無かった語は基準の words_missing のとおり)
  (4) 番の数・カードの番・選択肢の鍵・現地カード・話者(声)・札は変わっていない
  (5) 書き直しが終わった都市(fixtures/char_rollout_done.json): 相手の最初の一言の語数は前の+5%まで / 硬い相づち・同じ言い回しは前より増えない /
      短縮形の割合は前より下がらない / アテネとローマの感嘆符は前の6割以下
使い方: python3 -I -B tour-src/tests/test_char_rollout.py(先にページを作り直しておく)"""
import os, sys, json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(SRC, 'tools'))
import char_rollout as C
bad = []
def chk(name, ok, detail=''):
    print(('OK  ' if ok else 'NG  ') + name + ((' ' + str(detail)[:600]) if detail and not ok else ''))
    if not ok: bad.append(name)

# 2026-12-24(キング task-5「成長・選択肢の点検と増量」): 気持ち・行動の選択を足した場面(grow1224_data.py)は、その番にカードが増える。
#   基準は変えない。そのかわり、足した場面では「前からあるキングの台詞・選択肢の鍵は全部そのまま残り、増えたのは足したカードの文だけ」を見る。
sys.path.insert(0, SRC)
import grow1222_data as _GR, grow1224_data as _G4
_GROW = _G4.build(_GR.O)
def _subseq(a, b):
    """a が b の中に順番どおり全部ある"""
    it = iter(b); return all(any(x == y for y in it) for x in a)
def king_same(v, now, base):
    if now == base: return True
    if v not in _GROW: return False
    added = [o['y'] for o in _GROW[v][1] if 'y' in o]
    extra = list(now)
    for x in base:
        if x not in extra: return False
        extra.remove(x)
    return _subseq(base, now) and sorted(extra) == sorted(added)
def shape_same(v, now, base):
    if now == base: return True
    if v not in _GROW or len(now) != len(base): return False
    li = 2 * _GROW[v][0] + 1   # 気持ち・行動の選択の番(キングの行)
    for i, (a, b) in enumerate(zip(now, base)):
        if a == b: continue
        if i != li: return False
        ka, kb = a.split(':'), b.split(':')
        if ka[0] != kb[0].replace('C', '') or not _subseq(kb[1:], ka[1:]): return False   # 単語カードをやめて文字の選択に・前からの鍵は順番どおり残る
        if sorted(set(ka[1:]) - set(kb[1:])) != sorted(o['k'] for o in _GROW[v][1] if 'y' in o and o['k'] not in kb[1:]): return False
    return True

BASE = json.load(open(C.BASE, encoding='utf-8'))
DONE = json.load(open(os.path.join(HERE, 'fixtures', 'char_rollout_done.json'), encoding='utf-8'))
D = C.load_pages()
chk('基準は13都市', sorted(BASE['cities']) == sorted(C.CITIES), sorted(BASE['cities']))
for c in C.CITIES:
    vids = BASE['cities'][c]['scenes']; nm = C.NAME[c]
    miss = [v for v in vids if v not in D]
    chk('(1) %s: 範囲の %d 場面が全部ある' % (nm, len(vids)), not miss, miss)
    vids = [v for v in vids if v in D]
    kd = [v for v in vids if not king_same(v, C.king_texts(D[v]), BASE['scenes'][v]['king'])]
    chk('(2) %s: キングの台詞は変わっていない' % nm, not kd, [(v, [a for a, b in zip(C.king_texts(D[v]), BASE['scenes'][v]['king']) if a != b][:2]) for v in kd[:4]])
    wd = [v for v in vids if [C.norm(w[0] if isinstance(w, list) else w.get('w', '')) for w in D[v].get('words', [])] != BASE['scenes'][v]['words']]
    chk('(3a) %s: 場面の単語5語は同じ' % nm, not wd, wd[:6])
    wm = [(v, [w for w in C.words_missing(D[v]) if w not in BASE['scenes'][v]['words_missing']]) for v in vids]
    wm = [x for x in wm if x[1]]
    chk('(3b) %s: 場面の単語は台詞の中に残っている' % nm, not wm, wm[:6])
    sh = [v for v in vids if not shape_same(v, C.shape(D[v]), BASE['scenes'][v]['shape'])]
    chk('(4a) %s: 番の数・カードの番・選択肢・現地カードは同じ' % nm, not sh, sh[:6])
    sp = [v for v in vids if (D[v].get('sp'), D[v].get('who')) != (BASE['scenes'][v]['sp'], BASE['scenes'][v]['who'])]
    chk('(4b) %s: 話者(声)と札は同じ' % nm, not sp, [(v, D[v].get('sp'), BASE['scenes'][v]['sp']) for v in sp[:6]])
    if c in DONE['cities']:
        b = BASE['cities'][c]['metrics']; a = C.metrics(D, vids)
        chk('(5a) %s: 相手の最初の一言の語数は前の+5%%まで(%d → %d)' % (nm, b['語数(最初の一言)'], a['語数(最初の一言)']), a['語数(最初の一言)'] <= b['語数(最初の一言)'] * 1.05)
        chk('(5b) %s: 硬い相づちは前より増えない(%d → %d)' % (nm, b['硬い相づち'], a['硬い相づち']), a['硬い相づち'] <= b['硬い相づち'])
        rp = [k for k in C.REPEAT if a[k] > b[k]]
        chk('(5c) %s: Welcome to / Good choice / Wonderful / Perfect は前より増えない' % nm, not rp, [(k, b[k], a[k]) for k in rp])
        chk('(5d) %s: 短縮形の割合は前より下がらない(%s%% → %s%%)' % (nm, b['短縮形の割合%'], a['短縮形の割合%']), a['短縮形の割合%'] >= b['短縮形の割合%'])
        if c in ('ath', 'rom'):
            chk('(5e) %s: 感嘆符は前の6割以下(%d → %d)' % (nm, b['感嘆符'], a['感嘆符']), a['感嘆符'] <= b['感嘆符'] * 0.6)
chk('書き直しが終わった都市の報告がある', all(os.path.exists(os.path.join(os.path.dirname(SRC), x['report'])) for x in DONE['cities'].values()), DONE['cities'])
print('NG %d' % len(bad) if bad else 'ALL OK')
sys.exit(1 if bad else 0)
