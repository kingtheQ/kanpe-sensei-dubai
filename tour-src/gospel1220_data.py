# -*- coding: utf-8 -*-
"""2026-12-20 ニューヨーク・ハーレムの教会(nyc_x_gospel)のあとに、聖歌隊の歌を聞いて、いっしょに歌う(キングの依頼「案内だけで終わらせず、
パブリックドメインのゴスペル曲を聞けて、一緒に歌える形に。曲だけでなく録音・音源の権利も問題ないものだけ」)。

曲(作品)の権利: どちらも古い作品で、パブリックドメイン(確認日 2026-12-20。出典は docs/pm/deliverables/nyc-fix1220-report-v1.md)
  - Amazing Grace: 詞 John Newton(1772年に書き、1779年に出版)。今の節は 1831年の曲集「Southern Harmony」で詞と組になった(米国議会図書館 loc.gov)。
  - When the Saints Go Marching In: 作者不明の伝承曲(黒人霊歌として載る曲集あり)。今の形にいちばん近い印刷は 1927年「Spirituals Triumphant」(umcdiscipleship.org)。
    米国では 1927年までに出版された作品の保護は 2023年1月1日までに切れている。
録音(音源)の権利: 使わない。音はすべて gospel1220_gen.py がコードで作る(オルガン・聖歌隊の「アー」・手びょうし)。録音・サンプル・他人の編曲は使っていない。
  歌詞は声で歌わせない(合成の声に歌詞を歌わせる仕組みがないため)。聖歌隊は母音「アー」で旋律を歌い、歌詞は画面にカラオケのように出して、プレイヤーがいっしょに歌う。
旋律は伝承の形を、クロが楽譜の知識から書いたもの(よく歌われる形。地方・教会で節回しは少しずつちがう)。
画面に出す文字は英語だけ(歌詞・曲名・ボタン)。採点・マイク・発音の記録には接続しない。保存・進行・日には何も書かない。
"""
# 音の高さは MIDI 番号(60 = ドの4)。拍の数は四分音符=1。歌詞の音節が '' の音は、前の音節ののばし(メリスマ)
SONGS = [
    dict(k='grace', name='Amazing Grace', file='amazing-grace.mp3', bpm=76, meter=3, key='G',
         intro=6,   # 前奏の拍(オルガンだけ。2小節)
         # 1行ずつ: [(音, 拍, 音節), ...]。最初の行の先頭は弱起(1拍)
         lines=[
             [(62, 1, 'A-'), (67, 2, 'ma-'), (71, .5, 'zing'), (67, .5, ''), (71, 2, 'grace,'), (69, 1, 'how'),
              (67, 2, 'sweet'), (64, 1, 'the'), (62, 2, 'sound'), (62, 1, 'that')],
             [(67, 2, 'saved'), (71, .5, 'a'), (67, .5, ''), (71, 2, 'wretch'), (69, .5, 'like'), (71, .5, ''), (74, 5, 'me!'), (71, 1, 'I')],
             [(74, 2, 'once'), (71, .5, 'was'), (67, .5, ''), (71, 2, 'lost,'), (69, 1, 'but'), (67, 2, 'now'), (64, 1, 'am'), (62, 2, 'found,'), (62, 1, 'was')],
             [(67, 2, 'blind,'), (71, .5, 'but'), (67, .5, ''), (71, 2, 'now'), (69, 1, 'I'), (67, 3, 'see.')]],
         # 和音(小節ごと。弱起の1拍のあとから): G=ソシレ C=ドミソ D=レファ#ラ Em=ミソシ
         chords=['G', 'G', 'C', 'G', 'G', 'D', 'D', 'G', 'G', 'G', 'C', 'G', 'G', 'D', 'G'],
         claps=False, outro=3),
    dict(k='saints', name='When the Saints Go Marching In', file='saints.mp3', bpm=112, meter=4, key='C',
         intro=8,
         # 音 0 は休み。1小節目は休み1拍＋弱起3拍
         lines=[
             [(0, 1, ''), (60, 1, 'Oh,'), (64, 1, 'when'), (65, 1, 'the'), (67, 4, 'saints'), (0, 1, ''), (60, 1, 'go'), (64, 1, 'march-'), (65, 1, 'ing'), (67, 4, 'in,')],
             [(0, 1, ''), (60, 1, 'Oh,'), (64, 1, 'when'), (65, 1, 'the'), (67, 2, 'saints'), (64, 2, 'go'), (60, 2, 'march-'), (64, 2, 'ing'), (62, 4, 'in,')],
             [(0, 1, ''), (64, 1, 'Oh,'), (64, 1, 'Lord,'), (62, 1, 'I'), (60, 3, 'want'), (60, 1, 'to'), (64, 2, 'be'), (67, 2, 'in'), (67, 2, 'that'), (65, 1, 'num-'), (65, 1, 'ber,')],
             [(0, 2, ''), (64, 1, 'When'), (65, 1, 'the'), (67, 2, 'saints'), (64, 2, 'go'), (60, 2, 'march-'), (62, 2, 'ing'), (60, 4, 'in.')]],
         chords=['C', 'C', 'C', 'C', 'C', 'C', 'C', 'G7', 'C', 'C', 'C7', 'F', 'C', 'C', 'G7', 'C'],
         claps=True, outro=4),
]
LEAVE = 'Leave'
ASK = 'The choir is singing. Which song will you join?'   # ルルではなく案内係の一言(場面の続き)。英語だけ
SING = 'Sing with the choir!'                               # 曲の最初にルルが言う(文字だけ。声は曲とかぶるので出さない)
STOP = 'Stop'
WHO = 'Church usher'
DIR = 'gospel/'


def timeline(s):
    """行ごとの開始・終了の秒と、音節ごとの開始秒(カラオケの色づけ)。音の作り方(gospel1220_gen.py)と画面(gospel1220.js)の両方がこれを使う"""
    spb = 60.0 / s['bpm']
    t = s['intro'] * spb
    out = []
    for ln in s['lines']:
        st = t
        syl = []
        for (m, b, w) in ln:
            if w:
                syl.append([round(t, 3), w])
            t += b * spb
        out.append(dict(a=round(st, 3), b=round(t, 3), syl=syl))
    return out, round(t + s['outro'] * spb, 3)


def check():
    for s in SONGS:
        beats = sum(b for ln in s['lines'] for (_, b, _) in ln)
        pick = s['lines'][0][0][1] if s['lines'][0][0][0] else 0   # 弱起(休みで始まる曲は1小節目から数える)
        bars = (beats - pick) / s['meter']
        assert abs(bars - len(s['chords'])) < 1e-6, (s['k'], beats, bars, len(s['chords']))
    return True


def table():
    out = []
    for s in SONGS:
        tl, dur = timeline(s)
        out.append(dict(k=s['k'], name=s['name'], audio=s['file'], dur=dur, lines=tl))
    return dict(dir=DIR, songs=out, leave=LEAVE, ask=ASK, sing=SING, stop=STOP, who=WHO)
