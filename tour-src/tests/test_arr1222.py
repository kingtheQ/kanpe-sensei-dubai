# -*- coding: utf-8 -*-
"""2026-12-22夜(恒常テスト・実ブラウザ): 到着場面の「その国の人の層」(arr1222.js / arr1222_data.py / art/prep_arr1222.py)と、到着場面の音(amb236_data.ARRIVAL)。
キング決定: 到着の最初の場面に、話しかけない背景の人々を置く。人の密度・色合い・動きで国を表す。背景の人々は会話相手より小さく・弱く。
  横歩きは既存の4コマ歩き(足の開き幅が変わる・頭の中心でそろえる・毎コマ同じ量だけ進む)を流用。絵は発明しない(既存の素材を縮めるだけ)。
  音は既存の口(__ambGo)。現地語＋英語のアナウンスと、密度に合ったざわめき。必須の進行は長くしない(操作を足さない)。
  まず1都市(ドーハ)で試作 → キングが判定してから全都市へ。
見ること: A 素材(縮めただけ・4コマの形) / B データ(大きさ・話し相手の顔にかからない・密度・出典・足りない絵の一覧) / C 実ブラウザ(描かれる・奥に重なる・毎コマ同じ量・ほかの都市は変化なし・音) / D 音の記録。
実機(Android)の見え方・音の聞こえ方は実機でしか分からない(未確認)。
実行: python3 -I -B tour-src/tests/test_arr1222.py   (先に python3 tour-src/build.py)"""
import os, re, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, '..', '..')); SRC = os.path.join(ROOT, 'tour-src')
sys.path.insert(0, SRC); sys.path.insert(0, os.path.join(HERE, 'flow025')); sys.dont_write_bytecode = True
import numpy as np
from PIL import Image
import walk1222_data as W, arr1222_data as A, amb236_data as AD, speaker_gender as SG, pa_ann_data as PA
fails = []
def ok(c, m, info=''):
    print(('OK   ' if c else 'FAIL ') + m + ('' if c or info == '' else '  ' + str(info)[:500]))
    if not c: fails.append(m)

NPC = os.path.join(ROOT, 'tour', 'assets', 'art', 'npc')
KING_HEAD = 140   # 室内の大きさのキングの頭px(art.js ARTKHEAD)
# ---- A 素材 ----
z = A.HEAD_FAR / float(W.HEAD)
for w in W.WALKERS:
    big = [Image.open(os.path.join(NPC, n + '.png')).convert('RGBA') for n in W.frame_names(w['k'])]
    sm = [Image.open(os.path.join(NPC, n + '.png')).convert('RGBA') for n in A.frame_names(w['k'])]
    size = (int(round(w['w'] * z)), int(round(w['h'] * z)))
    ok(all(s.size == size for s in sm), 'A1 %s: 小さい4コマは同じ枠(%dx%d)' % (w['k'], size[0], size[1]), [s.size for s in sm])
    ok(all(np.array_equal(np.array(b.resize(size, Image.NEAREST)), np.array(s)) for b, s in zip(big, sm)), 'A2 %s: 元の歩き4コマを縮めただけ(最近傍。描き直し・色の変更なし)' % w['k'])
    al = [np.array(s)[:, :, 3] for s in sm]
    ok(all(((a == 0) | (a == 255)).all() for a in al), 'A3 %s: ふちは透過か不透明だけ(ぼかさない)' % w['k'])
    feet = []
    for a in al:
        lo = a[int(a.shape[0] * .86):] > 0; xs = np.where(lo.any(axis=0))[0]; feet.append(int(xs[-1] - xs[0] + 1))
    ok(min(feet[0], feet[2]) >= max(feet[1], feet[3]) * 1.3, 'A4 %s: 縮めても足の開き幅が変わる(開く→閉じる→開く→閉じる)' % w['k'], feet)
    ok(all(SG.SPRITE_GENDER.get(n, ('?',))[0] == w['g'] for n in A.frame_names(w['k'])), 'A5 %s: 小さい4コマも人物の登録(speaker_gender)にある' % w['k'])
# ---- B データ ----
P = A.payload()
ok(sorted(A.CITIES) == ['doh'], 'B1 いま入っているのは試作の1都市(ドーハ)だけ(キングが判定してから広げる)', sorted(A.CITIES))
ok(A.FAR_MIN == 0.85 and 0.8 <= A.ALPHA < 1.0, 'B2 背景の人の全身の下限はキングの %.2f 倍(キング 2026-12-24「キングと同じ床なら同じくらいの大きさ」。art.js ART1223.bgFar と同じ)。弱く見せるのは色で(alpha %.2f)。大きさでは弱めない' % (A.FAR_MIN, A.ALPHA))
ok(re.search(r'bgFar:([\d.]+)', open(os.path.join(SRC, 'art.js'), encoding='utf-8').read()).group(1) == '.85', 'B2b art.js の ART1223.bgFar も .85')
art = open(os.path.join(SRC, 'art.js'), encoding='utf-8').read()
def booths(sid):
    m = re.search(r"\n " + sid + r":\{(.*?)\n (?=[a-z0-9]+:\{|\})", art, re.S); blk = m.group(1)
    out = [(int(x), int(c), 'lead:1' in rest) for x, c, rest in re.findall(r"\{n:'o-front-officer-blue',x:(\d+),top:\d+,clip:(\d+)([^}]*)\}", blk)]
    return out, int(re.search(r"base:(\d+)", blk).group(1))
for sid, S in sorted(P['sc'].items()):
    C = A.CITIES[S['city']]; bs, base = booths(sid); lead = [b for b in bs if b[2]][0]
    ok(len(bs) == 3, 'B3 %s: 窓口3つの場面の設定が読めた' % sid, bs)
    ok(S['walk'] == [], 'B3b %s: 入国審査には奥を横切る人を置かない(0.65倍以上だと係官の顔の前を横切るか、こびとになる。キング 2026-12-23)' % sid, len(S['walk']))
    KH = A.KING_H[sid]
    for w in S['walk']:
        ok(w['by'] - w['h'] >= lead[1], 'B4 %s %s: 横切る人の頭の上端(%d)が、話し相手の係官のガラスの下(%d)より下 = 顔にかからない' % (sid, w['k'], w['by'] - w['h'], lead[1]))
        ok(w['by'] <= base - 60, 'B5 %s %s: 足もと(%d)はふたりの足もと(%d)より 60px 以上奥' % (sid, w['k'], w['by'], base))
        ok(w['step'] == max(2, int(round(W.STEP * w['h']))) and w['n'] * w['step'] >= A.AW + w['w'], 'B6 %s %s: 1コマで進む量は歩き登場と同じ決まり(高さ×%.3f = %dpx)。画面の端から端まで歩く' % (sid, w['k'], W.STEP, w['step']))
        ok(w['ms'] == C['pace'] and w['n'] * w['ms'] < w['every'] * 1000, 'B7 %s %s: 1コマ %dms(都市の歩く速さ)・1回の横切りは次の回より短い' % (sid, w['k'], w['ms']))
    for s in S['stand']:
        im = Image.open(os.path.join(NPC, s['n'] + '.png'))
        zz = s.get('z', 1); full = im.height * zz / KH
        ok(abs(s['x'] - lead[0]) > im.width * zz / 2 + 60, 'B8 %s %s: 奥に立つ人は話し相手の窓口の前に立たない' % (sid, s['n']), (s['x'], lead[0]))
        ok(A.FAR_MIN <= full <= 1.1 and s['by'] < base, 'B9 %s %s: 立つ人は全身がキングの %.2f 倍(下限 %.2f 以上・1.1 以下。2026-12-24 キング「同じ床なら同じくらい」)・ふたりより奥' % (sid, s['n'], full, A.FAR_MIN), full)
        ok(all(abs(s['x'] - b[0]) > im.width * zz / 2 + 55 for b in bs), 'B9b %s %s: 奥に立つ人は、どの窓口の係官の顔にも重ならない' % (sid, s['n']), (s['x'], [b[0] for b in bs]))
    onscreen = sum(w['n'] * w['ms'] / 1000.0 / w['every'] for w in S['walk'])
    lim = {1: (0, 1.6, 2), 2: (0.8, 3, 4), 3: (1.5, 5, 6), 4: (3, 8, 9), 5: (4, 12, 12)}[C['dens']]
    ok(lim[0] <= onscreen <= lim[1] and len(S['stand']) <= lim[2], 'B10 %s: 密度 %d(%s)に合った人数 = 歩く人は平均 %.2f 人が画面の中・立つ人 %d 人' % (sid, C['dens'], '1=まばら…5=とても多い', onscreen, len(S['stand'])))
for c, C in sorted(A.CITIES.items()):
    ok(len(C['src']) >= 3 and all(u.startswith('https://') for _, _, u in C['src']) and all(lv in 'ABC' for lv, _, _ in C['src']), 'B11 %s: 密度と色味の出典が3件以上(確認レベルつき)' % c, len(C['src']))
    ok(C['look'] and 1 <= C['dens'] <= 5 and 110 <= C['pace'] <= 240, 'B12 %s: 見た目のメモ・密度・歩く速さがある' % c)
ok(len(A.NEED) >= 1 and all(n['city'] in A.CITIES and n['what'] and n['move'] and n['n'] >= 1 for n in A.NEED), 'B13 足りない絵の一覧(NEED)がある(描いていない。絵はおちゃ)', len(A.NEED))
print('INFO 足りない絵:', ['%s: %s／%s' % (n['city'], n['what'], n['move']) for n in A.NEED])
used = sorted(set(n for S in P['sc'].values() for w in S['walk'] for n in w['f']) | set(s['n'] for S in P['sc'].values() for s in S['stand']))
m = re.search(r"var ARTARR1222=\[([^\]]*)\]", art)
ok(bool(m) and re.findall(r"'([^']+)'", m.group(1)) == A.sprite_names(), 'B15 art.js の小さい歩きの絵の一覧(ARTARR1222)が、データと同じ')
ok(all(S.get('vid') for S in P['sc'].values()), 'B16 人の層は、到着の場面の id の決まり(vid)つき(同じ絵を使う出発の場面に出さない)')
ok(all(os.path.exists(os.path.join(NPC, n + '.png')) for n in used), 'B14 使う絵はぜんぶ既存の人物素材(%d枚)' % len(used))

# ---- D 音 ----
met = json.load(open(os.path.join(SRC, 'amb236_metrics.json'), encoding='utf-8'))
for k, R in sorted(AD.ARRIVAL.items()):
    m = met.get(k, {}); base = met[R['ann']]
    ok(AD.SOUNDS[k][1].startswith('arrival') and AD.period_of(k) == 60.0 and R['ann'] in PA.ANN, 'D1 %s: 到着の音は60秒で1周・放送の台本は %s と同じ(現地語＋英語)' % (k, R['ann']))
    ok(A.CITIES[R['city']]['dens'] == R['dens'], 'D2 %s: 音の密度と絵の密度が同じ(%d)' % (k, R['dens']))
    if R['dens'] <= 2:
        ok(R['talkers'] <= 6 and m.get('rms_db', 0) <= base['rms_db'] - 2.0, 'D3 %s: まばらな空港は、話し声が少なく(%d人)、ふつうの空港の音より 2 dB 以上小さい(%.1f 対 %.1f dBFS)' % (k, R['talkers'], m.get('rms_db', 0), base['rms_db']))
    ok(m.get('ann_gain_db') is not None and 2.0 <= m['ann_gain_db'] <= 5.0, 'D4 %s: 放送はざわめきより +2〜5 dB(%.2f)' % (k, m.get('ann_gain_db') or 0))
    ok(m.get('rms_db', 0) <= -34.0 and m.get('peak_db', 0) <= -14.0 and m.get('above4k', 1) < 0.001, 'D5 %s: 小さめ・高い音なし(1周 %.1f dBFS・最大 %.1f・4kHz超 %.5f)' % (k, m.get('rms_db', 0), m.get('peak_db', 0), m.get('above4k', 1)))
    ok(os.path.getsize(os.path.join(ROOT, 'tour', 'assets', 'amb', k + '.mp3')) == m.get('bytes'), 'D6 %s: 音のファイルが記録と同じ(作り直した音)' % k)
ok(any(k == 'doh-arrival' and re.match(r, 'doh_immig1') and re.match(r, 'doh_immig2') for r, k in AD.VID) and AD.PLACE['dimmig'] == 'doh-terminal', 'D7 ドーハの入国審査の場面だけ到着の音。場所の表(PLACE)は今までどおり')

# ---- C 実ブラウザ ----
from play import serve
from playwright.sync_api import sync_playwright
HOOK = "requestAnimationFrame(frame);\n})();"
EXPOSE = "window.__T={G:G,PBY:PBY,startVid:startVid,ART:ART,ARR:ARR1222,aid:function(){return artIdFor(G.scene)}};"
INIT = ("window.__errs=[];window.addEventListener('error',function(e){window.__errs.push(String(e.message))});"
        "try{speechSynthesis.speak=function(u){setTimeout(function(){if(u.onend)u.onend({})},300)};speechSynthesis.cancel=function(){}}catch(e){}"
        "localStorage.setItem('kanpe-set-v1',JSON.stringify({v:1,vmode:'pick'}));"
        "window.__rec=[];function FR(){this.start=function(){window.__rec.push(this)};this.stop=function(){};this.abort=this.stop}"
        "window.SpeechRecognition=FR;window.webkitSpeechRecognition=FR;"
        "window.__dr=null;(function(){var o=CanvasRenderingContext2D.prototype.drawImage;CanvasRenderingContext2D.prototype.drawImage=function(im){"
        "try{if(window.__dr&&this.canvas.id==='sceneA'&&im&&im.src){window.__dr.push([im.src.split('/').slice(-1)[0].replace(/\\.png.*$/,''),this.globalAlpha,arguments.length])}}catch(e){}"
        "return o.apply(this,arguments)}})();")
START = "(v)=>{var T=__T,pl=null;for(var k in T.PBY){if(T.PBY[k].v&&T.PBY[k].v.indexOf(v)>=0){pl=T.PBY[k];break}}T.G.evCont=null;T.startVid(pl,v,'ev')}"
def open_page(br, BASE, page):
    ctx = br.new_context(viewport={'width': 390, 'height': 780}); ctx.add_init_script(INIT); pg = ctx.new_page()
    pg.route(re.compile(r'https?://(?!127\.0\.0\.1).*'), lambda r: r.abort())
    def hk(route):
        x = route.fetch(); t0 = x.text(); i0 = t0.rindex(HOOK); route.fulfill(response=x, body=t0[:i0] + EXPOSE + t0[i0:])   # ゲーム本体の終わり = 最後の HOOK
    pg.route(re.compile(r'.*127\.0\.0\.1.*/index\.html.*'), hk)
    pg.goto('%s/tour/%sindex.html?ev=all&fr=quiet&mr=0' % (BASE, page + '/' if page else '')); pg.wait_for_function('!!window.__T', timeout=90000); pg.wait_for_timeout(500); pg.mouse.click(4, 375)
    return ctx, pg
srv = serve(ROOT); BASE = 'http://127.0.0.1:%d' % srv.server_address[1]
with sync_playwright() as pw:
    br = pw.chromium.launch(args=['--no-sandbox'])
    ctx, pg = open_page(br, BASE, 'doha')
    for vid, sid in (('doh_immig1', 'dimmig'), ('doh_immig2', 'dimmig2')):
        pg.evaluate(START, vid); pg.wait_for_timeout(900)
        ok(pg.evaluate('()=>__T.aid()') == sid, 'C1 %s: 場面の絵は %s' % (vid, sid))
        phase0 = pg.evaluate('()=>__T.G.phase')
        if sid not in P['sc']:
            pg.wait_for_timeout(400)
            ok(pg.evaluate("()=>__T.ARR.of(__T.aid(),__T.G.scene.vid)") is None and pg.evaluate('()=>__T.ARR.last()') is None, 'C2 %s: 話し相手が3番の窓口の場面には、人の層を出さない(立たせられる所がない)' % vid)
        else:
            pg.wait_for_timeout(600)
            L = pg.evaluate('()=>__T.ARR.last()')
            ok(bool(L) and L['walk'] == [] and len([q for q in L['stand'] if q]) == len(P['sc'][sid]['stand']), 'C2 %s: 場面に入ってすぐ、奥に立つ人がいる(操作なし)。横切る人はいない' % vid, L)
            ok(all(q and A.FAR_MIN <= 252 * q['z'] / A.KING_H[sid] <= 1.1 for q in L['stand']), 'C3 %s: 奥に立つ人は全身がキングの %.2f 倍以上(こびとにしない)' % (vid, A.FAR_MIN), L['stand'])
            pg.evaluate('()=>{window.__dr=[]}'); pg.wait_for_timeout(260)
            dr = pg.evaluate('()=>{var d=window.__dr;window.__dr=null;return d}') or []
            names = [d[0] for d in dr]
            far = [i for i, n in enumerate(names) if n == 't2-woman-hijab-back' or (n == 't2-man-thobe-back' and abs(dr[i][1] - A.ALPHA) < 0.01)]
            king = [i for i, n in enumerate(names) if 'king' in n]
            ok(any(names[i] == 't2-man-thobe-back' for i in far) and any(names[i] == 't2-woman-hijab-back' for i in far), 'C4 %s: 奥に立つ2人が実際に描かれている' % vid, sorted(set(names))[:30])
            ok(bool(king) and bool(far) and all(any(k > i for k in king) for i in far[:3]) and all(abs(dr[i][1] - A.ALPHA) < 0.01 for i in far), 'C5 %s: 奥の人はキングより先(奥)に、少し弱く(alpha %.2f)描かれる' % (vid, A.ALPHA), [(dr[i][0], dr[i][1]) for i in far[:4]])
            ok(not any(n.startswith('n1222h56-wk_') for n in names), 'C6 %s: 小さい歩きの絵(頭56px=キングの0.35倍)は描かれない' % vid)
        ok(pg.evaluate('()=>__T.G.phase') == phase0 and pg.evaluate('()=>__T.G.view') == 'scene', 'C7 %s: 進行は今までどおり(待ち・操作を足していない)' % vid, phase0)
        ok(pg.evaluate('()=>window.__AMB&&__AMB.want()') == 'doh-arrival', 'C8 %s: 環境音は到着の音(doh-arrival)' % vid, pg.evaluate('()=>window.__AMB&&__AMB.want()'))
    pg.evaluate('()=>{window.__ambDuck(true)}'); d1 = pg.evaluate('()=>__AMB.duck()'); pg.evaluate('()=>{window.__ambDuck(false)}')
    ok(d1 is True and pg.evaluate('()=>__AMB.duck()') is False, 'C9 マイクのあいだは今までどおりの口(__ambDuck)でなめらかに小さくなる(0.25秒で下げ・1.5秒で戻す。art.js AMB_FADE_*)')
    pg.evaluate(START, 'doh_bag1'); pg.wait_for_timeout(700)
    ok(pg.evaluate('()=>__AMB.want()') == 'doh-terminal' and pg.evaluate("()=>__T.ARR.of(__T.aid(),__T.G.scene.vid)") is None, 'C10 ドーハのほかの場面(荷物)は今までどおり(音 doh-terminal・人の層なし)')
    pg.evaluate(START, 'doh_dep_passport'); pg.wait_for_timeout(900)
    ok(pg.evaluate('()=>__T.aid()') == 'udohpass' and pg.evaluate("()=>__T.ARR.of(__T.aid(),__T.G.scene.vid)") is None and pg.evaluate('()=>__T.ARR.last()') is None, 'C10b 出発の出国審査(doh_dep_passport。2027-01-02 から自分だけの絵)には、人の層を出さない')
    ok(not pg.evaluate('()=>window.__errs'), 'C11 doha: 画面のエラーなし', pg.evaluate('()=>window.__errs'))
    ctx.close()
    ctx, pg = open_page(br, BASE, 'singapore')
    vid = pg.evaluate("()=>{for(var k in __T.PBY){var v=__T.PBY[k].v;if(v&&v.length)return v[0]}return null}")
    pg.evaluate(START, vid); pg.wait_for_timeout(900)
    ok(pg.evaluate("()=>__T.ARR.of(__T.aid(),__T.G.scene.vid)") is None and not pg.evaluate('()=>window.__errs'), 'C12 ほかの都市(シンガポール %s)は変化なし・エラーなし(判定の前に広げていない)' % vid)
    ctx.close(); br.close()

print('\n%d件 FAIL: %s' % (len(fails), fails) if fails else '\n全部OK')
sys.exit(1 if fails else 0)
