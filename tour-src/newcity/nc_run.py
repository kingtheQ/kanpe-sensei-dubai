# -*- coding: utf-8 -*-
"""作業用の写しの中だけで動く部品: 台本(nckit)を、本編と同じ場面の形(D)に直す。"""
import json, os
import nckit
import window_data as W
from window_data import star, OT

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = open(os.path.join(HERE, 'NC_CODE'), encoding='utf-8').read().strip()
C = nckit.City(CODE, HERE)
LU = {'sp': 'lulu', 'who': 'ルル'}


def O(k, y, jp, card=None, ico=None, rep=None): return dict(k=k, y=star(y), jp=jp, card=card, ico=ico, rep=rep)


def T(n, njp, y, yjp, **kw):
    d = dict(n=n, njp=njp, y=star(y), yjp=yjp); d.update(kw); return d


def bgk(k): return 'nb_' + k
def art(s): return 'nc_%s_%s' % (s['id'], CODE)
def slot(p): return CODE + 'apt1' if p == 'apt1' else p


def pairs(s):
    out = []
    for i, t in enumerate(s['turns']):
        kw = {}
        if t['sp'] == 'lulu': kw['cx'] = dict(LU)
        elif t['sp']: kw['cx'] = dict(sp=t['sp'], who=C.people[t['sp']]['ja'])
        if t['rl'] and not t['ch']: kw['rl'] = [t['rl'], 'Lulu']
        if t['ch']:
            out.append(OT(t['n'], t['nj'], [O(o['k'], o['y'], o['yj'], o['label'], o['ico'], (o['r'], o['rj'])) for o in t['opts']], cards=1, fork={'tw': [_tw(t)]}, **kw))
        else: out.append(T(t['n'], t['nj'], t['y'], t['yj'], **kw))
    return out


def _tw(t):
    import re
    return max(re.findall(r"[a-z]+", t['opts'][0]['y'].lower()), key=len)


def scene(s):
    d = dict(id=C.vid(s['id']), who=C.people[s['who']]['ja'], bg=bgk(s['bg']), sp=s['who'], intro=s['intro'], pairs=pairs(s), words=s['words'], conv=1, flow2=1)
    return d


def add_base(D): D.extend(scene(s) for s in C.of('base', 'vol'))
def add_vol(D): pass   # もとの町と同じく、寄り道は add_base で一緒に足す
TODONLY = dict((C.vid(s['id']), s['tod']) for s in C.of('base', 'vol') if s['tod'])


def card_rows():
    r = []
    for s in C.of('base', 'vol', 'apt'):
        for i, t in enumerate(s['turns']):
            if t['ch']: r.append('%s:%d %s | %s' % (C.vid(s['id']), i, s['kind'], ' | '.join('%s=%s' % (o['k'], o['label']) for o in t['opts'])))
    return r


CARDS = [r for r in card_rows() if '_x_apt_' in r]
def apt_scenes(): return [dict(scene(s), art=art(s)) for s in C.of('apt')]


def _apt_places():
    p = C.places['apt1']
    return [dict(id=CODE + 'apt1', name=p['name'], ico=p['ico'], side='arr', parent='strain', x=32, y=90, anchor='空港', tip=list(p['tip']), v=[C.vid(s['id']) for s in C.of('apt') if s['place'] == 'apt1']),
            dict(id=CODE + 'apt2', name='出発前の出来事', ico='⏰', side='dep', parent='sgate', x=70, y=70, anchor='空港', tip=['出発の前', '係員に聞く'], v=[C.vid(s['id']) for s in C.aptq()])]


PLACES_APT = _apt_places()


def revisits():
    out = []
    for s in C.of('rv'):
        tn = [(('LU',) if t['sp'] == 'lulu' else ()) + (t['n'], t['nj'], t['y'], t['yj']) for t in s['turns']]
        out.append(dict(k=s['id'][3:], place=slot(s['place']), base=C.vid(s['base']), title=s['title'], intro=s['intro'], turns=tn))
    return out


REVISITS = revisits()


def feel():
    from grow1224_data import K, O as GO
    out = []
    for s in C.of('rv', 'fr', 'ev'):
        for i, t in enumerate(s['turns']):
            if not t['feel']: continue
            sid = {'fr_event': 'fr_hon_event', 'fr_trouble': 'fr_hon_trouble', 'fr_meet': 'fr_%s_meet' % CODE}.get(s['id'], C.vid(s['id']))
            out.append(dict(sid=sid, ti=i, opts=[K(o['fj']) if o.get('keep') else GO(o['k'], o['g'], o['fj'], o['y'], o['yj'], rep=(o['r'], o['rj'])) for o in t['feel']]))
    return out


def clumsy(): return [dict(sid=C.vid(k), ti=ti, rl=rl) for k, ti, rl in getattr(C.m, 'CLUMSY', [])]


def fins(): return dict((C.vid(s['id']), s['fin']) for s in C.sc if s['fin'] and not s['id'].startswith('fr_'))
def rules(): return dict((C.vid(s['id']), s['rule']) for s in C.sc if s['rule'])


def ev_arrive(D, ev):
    s = C.by['ev_dateline']
    ev(D, C.vid('ev_dateline'), C.people[s['who']]['ja'], bgk(s['bg']), s['who'], pairs(s), kind='short')


# ---------- 友達 ----------
F, V = C.m.FRIEND, C.m.VISITOR


def fr_over(G):
    BY = G['BY']; f, v = BY[CODE], BY['hon']
    f.update(name=F['name'], city=C.c['en'], host='sin')
    f['meet'] = dict(key='scafe', art=C.vid(C.by['fr_meet']['bg'] or 'cafe1'), bg=bgk(C.by['cafe1']['bg']), x=1000)
    f['meet']['art'] = C.vid('cafe1')
    v.update(name=V['name'], city=V['city'])
    v['tr'] = dict(keys=['simmig1', 'simmig2', 'squar', 'strain'], art=C.vid(V['trouble_at']), bg=bgk(C.by[V['trouble_at']]['bg']), who=V['trouble_who'], png=V['trouble_art'])
    v['evt'] = dict(keys=['scafe', 'sshop', 'shotel'], art=C.vid(V['event_at']), bg=bgk(C.by[V['event_at']]['bg']), x=1000)
    G['SIG'][CODE], G['ASK'][CODE], G['BYE_JP'][CODE], G['REACT'][CODE] = F['sig'], F['ask'], F['bye_jp'], F['react']
    G['FR19_CHIN'][CODE] = F['head']
    G['CHAT'][CODE] = F['chat']
    G['CHAT']['hon'] = dict(V['chat'])
    if V.get('sig'): G['SIG']['hon'] = V['sig']
    if V.get('head'): G['FR19_CHIN']['hon'] = V['head']


def _optf(o): return O(o['k'], o['y'], o['yj'], rep=(o['r'], o['rj']))


def fr_fix(D):
    """本編の部品が作った友達の場面を、この町の台本に入れ替える"""
    by = dict((d['id'], d) for d in D)
    m = by['fr_%s_meet' % CODE]; s = C.by['fr_meet']
    last = m['pairs'][-1]
    for o in last['opts']:
        if o['k'] == 'nice': o['y'], o['jp'] = star(F['nice'][0]), F['nice'][1]
    m['pairs'] = pairs(s) + [last]
    t = by['fr_hon_trouble']; s = C.by['fr_trouble']['turns'][0]
    t['who'] = V['trouble_who']
    t['pairs'] = [OT(s['n'], s['nj'], [W.O(o['k'], o['y'], o['yj'], rep=(o['r'], o['rj'])) for o in s['opts']])]
    e = by['fr_hon_event']; e['who'] = V['name']; e['pairs'] = pairs(C.by['fr_event'])
    for d in (m, t, e): d['sfix'] = None; d.pop('sfix')


def letters(G):
    G['PERSONA'][CODE] = F['persona'] + ' Signature line, to say once: "%s"' % F['sig'][0]
    G['FRONT'][CODE] = C.m.FRONT_LETTER
    if V.get('persona'): G['PERSONA']['hon'] = V['persona']


# ---------- 表 ----------
def tab(name): return getattr(C.m, name)
