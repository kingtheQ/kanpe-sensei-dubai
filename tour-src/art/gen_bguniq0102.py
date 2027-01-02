# -*- coding: utf-8 -*-
"""2027-01-02 キング「背景の使い回しを全部なくしてください」「背景の絵はおちゃが作るので、クロードは仕組みだけ担当してください。」
場所ごとの背景の置き場(スロット)。絵が届いたら、決まった名前で tour/assets/art/ に置いて python3 tour-src/build.py を回すだけで、その場面に入る。
  ・絵のファイルが無いスロットは何もしない(場面は今までの絵のまま。ページの中身も変わらない)
  ・スロットの一覧と人物の立ち位置: art/bguniq0102/slots.py(PIL なしで読める)
  ・クロが描いた下描き(使うかはキングが決める): art/bguniq0102/draft/。ゲームには入っていない
使い方(tour-src/ の1つ上で):
  python3 tour-src/art/gen_bguniq0102.py            … スロットの一覧と、絵が入っている数
  python3 tour-src/art/gen_bguniq0102.py check      … 置いた絵の点検(大きさ・粒・色数・平らさ・暗い点)
  python3 tour-src/art/gen_bguniq0102.py put [名前か都市..]  … 下描きを tour/assets/art/ へ写す(見比べ用)
  python3 tour-src/art/gen_bguniq0102.py strips [名前か都市..] … 置いた絵に、重ねる板・動き(発車標の点滅など)だけを足す
  python3 tour-src/art/gen_bguniq0102.py unput [名前か都市..] … 写した下描きだけを外す(おちゃの絵は消さない)
置き方は gen_citybg1223.py と同じ(キング298px・足もと y=905)。台詞・進行・記録・人物の登録は変えない。"""
import filecmp, glob, importlib, importlib.util, os, re, shutil, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'bguniq0102'); DRAFT = os.path.join(D, 'draft')
ASSETS = os.path.abspath(os.path.join(HERE, '..', '..', 'tour', 'assets', 'art'))
def _load(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
g = _load('gen_citybg1223_u', os.path.join(HERE, 'gen_citybg1223.py')); g.OUT.clear(); g.MAP.clear()      # S() だけ借りる(表はべつに持つ)
SLOTS = []      # dict(key, bg, vids, js, late, strips, city, k)
def U(key, bg, vids, kx, npc, strips=None, **k):
    """立ち位置を新しく決めたスロット"""
    g.S(key, bg, vids, kx, npc, **k); j = g.OUT.pop()
    SLOTS.append(dict(key=key, bg=bg + '-bit.png', vids=vids.split(), js=j, late=False, strips=strips or [], kx=kx, npc=npc, k=k))
def V(key, bg, vids, like, **ov):
    """今の絵と同じ立ち位置のまま、背景だけ替えるスロット(like=今の ART のキー)。ov=立ち位置などの上書き"""
    SLOTS.append(dict(key=key, bg=bg + '-bit.png', vids=vids.split(), js=None, late=True, strips=[], like=like, ov=ov))
_sl = _load('bguniq0102_slots', os.path.join(D, 'slots.py')); DOC = _sl.DOC
_ly = _load('bguniq0102_lay', os.path.join(D, 'lay.py')); LAY = _ly.LAY      # 窓・動くもの・滝の重ね順
for _f in _sl.CITIES:
    _n = len(SLOTS); _f(U, V)
    for _q in SLOTS[_n:]: _q['city'] = _f.__name__
def on(q, assets=None): return os.path.exists(os.path.join(assets or ASSETS, q['bg']))
def active(assets=None): return dict((v, q['key']) for q in SLOTS if on(q, assets) for v in q['vids'])
def lay(q, assets=None):
    """このスロットの重ね順。素材が1つでも無ければ空(静止画のまま)"""
    L = LAY.get(q['key'], []); a = assets or ASSETS
    return L if L and all(os.path.exists(os.path.join(a, f)) for f in _ly.files(L)) else []
def _js(q, assets):
    L = lay(q, assets)
    if L: return q['js'].replace(",mode:'wide'", ",mode:'wide',lay:" + g.js(L), 1)
    st = [s for s in q['strips'] if os.path.exists(os.path.join(assets, s['img']))]      # 点滅する板などの重ねは、その素材もある時だけ
    return q['js'].replace(",mode:'wide'", ",mode:'wide',strips:" + g.js(st), 1) if st else q['js']
def _ov(q, a):
    L = lay(q, a); o = ['lay:' + g.js(L)] if L else []
    st = (q.get('ov') or {}).get('staff'); h = 'ART.%s.hall' % q['like']
    if st: o.append('hall:Object.assign({},%s,{bubble:{x:%d,y:%d},staff:Object.assign({},%s.staff,%s)})' % (h, st['x'] - 20, st['by'] - 340, h, g.js(st)))      # 係員だけを、この絵の床へ動かす
    return ','.join(o)
def fill(t, assets=None):
    """art.js の印2つを、絵があるスロットの結びに置きかえる(1枚も無ければ印の行ごと消える)"""
    a = assets or ASSETS; Q = [q for q in SLOTS if on(q, a)]; A = ''.join(_js(q, a) + '\n' for q in Q if not q['late']); B = ''
    if Q:
        B = ''.join("if(ART.%s)ART.%s=Object.assign({},ART.%s,{bg:'%s',strips:[]%s});\n" % (q['like'], q['key'], q['like'], q['bg'], ',' + _ov(q, a) if _ov(q, a) else '') for q in Q if q['late'])
        B += 'var BGUNIQ0102=' + g.js(dict((v, q['key']) for q in Q for v in q['vids'] if '_x_apt_' not in v)) + ';   /* 空港の寄り道の場面は build.py の apt_patch に渡す */\n'
        B += "if(typeof artIdFor==='function')(function(){var o=artIdFor;artIdFor=function(S){var v=String(S&&S.vid||'');return Object.prototype.hasOwnProperty.call(BGUNIQ0102,v)&&ART[BGUNIQ0102[v]]?BGUNIQ0102[v]:o(S)}})();\n"
    for m, s in (('A', A), ('B', B)):
        t, n = re.subn(r'/\*BGUNIQ0102%s [^\n]*\*/\n' % m, lambda _: s, t); assert n == 1, 'art.js の印 BGUNIQ0102%s が %d 個' % (m, n)
    return t
def pick(a): return [q for q in SLOTS if not a or q['city'] in a or q['bg'] in a or q['bg'][:-8] in a or q['key'] in a]
def draw(only=None):
    """下描きを描き直す(draft/ へ)"""
    import pxl
    for p in sorted(glob.glob(os.path.join(D, '*.py'))):
        c = os.path.basename(p)[:-3]
        if c in ('pxl', 'metric', 'sheet', 'slots') or only and c not in only: continue
        m = importlib.import_module(c)
        for n, f in getattr(m, 'IMG', {}).items(): s = pxl.C(seed=11); f(s); s.save(os.path.join(DRAFT, n + '-bit.png'))
        for n, f in getattr(m, 'STRIPS', {}).items(): f().save(os.path.join(DRAFT, n))
if __name__ == '__main__':
    cmd, a = (sys.argv[1] if len(sys.argv) > 1 else ''), sys.argv[2:]
    if cmd == 'draw': sys.path.insert(0, D); draw(a)
    elif cmd in ('put', 'unput', 'strips'):
        n = 0
        for q in pick(a):
            for f in ([] if cmd == 'strips' else [q['bg']]) + [s['img'] for s in q['strips']]:
                if cmd == 'strips' and not on(q): continue
                s, d = os.path.join(DRAFT, f), os.path.join(ASSETS, f)
                if cmd != 'unput' and os.path.exists(s) and not os.path.exists(d): shutil.copy(s, d); n += 1
                if cmd == 'unput' and os.path.exists(s) and os.path.exists(d) and filecmp.cmp(s, d, False): os.remove(d); n += 1
        print(cmd, n, 'ファイル')
    elif cmd == 'check':
        sys.path.insert(0, D); import metric
        bad = 0
        for q in pick(a):
            if on(q): ng = metric.verdict(os.path.join(ASSETS, q['bg'])); bad += bool(ng); print('NG' if ng else 'OK', q['bg'], ng or '')
        sys.exit(1 if bad else 0)
    print('スロット', len(SLOTS), '枚・', sum(len(q['vids']) for q in SLOTS), '場面 / 絵が入っている', sum(on(q) for q in SLOTS), '枚 / 下描きがある', sum(os.path.exists(os.path.join(DRAFT, q['bg'])) for q in SLOTS), '枚')
