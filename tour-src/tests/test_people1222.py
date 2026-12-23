# -*- coding: utf-8 -*-
"""再訪・出来事の場面に人がいることの恒常テスト(キング 2026-12-22夜「開いている場所にもう一度行くと誰もいない。姿のない声だけの場面を作らない」)。
  原因だったこと: 知らない人・友達の出来事(enc1220.js)は、行こうとした場所の場面の絵を写して話し相手だけ差しかえる(chat.js の frArt)。
    写した場面が「窓口の係官」(入国審査・出国審査)だと、相手の立つ場所が無く、描く途中で例外 → 描画のくり返しごと止まり、キング・ルル・相手が出ない。
    しかも止まったままなので、そのあと入った場所も全部「背景だけ」になっていた(ページを開き直すまで)。
  S ソース(ブラウザ不要): 例外の保険(art.js の __ARTERR)・相手の立つ場所の補い(chat.js)・立つ場所が無い場面での guard。
  B 実ブラウザ(全14ページ・地図の場所ぜんぶ): 知らない人の声かけ(ENC.stranger)と友達とばったり(ENC.friend)を、行き先ごとに起こして、
    #sceneA に キング・ルル・話し相手の絵が描かれること / 例外が出ないこと / 描画が止まらないこと。
    道具は tests/audit1222b/people_audit.py(再訪の会話・いつもの場面の2回目も同じ道具でしらべられる: --kinds first,re)。
  実行: python3 -I -B tour-src/tests/test_people1222.py [ページ名 ...](先に python3 tour-src/build.py)"""
import os, sys, re
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'NG   ') + m + ('' if c or info == '' else '  ' + str(info)[:700]))
    if not c: fails.append(m)
def rd(p): return open(p, encoding='utf-8').read()

art, chat = rd(os.path.join(SRC, 'art.js')), rd(os.path.join(SRC, 'chat.js'))
ok('window.__ARTERR={n:0' in art and 'var f0=ARTframe;ARTframe=function' in art, 'S1 絵の例外が出ても描画のくり返しを止めない(art.js の保険・__ARTERR に数える)')
ok('if(spr&&cf.npc&&cf.npc.clip)' in art and 'else if(spr&&cf.npc){' in art and not re.search(r'[|&(]cf\.npc\.clip\|\|', art.replace('cf.npc&&cf.npc.clip', '')), 'S2 相手の立つ場所(npc)が無い場面でも、描くところで例外にならない')
ok('if(c.booths)c.booths.forEach' in chat and "if(!c.npc||c.npc.x==null||c.npc.clip)" in chat, 'S3 出来事の場面: 窓口の場面でも、話し相手はふたりの横に全身で立つ(chat.js frArt)')
pages = ['tour/index.html'] + ['tour/%s/index.html' % p for p in ('doha', 'rovaniemi', 'athens', 'rome', 'zurich', 'frankfurt', 'london', 'lisbon', 'newyork', 'honolulu', 'sydney', 'singapore', 'bangkok')]
miss = [p for p in pages if 'window.__ARTERR={n:0' not in rd(os.path.join(ROOT, p)) or 'if(c.booths)c.booths.forEach' not in rd(os.path.join(ROOT, p))]
ok(not miss, 'S4 全14ページに入っている(build.py で作り直し済み)', miss)

sys.path.insert(0, os.path.join(HERE, 'audit1222b'))
import people_audit as PA
R = PA.main(None, ['--fast', '--kinds', 'enc,fr'] + sys.argv[1:])
def K(o): return any('king' in n for n in o.get('figs', []))
def L(o): return any('lulu' in n for n in o.get('figs', []))
def N(o): return (bool(o.get('png')) and o['png'] in o.get('figs', [])) or (bool(o.get('wk')) and any(('wk_%s-' % o['wk']) in n for n in o.get('figs', [])))   # 2026-12-23: 知らない人は歩き4コマの絵で描かれる(walkin1222)
enc = dict((k, o) for k, o in R.items() if ':enc:' in k); fr = dict((k, o) for k, o in R.items() if ':fr:' in k)
npages = len(set(k.split(':')[0] for k in R))
ok(len(enc) >= 10 * npages and npages == (len(sys.argv) - 1 or 14), 'B0 しらべた数: %d ページ・知らない人 %d 場所・友達 %d 場所' % (npages, len(enc), len(fr)))
for nm, D in (('知らない人の声かけ', enc), ('友達とばったり', fr)):
    bad = sorted(k for k, o in D.items() if o.get('err') or o.get('errs') or o.get('arterr') or not o.get('alive'))
    ok(not bad, 'B1 %s: 例外が出ない・描画が止まらない(%d 場所)' % (nm, len(D)), [(k, D[k].get('errs') or D[k].get('err') or D[k].get('artlast')) for k in bad][:6])
    st = sorted(k for k, o in D.items() if not (o.get('start') or {}).get('ok') or not str(o.get('vid') or '').startswith('enc_'))
    ok(not st, 'B2 %s: どの場所でも場面が始まる' % nm, st[:8])
    nk = sorted(k for k, o in D.items() if not K(o)); nl = sorted(k for k, o in D.items() if not L(o)); nn = sorted(k for k, o in D.items() if not N(o))
    ok(not nk, 'B3 %s: キングが画面にいる' % nm, nk[:10])
    ok(not nl, 'B4 %s: ルルが画面にいる' % nm, nl[:10])
    ok(not nn, 'B5 %s: 話し相手が画面にいる(姿のない声だけにしない)' % nm, nn[:10])
print('\n%d NG' % len(fails) if fails else '\nALL OK')
sys.exit(1 if fails else 0)
