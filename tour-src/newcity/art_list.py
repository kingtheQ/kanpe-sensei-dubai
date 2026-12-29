# -*- coding: utf-8 -*-
"""おちゃに渡す絵の一覧を作る: art_list.py 町... → 標準出力(Markdown)。背景・人物・ホテルの部屋を、都市ごと・場面ごとに"""
import sys
sys.dont_write_bytecode = True
import nckit
SEC = [('到着', ['simmig1', 'simmig2', 'squar', 'strain', 'slounge', 'apt1']), ('街の必須', ['scafe', 'sshop', 'shotel']), ('街の寄り道', ['sharbour', 'sbridge', 'sbondi']), ('出発', ['scheck', 'sexit', 'sgate', 'strs'])]
def run(code):
    C = nckit.City(code); m = C.m; pg = C.c['page']; o = []
    n = nckit.counts(C)
    o += ['# %s の絵の一覧(2026-12-29)' % C.c['ja'], '', '背景 %d枚、人物 %d人、友達1人、先生2人、友達の再会・チャット用の顔1つ、単語カード %d枚。いまの試作は、背景=名前入りの無地、人物=ほかの絵の借り物。' % (len(C.bgs), len(C.people), len(m.WORDS)), '']
    tail = getattr(m, 'ART_HOTEL', None)
    room = [(k, b) for k, b in C.bgs.items() if b['zone'] == 'private']
    o += ['## ホテルの部屋(実在の部屋を元に)', ''] + ['- **%s**(`%s-nc-%s.png`): %s' % (b['ja'], pg, k, b['look']) for k, b in room] + ['']
    done, dp = set(), set()
    for name, slots in SEC:
        o += ['## ' + name, '']
        for s in slots:
            o += ['### %s' % C.places[s]['name']]
            for x in [x for x in C.of('base', 'vol', 'apt', 'ev') if x['place'] == s]:
                b = C.bgs[x['bg']]; who = [x['who']] + [t['sp'] for t in x['turns'] if t['sp'] and t['sp'] not in ('lulu', x['who'])]
                o.append('- 場面 `%s`' % C.vid(x['id']))
                o.append('  - 背景 `%s-nc-%s.png` %s%s' % (pg, x['bg'], b['ja'], '(上と同じ)' if x['bg'] in done else ': ' + b['look'])); done.add(x['bg'])
                for w in dict.fromkeys(who):
                    q = C.people[w]; o.append('  - 人物 `%s` %s%s' % (w, q['ja'], '(上と同じ)' if w in dp else ': %s。人柄: %s' % (q['look'], q['mood']))); dp.add(w)
            o.append('')
    f = m.FRIEND; v = m.VISITOR
    o += ['## 友達・先生', '', '- この町の友達 **%s**: %s' % (f['name'], f['look']), '- 遊びに来ている友達 **%s**(%sの友達と同じ絵)' % (v['name'], v['city'])]
    rest = [k for k in C.bgs if k not in done]
    for g in 'fm': t = m.TEACHERS[g]; o.append('- 先生 **%s**(%s・%s出身): %s' % (t['name'], '女' if g == 'f' else '男', t['from'], t['trait']))
    if rest: o += ['- 友達と会う場所などの背景: ' + ' / '.join('`%s-nc-%s.png` %s: %s' % (pg, k, C.bgs[k]['ja'], C.bgs[k]['look']) for k in rest)]
    rp = [k for k in C.people if k not in dp]
    if rp: o += ['- 2回目の場面だけに出る人物: ' + ' / '.join('`%s` %s: %s' % (k, C.people[k]['ja'], C.people[k]['look']) for k in rp)]
    o += ['- 英会話カフェの教室の背景1枚、町の地図1枚', '', '## 単語カード(%d枚)' % len(m.WORDS), '', '、'.join('%s(%s)' % (w[0], w[4]) for w in m.WORDS), '']
    return '\n'.join(o)
if __name__ == '__main__':
    print('\n\n'.join(run(c) for c in sys.argv[1:]))
