# -*- coding: utf-8 -*-
"""2026-12-30: カンペの発音表示の見くらべ(lab/kanpe-ui/)。本編には入れない試作ページの点検。
  1 作り: index.html は make.py の出力と同じ・綴りは元のまま・大小は決めた形・画面に出さない言葉が無い・本編のページからつながっていない・外への通信が無い
  2 A は本編と同じ: 本編の実物の画面(doh_dep_checkin)に同じ文を出して、語の位置・大きさ・色を比べる(言う前と、判定のあと)
  3 同じ条件: A〜D で、語の位置と大きさが同じ(言う前と言い終わり)。はみ出し・重なりが無い(幅360〜430・高さ640〜915)
  3E 案E: 折り返し・行の高さ・字の大きさは A と同じで、強い語だけ横に伸び(1.05〜1.15倍、文の中では同じ倍率)、弱い語は0.80倍・すき間6px。色はグレーと黒だけ・光らない
     黒くなる先頭は、母音の文字の上を、母音が鳴っている時間(始まり〜終わり)だけかけて進む
  4 進み方: 声どおり=語の時刻に合わせて黒くなる(強い語は長く、弱い語は短く)/C の点は拍の瞬間に一番明るい/今の本編=言い終わるまで変わらず、いっぺんに黒くなる
  5 宣言: 全部同じ大きさ。下線あり・なしで、変わるのは下線だけ
  6 声: 声の出だしが時刻表と合う・ゆっくりは同じ声を時間だけのばした長さ・最後まで流れて止まる
使い方: python3 -B tour-src/tests/test_kanpeui1230.py   写真: KUI_SHOTS=<フォルダ>   手元のブラウザ: KUI_CHROME=<chromium>"""
import json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); LAB = os.path.join(ROOT, 'lab', 'kanpe-ui')
sys.path.insert(0, os.path.join(LAB, 'tools'))
import capture, make
from capture import serve, sync_playwright, CUE
SHOTS = os.environ.get('KUI_SHOTS'); EXE = os.environ.get('KUI_CHROME'); bad = []; n_ok = 0
def chk(name, ok, info=''):
    global n_ok
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else '  → ' + str(info)[:600]), flush=True)
    if ok: n_ok += 1
    else: bad.append(name)
TEXT = {'s1': '*Dad* was *going* to *ask* you to *help*.', 's2': 'Can *I* *have* a *window* *seat*?', 's3': '*Please* *issue* the *ticket*.', 's4': 'We will *call* a *car* with an *app* on my *phone*.'}
OATH = 'We will travel around the world together, and have fun every day.'
page = open(os.path.join(LAB, 'index.html'), encoding='utf-8').read()
chk('1 index.html は make.py の出力と同じ', page == make.build())
RECT = "()=>[].map.call(document.querySelectorAll('#panel>.cue .w'),function(w){var a=w.getBoundingClientRect(),c=getComputedStyle(w);return [w.firstChild.textContent,+a.left.toFixed(1),+a.top.toFixed(1),+a.width.toFixed(1),+a.height.toFixed(1),parseFloat(c.fontSize),c.color,c.textDecorationLine]})"
GRAY = 'rgb(107, 101, 82)'; INK = 'rgb(16, 19, 31)'
def near(a, b, tol=.6): return len(a) == len(b) and all(x[0] == y[0] and all(abs(p - q) <= tol for p, q in zip(x[1:6], y[1:6])) for x, y in zip(a, b))
def lum(c): r = [int(v) for v in re.findall(r'\d+', c)[:3]]; return sum(r)
with sync_playwright() as pw:
    srv = serve(ROOT); base = 'http://127.0.0.1:%d' % srv.server_address[1]; br = capture.launch(pw, EXE); errs = []; ext = []
    def demo(w=390, h=858, dsf=1):
        ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dsf); p = ctx.new_page()
        p.on('pageerror', lambda e: errs.append(str(e)[:200])); p.on('request', lambda r: ext.append(r.url) if not r.url.startswith((base, 'data:', 'blob:')) else None)
        p.goto(base + '/lab/kanpe-ui/index.html'); p.wait_for_timeout(250); return ctx, p
    def at(p, t=None, **o):
        o.setdefault('voice', True); p.evaluate("(a)=>{KUI.set(a[0]);KUI.render(a[1])}", [o, -1 if t is None else t])
    ctx, p = demo(dsf=2 if SHOTS else 1)
    D = p.evaluate("()=>KUI.data.lines")
    for k, m in TEXT.items():
        at(p, s=k, pat='A'); got = p.evaluate("()=>[].map.call(document.querySelectorAll('#panel>.cue .w'),function(w){return w.classList.contains('s')?w.textContent.replace(/^(.*?)([.,?!]*)$/,'*$1*$2'):w.textContent}).join(' ')")
        chk('1 文 %s の綴りと大小: %s' % (k, m), got == m, got)
    vis = p.evaluate("()=>document.body.innerText") ; allt = vis
    for k in ('s1', 's2', 's3', 's4', 'oath'): at(p, s=k); allt += p.evaluate("()=>document.body.innerText")
    chk('1 画面に「復習・テスト・測定・レッスン・gonna」が無い', not re.search('復習|テスト|測定|レッスン|gonna', allt), re.findall('復習|テスト|測定|レッスン|gonna', allt))
    linked = [f for f in ('index.html', 'tour/index.html', 'world/index.html', 'dubai/index.html', 'guam/index.html', 'tour/doha/index.html', 'sw.js') if 'kanpe-ui' in open(os.path.join(ROOT, f), encoding='utf-8').read()]
    chk('1 本編のページから、この試作へつながっていない', not linked, linked)
    # ---- 2 本編の実物と比べる(下の切り替えの帯 78px ぶんだけ、試作の窓を高くしてある) ----
    rc, rp = capture.open_scene(br, base, 'tour/doha/', 'doh_dep_checkin', 780)
    for k, m in TEXT.items():
        rp.evaluate(CUE, [0, m, 'Good afternoon.']); rp.wait_for_timeout(900); a = rp.evaluate(RECT)
        at(p, s=k, pat='A', voice=False); b = p.evaluate(RECT)
        chk('2 %s 言う前: 本編と、位置・大きさ(0.6px以内)・色が同じ' % k, near(a, b) and [x[6] for x in a] == [x[6] for x in b], (a, b))
        rp.evaluate("(t)=>{var r=[{transcript:t,confidence:.9}];r.isFinal=true;window.__sr.onresult({resultIndex:0,results:[r]})}", m.replace('*', ''))
        rp.evaluate("()=>new Promise(function(ok){var n=0;(function f(){var c=document.querySelector('#panel>.cue');if((c&&c.classList.contains('ev'))||n++>60)return ok();requestAnimationFrame(f)})()})")
        ev = rp.evaluate("()=>{var c=document.querySelector('#panel>.cue');if(!c||!c.classList.contains('ev'))return null;[].forEach.call(c.querySelectorAll('.w'),function(w){w.style.transition='none'});return (%s)()}" % RECT)
        p.evaluate("()=>KUI.render(KUI.data.lines[KUI.S.s].end+.31)"); p.wait_for_timeout(200); c = p.evaluate(RECT)
        chk('2 %s 言い終わり: 本編と同じ色・大きさで、いっぺんに黒' % k, bool(ev) and near(ev, c) and {x[6] for x in ev} == {x[6] for x in c} == {INK}, (ev, c))
    for w, h in ((360, 640), (390, 700), (412, 760)):      # 低い画面では、試作は絵の上を切って帯の場所を作る。窓の大きさが同じなら、カンペの箱と字の大きさも本編と同じ
        rp.set_viewport_size({'width': w, 'height': h}); rp.wait_for_timeout(400); c2, q = demo(w, h); o = []
        for k, m in TEXT.items():
            rp.evaluate(CUE, [0, m, 'Good afternoon.']); rp.wait_for_timeout(500); at(q, s=k, pat='A', voice=False); H = "()=>document.querySelector('#panel>.cue').clientHeight"
            a, b = rp.evaluate(RECT), q.evaluate(RECT); hh = (rp.evaluate(H), q.evaluate(H))
            if [x[5] for x in a] != [x[5] for x in b] or abs(hh[0] - hh[1]) > 1: o.append((k, hh, a[0][5], b[0][5]))
        chk('2 %dx%d カンペの箱の高さと字の大きさが、同じ窓の本編と同じ' % (w, h), not o, o); c2.close()
    rc.close()
    # ---- 3 同じ条件・はみ出し ----
    for k in TEXT:
        rs = []
        for pat in 'ABCD':
            at(p, s=k, pat=pat); a = p.evaluate(RECT); at(p, 9, s=k, pat=pat); rs += [a, p.evaluate(RECT)]
        chk('3 %s A〜D で、語の位置と大きさが同じ(言う前・言い終わり)' % k, all(near(rs[0], r, .1) for r in rs[1:]))
    # 書体で語の幅が変わり、折り返しが変わっても(1語だけの行ができても)、E の行は A と同じで、右にはみ出さない
    ng = []; one = 0
    for sp in (2, 4, 6, 8):
        tag = p.add_style_tag(content='.cue .w{letter-spacing:%dpx}' % sp)
        for k in TEXT:
            at(p, s=k, pat='A'); a = p.evaluate(RECT); at(p, s=k, pat='E'); e = p.evaluate(RECT)
            ys = [x[1] <= m[1] for m, x in zip(a, a[1:])]; ys2 = [y[1] <= m[1] for m, y in zip(e, e[1:])]
            one += any(i and j for i, j in zip([True] + ys, ys + [True]))
            if ys != ys2 or not all(abs(x[2] - y[2]) < .6 for x, y in zip(a, e)) or max(y[1] + y[3] for y in e) > 360 or not all(abs(n[1] - m[1] - m[3] - 6) < .3 for m, n in zip(e, e[1:]) if n[1] > m[1]): ng.append((sp, k, [y[:4] for y in e]))
        tag.evaluate('e=>e.remove()')
    chk('3E 語の幅が変わって折り返しが変わっても、行は A と同じ・はみ出さない(1語だけの行がある場合 %d 通り)' % one, not ng and one > 0, ng)
    for k in TEXT:
        at(p, s=k, pat='A'); a = p.evaluate(RECT); at(p, s=k, pat='E'); e = p.evaluate(RECT); f = p.evaluate("()=>KUI.S.eb"); W = D[k]['w']
        same = all(abs(x[2] - y[2]) < .6 and abs(x[4] - y[4]) < .6 and x[5:8] == y[5:8] for x, y in zip(a, e))
        rat = all(abs(y[3] / x[3] - (f if w['big'] else .8)) < .01 for x, y, w in zip(a, e, W))
        gap = all(abs(n[1] - m[1] - m[3] - 6) < .3 for m, n in zip(e, e[1:]) if n[1] > m[1])
        chk('3E %s 行と高さは A と同じ・強い語 %.2f倍・弱い語 0.80倍・すき間 6px' % (k, f), same and rat and gap and 1.05 <= f <= 1.1501, (same, rat, gap, f, e))
        ng = []; cols = set(); sh = 0
        for i, x in enumerate(W):
            if not x['big']: continue
            V = p.evaluate("(i)=>KUI.els()[i].v", i); F = lambda t: p.evaluate("(a)=>KUI.front(a[0],a[1])", [i, t])
            seq = [F(x['a'] + (max(x['b'], x['vend']) + .02 - x['a']) * n / 20) for n in range(21)]
            if not (abs(F(x['beat']) - V[0]) < .1 and abs(F((x['beat'] + x['vend']) / 2) - sum(V) / 2) < .1 and abs(F(x['vend']) - V[1]) < .1 and seq == sorted(seq) and x['vend'] - x['beat'] > .04): ng.append((x['t'], V, seq))
            for t in (x['a'] - .01, (x['beat'] + x['vend']) / 2, x['vend'], 9):
                at(p, t, s=k, pat='E'); r = p.evaluate("(i)=>{var y=KUI.els()[i].e.style;return [y.backgroundImage,y.color,y.boxShadow+y.textShadow+y.filter]}", i); cols |= set(re.findall(r'rgb\([^)]*\)', r[0] + r[1])); sh += len(r[2])
        chk('3E %s 黒の先頭は、母音の文字の上を母音の長さだけかけて進む・色はグレーと黒だけ・光なし' % k, not ng and cols <= {GRAY, INK} and not sh, (ng, cols, sh))
        at(p, 9, s=k, pat='E'); z = p.evaluate(RECT); chk('3E %s 言い終わりは全部黒で、位置は言う前と同じ' % k, {x[6] for x in z} == {INK} and near(e, z, .1), z)
    OVER = """()=>{var c=document.querySelector('#panel>.cue').getBoundingClientRect(),W=[].slice.call(document.querySelectorAll('#panel>.cue .w')),o=[];
      function tr(w){var r=document.createRange();r.selectNodeContents(w.firstChild);var a=r.getBoundingClientRect(),f=parseFloat(getComputedStyle(w).fontSize),m=(a.top+a.bottom)/2;return {l:a.left,r:a.right,t:m-f*.42,b:m+f*.40,x:w.firstChild.textContent}}
      var R=W.map(tr);R.forEach(function(a,i){if(a.l<c.left+3||a.r>c.right-3||a.t<c.top||a.b>c.bottom)o.push('枠の外 '+a.x);for(var j=i+1;j<R.length;j++){var b=R[j];if(a.l<b.r-1&&b.l<a.r-1&&a.t<b.b-1&&b.t<a.b-1)o.push('重なり '+a.x+'/'+b.x)}});
      [].forEach.call(document.querySelectorAll('.dot'),function(d){var q=d.getBoundingClientRect();if(q.bottom>c.bottom-2)o.push('点が枠の外');});
      var e=document.querySelector('#panel>.cue');if(e.classList.contains('ovf'))o.push('スクロール');if(document.documentElement.scrollWidth>innerWidth)o.push('横にはみ出し');
      var b=document.getElementById('bar').getBoundingClientRect();if(c.bottom>b.top)o.push('帯がカンペに重なる');[].forEach.call(document.querySelectorAll('#bar button'),function(x){if(x.scrollWidth>x.clientWidth+1)o.push('ボタンの字 '+x.textContent)});return o}"""
    for w, h in ((360, 640), (390, 700), (390, 844), (412, 760), (430, 915)):
        c2, q = demo(w, h); o = []
        for k in TEXT:
            for pat in 'ABCDE':
                ts = [None, 9] + ([x['beat'] + d for x in D[k]['w'] if x['big'] for d in (-.01, .0, .05, .12)] if pat == 'D' else [])
                for t in ts:
                    at(q, t, s=k, pat=pat); r = q.evaluate(OVER); o += ['%s%s %s: %s' % (k, pat, t, x) for x in r]
        for ul in (True, False): at(q, 1.0, s='oath', ul=ul); o += ['誓い: ' + x for x in q.evaluate(OVER)]
        chk('3 %dx%d はみ出し・重なりが無い(A〜E・4文・誓い。D は動いている間も)' % (w, h), not o, sorted(set(o))[:8]); c2.close()
    # ---- 4 進み方 ----
    for k in TEXT:
        L = D[k]; ng = []
        for i, x in enumerate(L['w']):
            for t, want in ((x['a'] - .005, 'gray'), ((x['a'] + x['b']) / 2, 'mid'), (x['b'] + .005, 'ink')):
                at(p, t, s=k, pat='A'); col = p.evaluate(RECT)[i][6]
                if not {'gray': col == GRAY, 'ink': col == INK, 'mid': lum(INK) < lum(col) < lum(GRAY)}[want]: ng.append((x['t'], want, col))
        chk('4 %s 声どおり: どの語も、その語の音の間だけでグレーから黒へ変わる' % k, not ng, ng)
        s = [x['b'] - x['a'] for x in L['w'] if x['big']]; v = [x['b'] - x['a'] for x in L['w'] if not x['big']]
        chk('4 %s 強い語の平均 %d ミリ秒 > 弱い語の平均 %d ミリ秒' % (k, sum(s) / len(s) * 1000, sum(v) / len(v) * 1000), sum(s) / len(s) > sum(v) / len(v))
        glow = "()=>[].map.call(document.querySelectorAll('.dot'),function(d){return parseFloat((d.style.boxShadow.match(/([\\d.]+)px/g)||['0'])[2]||0)})"
        ng = []
        for j, x in enumerate([x for x in L['w'] if x['big']]):
            g = []
            for d in (-.02, .001, .1, .5): at(p, x['beat'] + d, s=k, pat='C'); g.append(p.evaluate(glow)[j])
            if not (g[0] == 0 and g[1] > g[2] > g[3]): ng.append((x['t'], g))
        chk('4 %s C の点: 拍の前は光らず、拍の瞬間に一番明るく、静かに消える' % k, not ng and len(ng) == 0, ng)
        cols = []
        for t in (0, L['end'] / 2, L['end'], L['end'] + .29): at(p, t, s=k, pat='A', voice=False); cols.append({x[6] for x in p.evaluate(RECT)})
        chk('4 %s 今の本編: 言い終わって判定が出るまで、1語も変わらない' % k, all(c == {GRAY} for c in cols), cols)
        at(p, 9, s=k, pat='B'); r = p.evaluate(RECT); tint = {x[6] for x, y in zip(r, L['w']) if y['big']}; ink = {x[6] for x, y in zip(r, L['w']) if not y['big']}
        chk('4 %s B: 色が付くのは強い語だけ' % k, ink <= {INK} and len(tint) == 1 and tint != ink, (tint, ink))
    # ---- 5 宣言 ----
    at(p, 2.6, s='oath', ul=True); p.wait_for_timeout(400); a = p.evaluate(RECT); at(p, 2.6, s='oath', ul=False); p.wait_for_timeout(400); b = p.evaluate(RECT)
    chk('5 宣言の文は元のまま', ' '.join(x[0] for x in a) == OATH, a)
    chk('5 宣言は全部同じ大きさ(%s px)' % a[0][5], len({x[5] for x in a + b}) == 1 and a[0][5] > 28, {x[5] for x in a + b})
    chk('5 下線ありは、いまの語 fun だけに下線', [x[0] for x in a if x[7] == 'underline'] == ['fun'], a)
    chk('5 下線なしは下線が0。位置・大きさ・色は同じ', not [x for x in b if x[7] != 'none'] and near(a, b, .1) and [x[6] for x in a] == [x[6] for x in b], b)
    # ---- 6 声 ----
    r = p.evaluate("""async()=>{var o={};for(var k in KUI.data.lines){var b=await KUI.buf(k),s=await KUI.buf(k+'-slow'),d=b.getChannelData(0),m=0,i;for(i=0;i<d.length;i++)m=Math.max(m,Math.abs(d[i]));for(i=0;i<d.length&&Math.abs(d[i])<m*.03;i++);
        o[k]=[i/b.sampleRate,b.duration,s.duration]}return o}""")
    for k, (on, du, sl) in r.items():
        chk('6 %s 声の出だし %d ミリ秒と、時刻表の最初の語 %d ミリ秒の差が40ミリ秒以内・ゆっくりは 1/0.65 倍' % (k, on * 1000, D[k]['w'][0]['a'] * 1000), abs(on - D[k]['w'][0]['a']) <= .04 and abs(sl * .65 - du) < .06, (on, du, sl))
    for pat, k in (('A', 's1'), ('C', 's2'), ('D', 's4'), ('E', 's1'), ('A', 'oath')):
        p.evaluate("(a)=>{KUI.set({pat:a[0],s:a[1],voice:true,slow:false});document.querySelector('#bar button[aria-label=\"もういちど\"]').click()}", [pat, k])
        seen = []
        for _ in range(60):
            p.wait_for_timeout(120); st = p.evaluate("()=>[KUI.S.play,KUI.S.t,KUI.S.err||'']"); seen.append(st[1])
            if not st[0]: break
        chk('6 %s %s ▶で声が流れ、最後まで進んで止まる' % (pat, k), not st[0] and not st[2] and st[1] >= D[k]['end'] and seen == sorted(seen), (st, seen[:5]))
    chk('1 外への通信が無い', not ext, ext[:3]); chk('1 ページのエラーが無い', not errs, errs[:3])
    if SHOTS:
        os.makedirs(SHOTS, exist_ok=True)
        for k, t in (('s1', .69), ('s2', .605), ('s3', .345), ('s4', 1.05)):
            for pat in 'ABCDE': at(p, t, s=k, pat=pat); p.wait_for_timeout(60); p.screenshot(path=os.path.join(SHOTS, '%s-%s.png' % (k, pat)))
        for ul in (True, False): at(p, 2.6, s='oath', ul=ul); p.wait_for_timeout(500); p.screenshot(path=os.path.join(SHOTS, 'oath-%s.png' % ('on' if ul else 'off')))
    ctx.close(); br.close()
print('%d OK / %d NG' % (n_ok, len(bad)))
sys.exit(1 if bad else 0)
