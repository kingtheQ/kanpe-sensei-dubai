# -*- coding: utf-8 -*-
# タスク223(キング指摘 2026-12-14): 羽田(日本)とチケット窓口では、スタッフは日本語で話す。
#   ・スタッフの台詞 = 日本語の文字 + 日本語の Azure の声(ブラウザの機械の読み上げには落とさない。Azure が使えないときは字幕だけ)。
#   ・キングの番(カンペ)は短い英語のまま。カンペの下に日本語の意味は付けない(Meaning! の答え合わせもこの場面では出さない)。
#   ・ルルは、意味の分かる合いの手を「文字だけ」で入れる(声なし)。台詞の T(..., lu=...) に書く。数字は、その場面にある数字だけ。
#   ・選ぶ言葉(カードの Window / Aisle など)と、キングが言う英語はそのまま。
# 日本語にする場面(JA_SCENES)と、英語のまま残す羽田の場面(KEEP_EN・理由つき)はここ1か所。恒常テスト tests/test_task223.py がこの表を読む。
import re

JP = re.compile(r'[぀-ヿ㐀-鿿]')

# 羽田の場面のうち、スタッフが日本語で話すもの(羽田は日本。キング指摘 2026-12-14)
HND_JA = ['hnd_checkin_ow', 'hnd_checkin_star', 'hnd_sec', 'hnd_exit', 'hnd_gate_ow', 'hnd_gate_star',
          'hnd_board_ow', 'hnd_board_star']
# 羽田の場面のうち、英語のまま残すもの(報告で判断を伝える)
KEEP_EN = {
    'hnd_plane_ow': '機内はカタール航空の客室(外国の航空会社の乗務員)。羽田のヒントでも「ここから先は、英語の国」',
    'hnd_plane_star': '機内はターキッシュ エアラインズの客室(外国の航空会社の乗務員)',
    'hnd_ev_ca_ow': '機内のひとこと(外国の航空会社の乗務員)',
    'hnd_ev_ca_star': '機内のひとこと(外国の航空会社の乗務員)',
    'hnd_ev_meal_ow': '機内の食事(ルルの場面。スタッフの台詞なし)',
    'hnd_ev_meal_star': '機内の食事(ルルの場面。スタッフの台詞なし)',
    'hnd_return': '帰りの羽田で話すのは落とし物の持ち主(旅の人。スタッフではない)。拾う場面(タスク228)の英語の札・言葉とそろえる',
    'hnd_sch_f05': '英語スクール(先生と英語で話す場所)',
    'hnd_sch_m05': '英語スクール(先生と英語で話す場所)',
    'hnd_les242': '英語スクールのレッスン(先生が絵カードで英語だけで教える。タスク242)',
}
# 日本語の声(Azure の日本語のニューラル音声)。声名はここ1か所。
# 2026-12-22(キング判定・会話の厚みパック): Nanami はアナウンサー・CAのようにきちんとしすぎる。普通のスタッフは普通の人の声にする。
#   普通のスタッフ(羽田の係員・チケット窓口の係員): 女性 Shiori・男性 Daichi(絵の性別)
#   CA・アナウンス級: 女性 Nanami(Mayu も候補)・男性 Keita。JA_CA の話者と、JA_PA の言葉で始まる行(館内放送)だけ
JA_VOICE = {'f': 'ja-JP-ShioriNeural', 'm': 'ja-JP-DaichiNeural'}
JA_VOICE_CA = {'f': 'ja-JP-NanamiNeural', 'm': 'ja-JP-KeitaNeural'}
JA_CA = []   # 日本語で話す CA・アナウンス級の話者ID(いまはなし。羽田の機内は外国の航空会社で英語)
JA_PA = ['ご案内いたします']   # この言葉で始まる日本語の行は館内放送 → アナウンス級の女性の声(羽田の搭乗の場面の1行目)
# 2026-12-21(キング決定): 日本語の台詞の基準の速さは 1.15(窓口の係員は Nanami のまま速く・Keita も同じ)。わざとゆっくり頼む所はそのまま
JA_RATE = 1.15
# 2026-12-21(キング決定): ルルが日本語で話すのは羽田より前の案内だけ(window_data.LULU_JA の文だけ)。声は Aoi・速さ1.15・ピッチ+5%(キングがサンプルで「ルルの声にぴったり」と判定)。
#   海外ではルルは今までどおり英語だけ。LULU_JA にない日本語の文は、今までどおり声なしの字幕だけ
LULU_JA_VOICE = {'v': 'ja-JP-AoiNeural', 'p': '+5%', 'r': 1.15}


# 分かりづらい券のルールは、窓口で長々と言わず、羽田の各場面でルルが1つずつ文字だけで言う(キング指摘 2026-12-14)。
#   (場面, 何番目の相手の台詞のあと(0から), 合いの手)。券で変わるものは {'star': …, 'ow': …}(ページで、いまの券を引く)。
#   数字は確認済みのものだけ: スターは window_data.RULE(公式・確認日2026-11-25)と旅の表(移動16・泊まる町15・アメリカ3回)、
#   ワンワールドは pick221_data(公式・確認日2026-12-14: 値段は大陸の数・3〜6大陸・16便まで・東か西の一方向)
LU_HND = [
    ('hnd_checkin_star', 3, '旅は10日から1年まで。わたしたちは30日だから大丈夫だね'),
    ('hnd_sec', 3, '世界一周の券は、東か西の同じ向きに進んで、最後は日本に帰ってくるんだって'),
    ('hnd_exit', 3, {'star': 'この券は、移動が16回まで。飛行機も鉄道も1回ずつ数えて、わたしたちは16回ぴったりだよ',
                     'ow': 'この券は、飛行機が16便までなんだって'}),
    ('hnd_gate_star', 1, '泊まる町は15か所まで。24時間以上いる町を、1か所と数えるんだって'),
    ('hnd_gate_ow', 1, 'この券は、行く大陸の数で値段が決まるんだって。わたしたちは5大陸だよ'),
    ('hnd_board_star', 3, '同じ国に寄れるのは3回まで。アメリカは、ニューヨークとホノルルとグアムで3回だよ'),
    ('hnd_board_ow', 3, '大陸は、3つから6つまでの中で選べるんだって'),
]


def is_ja_scene(vid):
    return vid in HND_JA or vid.startswith('win_') or vid in ('ticket_star', 'ticket_ow')


def has_jp(s):
    return bool(JP.search(s or ''))


def _staff(ln):
    """n の行(相手の台詞)を日本語に。ほかの人(cx: 宣言のルルのお手本など)の行はそのまま"""
    if 'cx' in ln: return
    assert has_jp(ln.get('jp')), ('日本語の台詞がない', ln.get('n'))
    ln['n'] = ln['jp']; ln['jp'] = ''
    for v in (ln.get('by') or {}).values():
        assert has_jp(v.get('jp')), ('日本語の台詞がない(by)', v)
        v['n'] = v['jp']; v['jp'] = ''
    assert not ln.get('vr') and not ln.get('slow'), ('日本語にした場面に英語の差しかえが残る', ln.get('n'))


def _rep(r):
    if not r or r.get('who'): return   # 反応を言う人が別(ルルなど)なら、そのまま
    assert has_jp(r.get('jp')), ('日本語の反応がない', r)
    r['n'] = r['jp']; r['jp'] = ''


def apply(dl):
    """build.py の dl(会話データ)の、日本語にする場面のスタッフの台詞を日本語にする。戻り値 = 日本語にした場面の id の一覧"""
    done = []
    for vid, sc in dl.items():
        if not is_ja_scene(vid): continue
        sc['ja'] = 1
        sc.pop('reveal', None)   # 日本語訳つきの答え合わせ(Meaning!)は出さない(台詞がもう日本語。カンペの下に日本語を出さない)
        for ln in sc['lines']:
            if 'n' in ln: _staff(ln)
            elif 'y' in ln:
                _rep(ln.get('rep'))
                for o in ln.get('opts') or []: _rep(o.get('rep'))
        done.append(vid)
    for vid in HND_JA: assert vid in dl, ('羽田の場面がない', vid)
    for vid, ti, lu in LU_HND:
        ln = dl[vid]['lines'][2 * ti]
        assert 'n' in ln and 'lu' not in ln, (vid, ti)
        ln['lu'] = lu
    return sorted(done)


def payload(speakers):
    """azvoice.js へ渡す: 日本語の声と、話者ごとの性別(絵の性別 speaker_gender.py が正本)。speakers = 日本語で話す話者IDの集合"""
    import speaker_gender as SG
    g = {}
    for sp in sorted(speakers):
        r = SG.gender_of('hnd:' + sp) or SG.gender_of(sp)
        assert r, ('話者の性別の登録がない', sp)
        g[sp] = r[0]
    import window_data
    return {'f': JA_VOICE['f'], 'm': JA_VOICE['m'], 'ca': dict(JA_VOICE_CA), 'cas': list(JA_CA), 'pa': list(JA_PA), 'r': JA_RATE, 'g': g, 'lu': dict(LULU_JA_VOICE), 'luok': list(window_data.LULU_JA)}


def man_jp(num):
    """'958,900' → '95万8,900'(円の読み方。ルルの合いの手・スタッフの台詞用)"""
    n = int(num.replace(',', ''))
    man, rest = divmod(n, 10000)
    if not man: return '{:,}'.format(n)
    return '%d万' % man + ('{:,}'.format(rest) if rest else '')
