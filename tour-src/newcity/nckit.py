# -*- coding: utf-8 -*-
"""新しい都市の台本(<町>.txt)と設定(<町>.py)を読む部品。書き方は README.md。
行の頭の印:
 === 場面id @場所 %話し手 #背景 [種類] [~時間帯 mden] [^元の場面] [| 再訪の題名]
 i 導入文(日本語)      N 相手 ;; 訳      K キング ;; 訳      @lulu / @話し手 相手(別の人) ;; 訳
 ? 相手 ;; 訳 (選ぶ番)  > key | Label | 絵文字 | キング ;; 訳 => 返事 ;; 訳
 ~ keep | 日本語   /   ~ key | step・wow・base・koko | 日本語 | キング ;; 訳 => 返事 ;; 訳   (直前の K の番に足す、気持ちのカード)
 & ルルの一言(直前の番のあと)     ! 締めの一言     w 語=意味, ...     r 場面の終わりの決まり(日本語)"""
import importlib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SLOTS = {'arr': ['simmig1', 'simmig2', 'squar', 'strain'], 'city': ['scafe', 'sshop', 'shotel'], 'dep': ['scheck', 'sexit', 'sgate'],
         'opt': ['slounge', 'sharbour', 'sbridge', 'sbondi', 'strs'], 'apt': ['apt1']}
SLOT_IDS = [s for k in ('arr', 'city', 'dep', 'opt', 'apt') for s in SLOTS[k]]
NEED = ['immig1', 'immig2', 'quarantine1', 'train1', 'cafe1', 'shop1', 'hotel1', 'dep_checkin1', 'dep_exit1', 'dep_gate1', 'ev_dateline', 'x_apt_queue', 'fr_meet', 'fr_trouble', 'fr_event']
FIRST = {'simmig1': 'immig1', 'simmig2': 'immig2', 'squar': 'quarantine1', 'strain': 'train1', 'scafe': 'cafe1', 'sshop': 'shop1', 'shotel': 'hotel1',
         'scheck': 'dep_checkin1', 'sexit': 'dep_exit1', 'sgate': 'dep_gate1'}


class Bad(Exception): pass


def kan(s):
    """日本語の中の1〜99を漢数字に(空港の寄り道の場面は、数字を出さない決まり)"""
    K = '〇一二三四五六七八九'
    def f(m):
        n = int(m.group(0).translate(str.maketrans('０１２３４５６７８９', '0123456789')))
        return m.group(0) if n > 99 else (('' if n // 10 < 2 else K[n // 10]) + ('十' if n > 9 else '') + (K[n % 10] if n % 10 or n == 0 else ''))
    return re.sub(r'[0-9０-９]+', f, s)


def _two(s, where):
    a = s.split(';;')
    if len(a) != 2: raise Bad('%s: 「英語 ;; 日本語」の形ではない: %s' % (where, s[:70]))
    a = [x.strip() for x in a]
    if not a[0] or not a[1]: raise Bad('%s: 片方が空: %s' % (where, s[:70]))
    return a


def parse(text, name='台本'):
    out, cur, turn = [], None, None
    for no, raw in enumerate(text.split('\n'), 1):
        ln = raw.strip(); w = '%s %d行' % (name, no)
        if not ln or ln.startswith('#'): continue
        if ln.startswith('==='):
            head = ln[3:].strip(); title = None
            if '|' in head: head, title = [x.strip() for x in head.split('|', 1)]
            t = head.split()
            cur = dict(id=t[0], place=None, who=None, bg=None, kind='chat', tod=None, base=None, title=title, intro='', turns=[], words=[], fin=None, rule=None, line=no)
            for x in t[1:]:
                k = {'@': 'place', '%': 'who', '#': 'bg', '~': 'tod', '^': 'base'}.get(x[0])
                if k: cur[k] = x[1:]
                else: cur['kind'] = x
            out.append(cur); turn = None; continue
        if cur is None: raise Bad(w + ': 場面の前に行がある')
        if ln.startswith('i '): cur['intro'] = ln[2:].strip(); continue
        if ln.startswith('! '): cur['fin'] = ln[2:].strip(); continue
        if ln.startswith('r '): cur['rule'] = ln[2:].strip(); continue
        if ln.startswith('w '):
            for x in ln[2:].split(','):
                a = x.split('=')
                if len(a) != 2: raise Bad(w + ': 語=意味 の形ではない ' + x)
                cur['words'].append((a[0].strip(), a[1].strip()))
            continue
        if ln[:2] in ('N ', '? ') or ln[0] == '@':
            sp = None
            if ln[0] == '@':
                sp, rest = ln[1:].split(' ', 1)
            else: rest = ln[2:]
            en, ja = _two(rest, w)
            turn = dict(n=en, nj=ja, sp=sp, ch=ln[0] == '?', opts=[], feel=[], rl=None, y=None, yj=None)
            cur['turns'].append(turn); continue
        if turn is None: raise Bad(w + ': 相手の行の前に ' + ln[:20])
        if ln.startswith('K '):
            if turn['y'] or turn['ch']: raise Bad(w + ': K が2つ、または ? の番に K')
            turn['y'], turn['yj'] = _two(ln[2:], w); continue
        if ln.startswith('> '):
            p = [x.strip() for x in ln[2:].split('|')]
            if len(p) != 4 or '=>' not in p[3]: raise Bad(w + ': > の形')
            a, b = p[3].split('=>'); y = _two(a, w); r = _two(b, w)
            turn['ch'] = True
            turn['opts'].append(dict(k=p[0], label=p[1], ico=p[2], y=y[0], yj=y[1], r=r[0], rj=r[1])); continue
        if ln.startswith('~ '):
            p = [x.strip() for x in ln[2:].split('|')]
            if p[0] == 'keep': turn['feel'].append(dict(keep=True, fj=p[1])); continue
            if len(p) != 4 or '=>' not in p[3]: raise Bad(w + ': ~ の形')
            a, b = p[3].split('=>'); y = _two(a, w); r = _two(b, w)
            turn['feel'].append(dict(k=p[0], g=p[1], fj=p[2], y=y[0], yj=y[1], r=r[0], rj=r[1])); continue
        if ln.startswith('& '): turn['rl'] = ln[2:].strip(); continue
        raise Bad(w + ': 読めない行 ' + ln[:40])
    for s in out:
        if s['id'].startswith('x_apt_'):
            s['intro'] = kan(s['intro'])
            for t in s['turns']:
                for k in ('nj', 'yj'): t[k] = kan(t[k]) if t[k] else t[k]
                for o in t['opts']: o['yj'], o['rj'] = kan(o['yj']), kan(o['rj'])
    return out


class City:
    def __init__(self, code, here=HERE):
        import sys
        if here not in sys.path: sys.path.insert(0, here)
        self.m = importlib.import_module('nc_' + code)
        self.c = self.m.CITY; self.code = code
        self.places, self.people, self.bgs = self.m.PLACES, self.m.PEOPLE, self.m.BGS
        self.sc = parse(open(os.path.join(here, 'nc_%s.txt' % code), encoding='utf-8').read(), code)
        self.by = dict((s['id'], s) for s in self.sc)
        self.check()

    def vid(self, s): return '%s_%s' % (self.code, s) if not s.startswith('fr_') else s

    def group(self, s):
        i = s['id']
        if i in ('fr_meet', 'fr_trouble', 'fr_event'): return 'fr'
        if i == 'ev_dateline': return 'ev'
        if i.startswith('rv_'): return 'rv'
        if i.startswith('x_apt_'): return 'apt'
        if i.startswith('x_'): return 'vol'
        return 'base'

    def of(self, *g): return [s for s in self.sc if self.group(s) in g]

    def at(self, place): return [s for s in self.sc if s['place'] == place and self.group(s) in ('base', 'vol')]

    def aptq(self): return [s for s in self.of('apt') if s['place'] != 'apt1']

    def person(self, k):
        if k in self.people: return self.people[k]
        raise Bad('話し手がない: %s' % k)

    def check(self):
        E = []
        ids = [s['id'] for s in self.sc]
        for i in set(ids):
            if ids.count(i) > 1: E.append('場面が2回: ' + i)
        for i in NEED:
            if i not in self.by: E.append('必須の場面がない: ' + i)
        for p in SLOT_IDS:
            if p not in self.places: E.append('場所の設定がない: ' + p)
        for s in self.sc:
            g = self.group(s); w = s['id']
            if g not in ('fr', 'rv') and s['place'] not in SLOT_IDS: E.append(w + ': 場所 ' + str(s['place']))
            if g not in ('fr',):
                if g != 'rv' and s['who'] not in self.people: E.append(w + ': 話し手 ' + str(s['who']))
                if g != 'rv' and s['bg'] not in self.bgs: E.append(w + ': 背景 ' + str(s['bg']))
            if g == 'rv':
                if s['base'] not in self.by: E.append(w + ': 元の場面 ' + str(s['base']))
                elif s['place'] not in (self.by[s['base']]['place'], 'apt1'): E.append(w + ': 元の場面と場所がちがう')
                if not s['title']: E.append(w + ': 題名')
            if not s['intro'] and g not in ('fr', 'ev'): E.append(w + ': 導入文')
            n = len(s['turns'])
            if g in ('base', 'vol', 'apt') and n != 5: E.append('%s: 往復が%d(5にする)' % (w, n))
            if g == 'rv' and not 4 <= n <= 6: E.append('%s: 往復が%d' % (w, n))
            nch = sum(1 for t in s['turns'] if t['ch'])
            if g in ('base', 'vol', 'apt') and nch != 1: E.append('%s: 選ぶ番が%d(1にする)' % (w, nch))
            if g in ('base', 'vol', 'apt') and len(s['words']) != 5: E.append('%s: 語が%d(5にする)' % (w, len(s['words'])))
            nf = sum(1 for t in s['turns'] if t['feel'])
            if nf > 1 or (nf and nch): E.append(w + ': 気持ちのカードは1か所、選ぶ番のある場面には置かない')
            for i, t in enumerate(s['turns']):
                if t['ch']:
                    if not (len(t['opts']) == 2 or (g == 'fr' and len(t['opts']) == 3)): E.append('%s: 選ぶカードの数' % w)
                    if i == n - 1 and g != 'fr': E.append(w + ': 最後の番が選ぶ番')
                elif not t['y']: E.append('%s: %d番目に K がない' % (w, i + 1))
                if t['sp'] and t['sp'] != 'lulu' and t['sp'] not in self.people: E.append('%s: 話し手 %s' % (w, t['sp']))
                for x in [t['n'], t['y'] or '', t['rl'] or ''] + [o['y'] for o in t['opts']] + [o['r'] for o in t['opts']] + [o.get('y', '') for o in t['feel']] + [o.get('r', '') for o in t['feel']]:
                    if re.search(r'[0-9０-９]', x): E.append('%s: 数字 %s' % (w, x))
                    if re.search(r'[ぁ-んァ-ヶ一-龠]', x): E.append('%s: 英語の行に日本語 %s' % (w, x))
                    if '—' in x or '–' in x: E.append('%s: ダッシュ %s' % (w, x))
                    if re.search(r'\b(beer|wine|cocktail|whisky|rum|vodka|tequila|pisco|sangria|bourbon|politic\w*|president|cheap(er|est)?|expensive|dollars?|euros?|soles)\b', x, re.I): E.append('%s: 使わない語 %s' % (w, x))
                for x in [t['y'] or ''] + [o['y'] for o in t['opts']] + [o.get('y', '') for o in t['feel']]:
                    if len(x.split()) > 13: E.append('%s: キングの文が長い(%d語) %s' % (w, len(x.split()), x))
                if len(t['n'].split()) > 26: E.append('%s: 相手の文が長い %s' % (w, t['n']))
            if s['fin'] and len(s['fin'].split()) > 3: E.append('%s: 締めは3語まで %s' % (w, s['fin']))
        # 同じ文は1回だけ(4語以上の文)
        seen = {}
        for s in self.sc:
            for t in s['turns']:
                for x in [t['n'], t['y'] or '']+[o['y'] for o in t['opts']]+[o['r'] for o in t['opts']]:
                    for q in re.findall(r"[^.!?]+[.!?]", x):
                        k = re.sub(r'[^a-z ]', '', q.lower()).strip()
                        if len(k.split()) >= 5:
                            if k in seen: E.append('同じ文が2回: %s / %s「%s」' % (seen[k], s['id'], q.strip()))
                            else: seen[k] = s['id']
        if E: raise Bad('%s の台本に直す所が %d:\n  ' % (self.code, len(E)) + '\n  '.join(E))


def counts(C):
    n = dict((g, len(C.of(g))) for g in ('base', 'vol', 'apt', 'ev', 'rv', 'fr'))
    n['turns'] = sum(len(s['turns']) for s in C.sc)
    return n


if __name__ == '__main__':
    import sys
    try: c = City(sys.argv[1]); print('台本OK', counts(c), '話し手', len(c.people), '背景', len(c.bgs))
    except Bad as e: print(e); sys.exit(1)
