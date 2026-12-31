# -*- coding: utf-8 -*-
"""lab/kanpe-ui/index.html を作る(1つのファイルに全部入れる)。python3 -B lab/kanpe-ui/tools/make.py
大小(強弱): 2026-12-30 にキングが採用した基準(枝 stress1230 の tour-src/stress.py の mark())と同じ形を LINES に書いてある。
  ちがうのは文1の going だけ(2026-12-31 キング「この文の was going to は、gonna のように潰して読む弱い塊」): going to のあとが動作の言葉なら小さい。場所へ行く going(I'm going to Tokyo.)は大きいまま。"""
import base64, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); LAB = os.path.dirname(HERE); SRC = os.path.join(LAB, 'src'); ROOT = os.path.dirname(os.path.dirname(LAB))
rd = lambda f: open(os.path.join(SRC, f), encoding='utf-8').read()
uri = lambda f, m: 'data:%s;base64,%s' % (m, base64.b64encode(open(os.path.join(SRC, f), 'rb').read()).decode())
LINES = {   # *語*=大きい(強い)。{ }の中=強い音節の文字
    's1': '*{Da}d* was going to *{a}sk* you to *{he}lp*.',
    's2': 'Can *{I}* *{ha}ve* a *{win}dow* *{sea}t*?',
    's3': '*{Plea}se* *{i}ssue* the *{ti}cket*.',
    's4': 'We will *{ca}ll* a *{ca}r* with an *{a}pp* on my *{pho}ne*.',
    'oath': 'We will travel around the world together, and have fun every day.'}
def lines(tag=''):   # tag='-long': 強い母音だけを長く言う声の時刻(案E)
    T = json.loads(rd('timing%s.json' % tag)); out = {}
    for k, m in LINES.items():
        if k not in T: continue
        W = []
        for tok, (w, a, b, beat, vend) in zip(m.split(' '), T[k]['w']):
            big = '*' in tok; x = tok.replace('*', ''); i, j = x.find('{'), x.find('}') - 1; x = x.replace('{', '').replace('}', '')
            assert x == w and (beat is not None) == big, (k, x, w, beat)
            W.append(dict(t=w, a=a, b=b, big=int(big), **(dict(beat=beat, vend=vend, syl=[i, j]) if big else {})))
        assert len(W) == len(T[k]['w'])
        out[k] = dict(text=' '.join(w['t'] for w in W), w=W, end=T[k]['end'])
    return out
def chunks():   # 弱い塊だけの声の時刻。塊の外の語は出てこない
    C = json.loads(rd('timing-chunk.json')); B = lines(); out = {}
    for k, cs in C.items():
        out[k] = []
        for c in cs:
            r, s = [], []
            for (w, a, b, bt, ve), (_, p, q), L in zip(c['w'], c['slow'], B[k]['w'][c['i']:]):
                assert w == L['t'] and (bt is not None) == bool(L['big']), (k, w)
                r.append(dict(L, a=a, b=b, **(dict(beat=bt, vend=min(ve, c['end'])) if L['big'] else {})))
                s.append(dict(L, a=p, b=q, **(dict(beat=p, vend=q) if L['big'] else {})))
            out[k].append(dict(i=c['i'], n=len(r), real=dict(w=r, end=c['end']), slow=dict(w=s, end=c['send'])))
    return out
def fit():   # カンペを枠に収める本編の部品を、そのまま使う
    s = open(os.path.join(ROOT, 'tour-src', 'fit158.js'), encoding='utf-8').read()
    return s[:s.index("/* 画面の向き・大きさが変わったら")]
def build():
    part = lambda f: re.sub(r'\n\s*\n', '\n', rd(f).split('-->', 1)[1].split('<!-- mic -->')[0]).strip()
    voice = {}
    for k in LINES:
        for t in ('', '-slow'): voice[k + t] = uri(k + t + '.ogg', 'audio/ogg')
    for g in ('-long', '-mid'):
        for k in lines(g):
            for t in (g, g + '-slow'): voice[k + t] = uri(k + t + '.ogg', 'audio/ogg')
    for k, cs in chunks().items():
        for n in range(len(cs)):
            for t in ('', 's'): voice['%s-c%d%s' % (k, n, t)] = uri('%s-c%d%s.ogg' % (k, n, t), 'audio/ogg')
    data = dict(chunk=chunks(), lines=lines(), long=lines('-long'), mid=lines('-mid'), desk=part('desk.html'), oath=part('oath.html'), bg=uri('desk.webp', 'image/webp'), sage=uri('sage.webp', 'image/webp'), npc='Good afternoon.', slow=.65, voice=voice)
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    return ('<!doctype html><html lang="ja" translate="no"><head><meta charset="utf-8"><meta name="google" content="notranslate"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="robots" content="noindex"><title>カンペの見くらべ</title><meta name="claude:search" content="ドット絵の英会話ゲームの画面で、英文が声に合わせて黒くなる見せ方を、A〜Eの5つで切り替えて見くらべる1ページ。文は4つと、旅立ちの誓い1つ。下の帯で見せ方・文・速さを替え、▶でもう一度流す。">\n'
            '<style>\n' + rd('game.css') + rd('ui.css') + '</style></head>\n<body class="notranslate abroad micfab micfix"><div id="app" class="kui"><div id="sceneView"></div></div>\n'
            '<button id="micFab" type="button" aria-label="もういちど" class="img211 on live"><img alt="" class="mic211" src="' + uri('mic.png', 'image/png') + '"></button>\n<div id="bar"></div>\n'
            "<script>\nfunction el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}\n" + fit() + '\nwindow.KUI_DATA=' + js + ';\n' + rd('ui.js') + '</script></body></html>\n')
if __name__ == '__main__':
    h = build(); open(os.path.join(LAB, 'index.html'), 'w', encoding='utf-8').write(h); print('lab/kanpe-ui/index.html', len(h))
