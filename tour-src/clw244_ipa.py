# -*- coding: utf-8 -*-
"""タスク244: 聞き返された単語(言うはずだった単語)の発音記号の表を、生成ページごとに作る。
ページの自分の番の文(キー y・en・cue の文字列)に出る単語を集め、cmudict(ipa.py。211 と同じ)で発音記号にする。
cmudict に無い単語は表に入れない(ページ側は場面の単語表・合宿の辞書 ipaOf を見る)。表の形: {"slowly":"ˈsloʊli", ...}(/ は付けない)"""
import re, json
import ipa
PAT = re.compile(r'''(?<![A-Za-z0-9_$])["']?(?:y|en|cue)["']?\s*:\s*(?:"((?:[^"\\\n]|\\.)*)"|'((?:[^'\\\n]|\\.)*)')''')
MARK = "/*CLW244IPA*/{}"
def words(t):
    S = set()
    for a, b in PAT.findall(t):
        for w in re.findall(r"[A-Za-z][A-Za-z']*", a or b):
            k = re.sub(r"[^a-z']", "", w.lower()).strip("'")
            if len(k) >= 2: S.add(k)
    return S
def word(w):
    """ipa.word と同じ作り方。違いは1つだけ: 強勢のない語末などの IY0 を iː でなく i と書く(辞書でふつうの書き方。slowly → ˈsloʊli)"""
    w = re.sub(r"[^a-z']", '', w.lower())
    if w in ipa.X: return ipa.X[w]
    if w not in ipa._D: return None
    ph = [('IY_' if p == 'IY0' else p) for p in ipa._D[w][0]]
    save = ipa._D.get(w)
    ipa.M['IY_'] = 'i'
    try:
        ipa._D[w] = [ph]; return ipa.word(w)
    finally:
        ipa._D[w] = save; ipa.M.pop('IY_', None)
def table(t):
    D = {}
    for k in sorted(words(t)):
        v = word(k)
        if v: D[k] = v
    return D
def fill(t):
    if t.count(MARK) != 1: raise SystemExit('clw244: mark count %d' % t.count(MARK))
    D = table(t)
    return t.replace(MARK, json.dumps(D, ensure_ascii=False, separators=(',', ':'))), len(D)
