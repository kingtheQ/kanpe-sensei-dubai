# -*- coding: utf-8 -*-
# タスク135: 場面の「登場順」。声の重なり検査(原則3)と、声の割り当て(voice_data.py)が使う。
#
# 並べ方: 旅の順(羽田→ナイロビ→ドーハ→…→バンコク→羽田)に、国ごとの 到着→街/滞在→出発 の場所リスト(build.py の *ARR / *CITY / *DEP)を順に並べ、
# 各場所の場面(v)を並べる。割りこみ・友達の場面(SLOTS)は、その場所の前(at=enter)・後(at=after)・指定の場面の後(at=vid)に差す。
# 友達の「困りごと」「イベント」は、起きうる場所(keys)すべての位置に差す(どこで起きても前後の声が重ならないようにするため。同じ場面が複数回出てよい)。
# 旅の順に並ばない場面(英会話カフェ・合宿・ホテルの歌の場面など)は、前後を持たない1場面ずつとして扱う(isolated)。
TRIP = ['hnd', 'nbo', 'doh', 'rvn', 'ath', 'rom', 'zur', 'fra', 'lon', 'lis', 'nyc', 'hon', 'syd', 'sin', 'bkk']


def build(groups, slots, all_ids):
    """groups: {国: [(区分, [place, ...]), ...]}  slots: SLOTS のリスト  all_ids: 全場面ID(順不同でよい)
       返す: (chain, isolated)  chain=[(場面ID, 区分), ...](旅の順・重複あり) / isolated=[場面ID, ...]"""
    enter, after, avid = {}, {}, {}
    for s in slots:
        keys = s.get('keys') or [s.get('key')]
        at = s.get('at')
        if at == 'vid':
            avid.setdefault(s['key'], []).append(s['vid']); continue
        tgt = enter if at == 'enter' else after if at in ('after', 'song') else None   # タスク242: at='song'(歌の場面の終わり。ナイロビのロビー hsong)は、その場所の後ろに並べる
        if tgt is None: continue
        for k in keys:
            lst = tgt.setdefault(k, [])
            if s['vid'] not in lst: lst.append(s['vid'])
    chain = []
    def put(vid, grp):
        chain.append((vid, grp))
        for x in avid.get(vid, []): chain.append((x, grp))
    for c in TRIP:
        for gname, places in groups.get(c, []):
            grp = '%s:%s' % (c, gname)
            for p in places:
                for vid in enter.get(p['id'], []): put(vid, grp)
                for vid in p['v']: put(vid, grp)
                for vid in after.get(p['id'], []): put(vid, grp)
    placed = set(v for v, _ in chain)
    isolated = [v for v in all_ids if v not in placed]
    return chain, isolated
