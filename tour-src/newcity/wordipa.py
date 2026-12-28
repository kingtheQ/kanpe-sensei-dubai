# -*- coding: utf-8 -*-
"""単語カードの発音記号(本編と同じ cmudict から)。本編の表にある語は、その表が先"""
import cmudict
D = cmudict.dict()
M = dict(AA='ɑː', AE='æ', AH='ə', AO='ɔː', AW='aʊ', AY='aɪ', B='b', CH='tʃ', D='d', DH='ð', EH='e', ER='ɚ', EY='eɪ', F='f', G='ɡ', HH='h', IH='ɪ', IY='iː', JH='dʒ', K='k', L='l', M='m', N='n', NG='ŋ',
         OW='oʊ', OY='ɔɪ', P='p', R='r', S='s', SH='ʃ', T='t', TH='θ', UH='ʊ', UW='uː', V='v', W='w', Y='j', Z='z', ZH='ʒ')
V = {'AA', 'AE', 'AH', 'AO', 'AW', 'AY', 'EH', 'ER', 'EY', 'IH', 'IY', 'OW', 'OY', 'UH', 'UW'}
ON = {'P R', 'P L', 'B R', 'B L', 'T R', 'D R', 'K R', 'K L', 'G R', 'G L', 'F R', 'F L', 'TH R', 'S P', 'S T', 'S K', 'S L', 'S M', 'S N', 'S W', 'SH R', 'T W', 'K W', 'S T R', 'S P R', 'S K R', 'S P L', 'S K W', 'HH Y', 'M Y', 'K Y', 'P Y', 'B Y', 'F Y'}
EXTRA = {'goosebumps': 'ˈɡuːsbʌmps', 'dustpan': 'ˈdʌstpæn', 'candlestick': 'ˈkændlstɪk'}


def one(w):
    if w in EXTRA: return EXTRA[w]
    ph = D.get(w)
    if not ph: raise SystemExit('発音記号がない語: ' + w)
    ph = ph[0]; nv = sum(1 for p in ph if p[:-1] in V and p[-1].isdigit())
    out = []; cons = []
    for p in ph:
        b = p[:-1] if p[-1].isdigit() else p
        if b in V and p[-1].isdigit():
            st = p[-1]
            mark = ('ˈ' if st == '1' else 'ˌ' if st == '2' else '') if nv > 1 else ''
            if mark:
                k = len(cons)
                for j in range(len(cons) + 1):
                    if not out or len(cons) - j <= 1 or ' '.join(cons[j:]) in ON: k = j; break
                    k = len(cons)
                if not out: k = 0
                out += [M[x] for x in cons[:k]] + [mark] + [M[x] for x in cons[k:]]
            else: out += [M[x] for x in cons]
            cons = []
            sym = M[b]
            if b == 'AH' and st != '0': sym = 'ʌ'
            if b == 'ER' and st != '0': sym = 'ɜː'
            out.append(sym)
        else: cons.append(b)
    return ''.join(out + [M[x] for x in cons])


def ipa(w): return ' '.join(one(x) for x in w.lower().replace('-', ' ').replace("'", '').split())
