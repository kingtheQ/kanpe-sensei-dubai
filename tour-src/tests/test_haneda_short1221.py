# -*- coding: utf-8 -*-
"""恒常テスト(ブラウザ不要): 羽田の短縮 候補1〜4(2026-12-21 キング決定)が入っていること。候補5(誓い9文→5文)はやらない。
(1) ルートの数え方は2往復。地図の線(route=16)と泊まる町の数え上げ(stp=15)、MOVES n/16・STOPS n/15 の表示は残る。前の3往復は win_route_v223
(2) 値段の往復(win_price_<券>)は流れから外し、券の中身の確認(win_rb_<券>)の1つ目で値段を言う。燃油と税金が別なのはルルの合いの手で残す
(3) オープニングの語りは3行。移した2行は誓いの前(win_decl の1つ目の合いの手)、「言えないときは、ルルが助けてくれます。」は初めてつまずいたときに1回だけ
(4) 羽田の4場面(保安検査・出国審査・出発ゲート・搭乗)は4往復。チェックインは5往復のまま(10日〜1年の決まり)。キングが話す番は25→21
(5) 誓いは9文のまま(候補5はやらない)
使い方: python3 tour-src/tests/test_haneda_short1221.py"""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'tour-src'); sys.path.insert(0, SRC)
sys.dont_write_bytecode = True
import window_data as WD, haneda_data as HD, ja223
bad = []
def chk(name, ok, val=''):
    print(('OK  ' if ok else 'NG  ') + name, val if val != '' else '')
    if not ok: bad.append(name)
D = []; WD.add(D); HD.add(D); S = {d['id']: d for d in D}
wr = S['win_route']['pairs']
chk('(1) win_route は2往復', len(wr) == 2, len(wr))
chk('(1) 地図の線は16区間まで・泊まる町は15まで数える', wr[0].get('route') == 16 and wr[1].get('stp') == 15, [t.get('route') for t in wr] + [t.get('stp') for t in wr])
chk('(1) 前の3往復は win_route_v223 に残る', len(S['win_route_v223']['pairs']) == 3)
art = open(os.path.join(SRC, 'art.js'), encoding='utf-8').read()
chk('(1) 上限の数字の表示(MOVES n/16・STOPS n/15)は残る', "plaque(350,'MOVES',mv,16)" in art and "plaque(850,'STOPS',S.stp,15)" in art)
wj = open(os.path.join(SRC, 'window.js'), encoding='utf-8').read()
chk('(2) 値段の往復は通常の流れから外した(winSkip。チェックモードの段ボタンでは見られる)', "if(k==='win_price')return !window.__CHK" in wj)
for key in ('star', 'ow5', 'ow4'):
    words, num, cont = WD.PRICE[key]; rb = S['win_rb_' + key]['pairs']
    chk('(2) win_rb_%s の1つ目で値段を言う(%s円)・燃油と税金は合いの手' % (key, ja223.man_jp(num)),
        len(rb) == 2 and ja223.man_jp(num) + '円' in rb[0]['njp'] and '燃油と税金は別' in rb[0].get('lu', '') and words in rb[0]['n'], rb[0].get('njp'))
    chk('(2) 値段だけの往復のデータ(win_price_%s)は残す' % key, 'win_price_' + key in S)
wd = open(os.path.join(ROOT, 'world', 'index.html'), encoding='utf-8').read()
L = re.findall(r"'([^']*)'", re.search(r'var OPENING_LINES=\[(.*?)\];', wd, re.S).group(1))
chk('(3) オープニングの語りは3行', L == ['ようこそ、空港えいご物語へ！', 'あなたはキング。相棒のルルと、世界一周の旅に出ます。', '楽しんで、いってらっしゃい！'], L)
d0 = S['win_decl']['pairs'][0]
chk('(3) 「キングの使命…」「意味がわからなくても…」は誓いの前に文字だけで出す', 'キングの使命は、聞こえた英語をひたすら声に出すこと。' in d0.get('lu', '') and '意味がわからなくても大丈夫' in d0.get('lu', ''), d0.get('lu'))
tour = open(os.path.join(ROOT, 'tour', 'index.html'), encoding='utf-8').read()
chk('(3) 初めてつまずいたときに1回だけ「言えないときは、ルルが助けてくれます。」(onFail から・セーブに印)',
    "G.tries++;try{stumble1221()}catch(e){}" in tour and "'言えないときは、ルルが助けてくれます。'" in tour and 'save.st1221=1' in tour)
n = {v: len(S[v]['pairs']) for v in ['hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star', 'hnd_checkin_ow', 'hnd_gate_ow', 'hnd_board_ow']}
chk('(4) 羽田の4場面は4往復・チェックインは5往復', n == {'hnd_checkin_star': 5, 'hnd_sec': 4, 'hnd_exit': 4, 'hnd_gate_star': 4, 'hnd_board_star': 4, 'hnd_checkin_ow': 5, 'hnd_gate_ow': 4, 'hnd_board_ow': 4}, n)
chk('(4) スター券でキングが羽田で話す番は21', sum(n[v] for v in ['hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_star', 'hnd_board_star']) == 21)
chk('(4) チェックインの10日〜1年の決まりは残る', 'ten days to one year' in S['hnd_checkin_star']['pairs'][3][0])
chk('(4) ルルの合いの手(券の決まり)は、どれも残っている場面の台詞につく', all(ti < len(S[v]['pairs']) for v, ti, _ in ja223.LU_HND), [(v, ti) for v, ti, _ in ja223.LU_HND])
chk('(5) 誓いは9文のまま', len(WD.DECL_SENT) == 9)
print('\n%d 項目 NG' % len(bad) if bad else '\n全項目 OK')
sys.exit(1 if bad else 0)
