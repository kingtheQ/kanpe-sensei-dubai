# -*- coding: utf-8 -*-
"""タスク231: マップの音楽。全都市で同じメロディ・同じ速さ・同じ伴奏の形にして、都市ごとに「楽器だけ」を変える。

  キングの依頼 2026-12-14:
   「マップの音楽は全都市同じメロディで、都市ごとに楽器だけ変えてください。羽田とナイロビが同じに聞こえないようにしてください。」

  - メロディ(MEL)・低音(BASS)・打楽器の位置(PERC)・速さ(BPM)は、ここに1つだけ。都市ごとに持たない。
  - 都市ごとに変えるのは CITIES の lead(メロディの楽器)・bass(低音の楽器)・perc(打楽器)だけ。
  - 音はすべてコードで鳴らす(Web Audio。音声ファイル・外部の音源なし)。楽器の作り方は mapmusic231.js。
  - 羽田は今まで ナイロビと同じ音(K.nbo)を使っていた → 羽田だけの音(K.hnd)にした。
"""
import json, os

# 8分音符 = 1歩。1小節 = 8歩。8小節 = 64歩(Snd の sched は step%64 で回す)
# (音の高さ MIDI, 長さ 歩)。-1 は休み。レ長調の五音(レ ミ ファ# ラ シ)だけで作った、この作品のための自作のメロディ
MEL = [
    (69, 2), (71, 1), (69, 1), (66, 2), (64, 2),   # 1
    (62, 2), (64, 2), (66, 4),                     # 2
    (69, 2), (74, 2), (71, 2), (69, 2),            # 3
    (66, 3), (64, 1), (-1, 4),                     # 4
    (69, 2), (71, 1), (69, 1), (66, 2), (69, 2),   # 5
    (71, 2), (74, 2), (76, 4),                     # 6
    (74, 2), (71, 2), (69, 2), (66, 2),            # 7
    (64, 2), (66, 1), (64, 1), (62, 4),            # 8
]
# 低音: 1小節に1音(レ・シ・ソ・ラ をくり返す)
BASS = [(50, 8), (47, 8), (43, 8), (45, 8), (50, 8), (47, 8), (43, 8), (45, 8)]
# 打楽器: 小節の頭(強)と3拍目(弱)。打楽器のない都市(perc='none')は鳴らさない
PERC = [(0, 'a'), (4, 'b')]
BPM_DAY, BPM_NIGHT = 72, 64
STEPS = 64

# 都市ごとの楽器。key = Snd の K の名前(MODES の snd)。name = 画面の都市名。why = その都市らしさ(報告書に載せる)
CITIES = [
    dict(key='hnd', name='羽田',         lead='koto',      bass='soft',     perc='taiko',      why='琴(つま弾きの和の音)と太鼓'),
    dict(key='nbo', name='ナイロビ',     lead='kalimba',   bass='marimba',  perc='djembe',     why='カリンバ(親指ピアノ)とジャンベ'),
    dict(key='doh', name='ドーハ',       lead='oud',       bass='soft',     perc='darbuka',    why='ウード(中東の弦)とダルブッカ'),
    dict(key='rvn', name='ロヴァニエミ', lead='celesta',   bass='soft',     perc='sleigh',     why='チェレスタ(オルゴールのような鈴の音)とそりの鈴'),
    dict(key='ath', name='アテネ',       lead='bouzouki',  bass='pluck',    perc='none',       why='ブズーキ(ギリシャの金属的な弦)'),
    dict(key='rom', name='ローマ',       lead='mandolin',  bass='pluck',    perc='tamburello', why='マンドリン(細かくふるわせる弦)とタンブレロ'),
    dict(key='zur', name='チューリッヒ', lead='accordion', bass='oompah',   perc='cowbell',    why='アコーディオン(シュヴィーツァーエルゲリ)とカウベル'),
    dict(key='fra', name='フランクフルト', lead='organ',   bass='pedal',    perc='none',       why='パイプオルガン(足鍵盤の低音)'),
    dict(key='hon', name='ホノルル',     lead='ukulele',   bass='pluck',    perc='ipu',        why='ウクレレとイプ(ひょうたんの太鼓)'),
    dict(key='syd', name='シドニー',     lead='whistle',   bass='didge',    perc='clapsticks', why='ティンホイッスル・ディジュリドゥの低音・クラップスティック'),
    dict(key='sin', name='シンガポール', lead='erhu',      bass='soft',     perc='woodblock',  why='二胡(弓でこする弦)と木魚のような拍子木'),
    dict(key='nyc', name='ニューヨーク', lead='sax',       bass='upright',  perc='brush',      why='サックス・ウッドベース・ブラシのドラム(ジャズ)'),
    dict(key='lis', name='リスボン',     lead='guitarra',  bass='pluck',    perc='none',       why='ポルトガルギター(ファドの複弦ギター)'),
    dict(key='lon', name='ロンドン',     lead='brass',     bass='tuba',     perc='snare',      why='金管(ホルン)・チューバ・小太鼓(衛兵の楽隊)'),
    dict(key='bkk', name='バンコク',     lead='ranat',     bass='gong',     perc='ching',      why='ラナート(タイの木琴)・コーン(ゴング)・チン(小さなシンバル)'),
]
CITY = dict((c['key'], c) for c in CITIES)

# 地図のタブ(MODES の snd)が、どの都市の楽器で鳴るか。羽田の出発・帰り / ナイロビの全タブ / ドーハの空港と街 / ロヴァニエミ(オーロラの静かな音 K.rvn は別に残す)
# ページの名前: tour-src/build.py が書くファイル
PAGE_KEYS = {
    'tour/index.html': {'hnd': 'hnd', 'nbo': 'nbo'},
    'tour/doha/index.html': {'doh': 'doh'},
    'tour/rovaniemi/index.html': {'rvnmap': 'rvn'},
    'tour/athens/index.html': {'ath': 'ath'},
    'tour/rome/index.html': {'rom': 'rom'},
    'tour/zurich/index.html': {'zur': 'zur'},
    'tour/frankfurt/index.html': {'fra': 'fra'},
    'tour/honolulu/index.html': {'hon': 'hon'},
    'tour/sydney/index.html': {'syd': 'syd'},
    'tour/singapore/index.html': {'sin': 'sin'},
    'tour/newyork/index.html': {'nyc': 'nyc'},
    'tour/lisbon/index.html': {'lis': 'lis'},
    'tour/london/index.html': {'lon': 'lon'},
    'tour/bangkok/index.html': {'bkk': 'bkk'},
}


def check():
    """データの形を確かめる(ビルドの最初に呼ぶ。合わなければ止まる)"""
    assert sum(n for _, n in MEL) == STEPS, sum(n for _, n in MEL)
    assert sum(n for _, n in BASS) == STEPS
    assert len(set(c['key'] for c in CITIES)) == len(CITIES)
    assert len(set(c['lead'] for c in CITIES)) == len(CITIES), '都市ごとにメロディの楽器を変える'
    assert len(set((c['lead'], c['bass'], c['perc']) for c in CITIES)) == len(CITIES)


def data():
    """JS に渡すデータ: 歩の番号 → 音。メロディと低音はどの都市も同じ表を使う"""
    def at(seq):
        out, s = {}, 0
        for m, n in seq:
            if m >= 0: out[s] = [m, n]
            s += n
        return out
    return dict(mel=at(MEL), bass=at(BASS), perc=dict((s, w) for s, w in PERC), bpm=[BPM_DAY, BPM_NIGHT], steps=STEPS,
                cities=dict((c['key'], dict(lead=c['lead'], bass=c['bass'], perc=c['perc'])) for c in CITIES))


def js():
    """Snd の中(K を作るところ)に入れる部品。関数の宣言なので、K の都市の定義より後ろに入っても動く"""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'mapmusic231.js'), encoding='utf-8') as f:
        t = f.read()
    return t.replace('/*MM231DATA*/null', json.dumps(data(), separators=(',', ':'), sort_keys=True))


def k(snd_key, city):
    """K.<snd_key> を、その都市の楽器でつくる"""
    assert city in CITY, city
    return "K.%s=mm231K('%s');" % (snd_key, city)


check()
