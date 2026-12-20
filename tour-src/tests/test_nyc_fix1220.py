# -*- coding: utf-8 -*-
"""2026-12-20 キングの依頼(ニューヨークの直しと地図の項目)の恒常テスト。ブラウザなし。使い方: python3 -I -B tour-src/tests/test_nyc_fix1220.py
  G. ゴスペル: 会話(nyc_x_gospel)のあとに聖歌隊の歌。曲は2つ(パブリックドメイン)・音はコードで作った自作の mp3・歌詞と曲名は英語だけ・数字なし・
     歌詞の時刻は前から順・ニューヨークのページに入り、会話の終わりから歌の▶へ進む・地図へ出るとき/ほかの場面のときは歌の音を止める
  M. 地図の項目は「行ける場所」だけ: 出発前の出来事(apt_data.MERGE)は地図の丸にせず、起きる場所の▶(ハブ)に入る。地図の枠(EXT)は丸があったときと同じ。
     場所でない名前(〜めぐり・〜に会う・駅に着く・アプリ・夜・切符など)を地図の札に使わない
"""
import os, re, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'tour-src')); sys.dont_write_bytecode = True
ng = []
def chk(name, ok, info=''):
    if not ok: ng.append(name)
    print(('OK  ' if ok else 'NG  ') + name + ('' if ok else ' ' + str(info)[:300]))
def rd(p): return open(os.path.join(ROOT, p), encoding='utf-8').read()

# ---- G ゴスペル ----
import gospel1220_data as GD
T = GD.table()
chk('G1 曲は2つ(Amazing Grace / When the Saints Go Marching In)', [s['name'] for s in T['songs']] == ['Amazing Grace', 'When the Saints Go Marching In'])
txt = [T['ask'], T['sing'], T['stop'], T['leave']] + [s['name'] for s in T['songs']] + [w for s in T['songs'] for L in s['lines'] for _, w in L['syl']]
chk('G2 画面に出す文字は英語だけ(日本語なし)', not any(re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', t) for t in txt))
chk('G2 歌詞に数字なし・「復習」「テスト」「測定」なし', not any(re.search(r'\d', t) for t in txt) and not re.search('復習|テスト|測定', json.dumps(T, ensure_ascii=False)))
okt = True
for s in T['songs']:
    prev = -1
    for L in s['lines']:
        if not (L['a'] <= L['syl'][0][0] < L['b']): okt = False
        for t, w in L['syl']:
            if t <= prev: okt = False
            prev = t
    if not (s['lines'][-1]['b'] < s['dur'] < 120): okt = False
chk('G3 歌詞の時刻は前から順・曲の長さの中', okt)
chk('G3 小節の数と和音の数がそろう(旋律の拍の数え)', GD.check())
for s in GD.SONGS:
    p = os.path.join(ROOT, 'tour', 'assets', 'song', 'gospel', s['file'])
    chk('G4 音のファイル %s がある(コードで作った自作・100KB以上)' % s['file'], os.path.isfile(p) and os.path.getsize(p) > 100000)
gen = rd('tour-src/gospel1220_gen.py')
chk('G4 音の作り方に録音・外の音の読みこみがない(numpy で合成して ffmpeg で mp3 にするだけ)', not re.search(r'\.(wav|mp3|ogg|flac)[\'"]\s*\)|soundfile|librosa|urllib|requests', gen.split("def main")[0]))
dd = rd('tour-src/gospel1220_data.py')
chk('G5 出典とライセンス(パブリックドメイン)の記録がある', 'loc.gov' in dd and 'umcdiscipleship.org' in dd and 'パブリックドメイン' in dd and '録音・サンプル・他人の編曲は使っていない' in dd)
ny = rd('tour/newyork/index.html')
chk('G6 ニューヨークのページに歌の部品と表が入っている', 'var GOS1220={' in ny and 'amazing-grace.mp3' in ny and 'window.__gos1220Start=' in ny)
chk('G6 教会の会話が終わると歌の▶へ(ほかの場面は今までどおり地図へ)', "if(S.vid==='nyc_x_gospel'&&window.__gos1220Start){window.__gos1220Start(S,function(){showMap()});return}" in ny)
chk('G6 地図へ出る・ほかの場面が始まるときは歌の音を止める', "if(typeof gos1220Off==='function')gos1220Off();if(typeof FT!=='undefined'&&FT.exit())return;showMap()" in ny and "if(typeof gos1220Off==='function')gos1220Off();var d=DLG[vid];" in ny)
js = rd('tour-src/gospel1220.js')
chk('G7 採点・マイク・保存につながない(SpeechRecognition・storeSave・save.を使わない)', not re.search(r'SpeechRecognition|storeSave|save\.|localStorage\.setItem', js))
others = [p for p in os.listdir(os.path.join(ROOT, 'tour')) if os.path.isfile(os.path.join(ROOT, 'tour', p, 'index.html')) and p != 'newyork']
chk('G8 ほかの都市のページには入れない', not any('var GOS1220=' in rd('tour/%s/index.html' % p) for p in others))

# ---- M 地図の項目 ----
import apt_data, onemap_data
for code, d in sorted(apt_data.MERGE.items()):
    c = [k for k in apt_data.CODES if code.startswith(k)][0]; pg = apt_data.PAGE[c]
    h = rd('tour/%s/index.html' % pg)
    spot_ids = [s['id'] for city, _ in onemap_data.PAGES[pg] for s in onemap_data.SPOTS[city]]
    ev = [p for p in apt_data.city(c).PLACES if p['id'] == code][0]['v']
    chk('M1 %s(%s)は地図の丸にせず、%s の▶に入る' % (code, [p['name'] for p in apt_data.city(c).PLACES if p['id'] == code][0], d['into']),
        code not in spot_ids and d['into'] in spot_ids and code not in [p['id'] for p in apt_data.places(c)] and all(v in json.dumps(apt_data.merges(c)) for v in ev) and 'var MG=' in h)
    chk('M1 %s の▶の英文に日本語がない' % code, not re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', d.get('main', '') + d['ev'] + d.get('en', '')))
chk('M2 地図の枠: 丸をなくした所も枠に入る(EXT)', all(onemap_data.EXT.get(city) for pg in set(apt_data.PAGE.values()) for city, _ in onemap_data.PAGES[pg] if apt_data.gone_spots(pg)))
om = rd('tour-src/onemap.js')
chk('M2 onemap.js の view が EXT を枠に入れる', 'st.m.ext.forEach' in om)
b = rd('tour-src/build.py')
names = re.findall(r"place\('([a-z0-9]+)', '([^']*)'", b)
names += [(p['id'], p['name']) for c in apt_data.CODES for p in apt_data.city(c).PLACES if p['id'] not in apt_data.MERGE]
BAD = r'めぐり|に会う|に着く|アプリ|^夜景$|静かな夜|^フレド$|切符$|払い戻し$|払いもどし$|返却$|へ$|^サファリ$|^タクシー$|二階建てバス|^トナカイ$|^ゴスペル$|^搭乗$|をえらぶ|^達人賢者$|ホテルの夜|ホテルの朝|ゲートの変更|ホームの変更|出発前の遅れ|最終案内|早口の係員|ターミナルの変更|ジュエルで荷物|保安検査の列'
bad = [(i, n) for i, n in names if re.search(BAD, n)]
chk('M3 地図の札に場所でない名前を使わない(出来事・行動・時間・乗り物の種類だけの名前)', not bad, bad)
ny = rd('tour/newyork/index.html')
chk('P1 女神の▶の画面(ハブ nyliberty)は完成背景 ART.nvpier(nyc-liberty-pier.png)', "if(h==='nyliberty')return'nvpier'" in ny and "ART.nvpier={bg:'nyc-liberty-pier.png'" in ny)
chk('P1 nvpier はほかの場面に使わない(_NID に入れない)', not re.search(r"'nyc_\w+': 'nvpier'", b))
print('\n%s: %d 件の NG' % ('NG' if ng else 'ALL OK', len(ng)))
sys.exit(1 if ng else 0)
