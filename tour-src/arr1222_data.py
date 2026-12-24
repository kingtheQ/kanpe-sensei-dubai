# -*- coding: utf-8 -*-
"""2026-12-22夜(キング決定・ドーハ本番テスト中): 到着場面に「その国の人の層」を足す(arr1222.js)。
旅で国に降り立った瞬間の、匂い・音・色合い・人の密度で「国に来た」と分かる感覚を、ビットの世界でも伝える。
今までは、どの国でも話し相手のスタッフがほぼ1人だけだった → 到着の最初の場面に、話しかけない背景の人々を置く。

決まり(キング):
  - 人の密度・色合い・動きで国を表す。密度と色味は、その国の空港の実際の様子を調べて決める(創作で置き換えない。出典は CITIES[..]['src'])。
  - 背景の人々は、歩く・座る・荷物を引く等の小さな動き。横歩きは既存の4コマ歩き(walk1222_data.py。足の開き幅が変わる・頭の中心でそろえる・1コマごとに同じ量だけ進む)を流用する。
  - 背景の人々は会話相手より小さく・弱く見せる(キング・ルルと話し相手が前に出る)。情報量を増やしすぎない(イラストはUIの一部)。
  - 人物の絵は「おちゃ」が作る。ここで使うのは既存の人物素材だけ(縮めるだけ。描き直さない)。足りない絵は NEED に書いて報告する。
  - 必須の進行は長くしない。場面に入った瞬間に感じられる形(追加の操作なし)。
  - 音は既存の環境音の口(__ambGo)。到着場面は、現地語＋英語のアナウンスと、密度に合ったざわめき(amb236_data の <都市>-arrival)。

進め方(キング): まず1都市(ドーハ)で試作 → キングが判定 → 全都市に広げる。いま入っているのはドーハだけ。

置き方: 奥の人の頭は HEAD_FAR=56px(t- の人物の素材の頭と同じ。画面のキングの頭の約0.35倍)。足もとは窓口の台のすぐ手前の床。
  【判定待ち・2026-12-22】この大きさは、タスク237の決まり(背景の人の頭はキングの0.85〜1.10倍・奥の人を手前の人より大きく見せない)に合っていない。
    窓口の係官は素材を2.22倍に描いていて頭がキングの約0.75倍 → その手前を歩く人(0.35倍)のほうが小さい。test_size237 の B・E・G が落ちる。
    どちらを優先するかはキングの判断(docs/pm/deliverables/arr1222-report-v1.md)。決まるまで main に入れない。
  【2026-12-23 キング「背景の人々は会話相手より小さく弱く」(おすすめどおり)】→ A: 人の層の人だけ test_size237 の例外にした(その層を出す場面の、その層の人だけ)。
    大きさは test_arr1222 が見張る。全都市へ広げるのは、キングがドーハの試作を判定したあと。
  頭の上端が窓口のガラスの下(話し相手の係官の顔)にかからない高さにする(テスト test_arr1222 が見る)。重ね順は足もとの高さの順(ふたり・列の人より奥)。
  【2026-12-23 キング(この試作の 390px の絵を見て)「こびとみたいなのが変。キングたちは大きくて、窓口の人はこびと」】→ 上の A は取り消し。大きさの決まりは art.js の ART1223:
    背景の人は、キングと同じ床の線なら全身がキングの 0.85〜1.1 倍・奥でも 0.65 倍以上(FAR_MIN)。それより小さい大人は置かない(置くなら大きくするか外す)。
    弱く見せるのは色・動きで(ALPHA)。大きさを下限より小さくして弱めない。足裏は床の線に合わせる。
    ・奥に立つ人: 背の高い旅行者の絵(t2-*-back。252px)を z 倍で描く(全身がキングの約0.70倍)。話し相手でない窓口(3番)のカウンターの前の床に立つ。
    ・奥を横切る人: 入国審査には置かない(walk=[])。0.65倍以上だと、話し相手の係官の顔の前を横切るか(窓口のガラスは y380〜600)、キングと同じ床の線でこびとになるかのどちらかで、置ける所がない。
      歩く人は、奥行きのある場面(荷物受取・到着ロビー)向き = キングの判定待ち(報告 arrsize1223-report-v1.md)。小さい歩き4コマ(頭56px)は 0.65倍より小さいので、もう使わない(使うなら大きい絵で作り直す)。
    ・dimmig2(話し相手が3番の窓口)は、立つ人を置ける所がないので人の層なし(音は今までどおり到着の音)。
  【2026-12-24 キング(右奥の2人の写真を見て)「右奥の2人が小さい。キングと同じ床なら同じくらいの大きさにして」】
    → 背景の人の下限を 0.65 → 0.85 にした(FAR_MIN。art.js ART1223.bgFar と同じ)。同じ床に立つ大人はキングと同じくらい(0.85〜1.1)。
    ・右の2人: 足もとをキングの床の線(818)の少し奥(800・806)に下ろし、z=1.1(全身 277px = キングの 0.93 倍。キングより18px奥なので、少しだけ小さく)。
      3番の窓口の係官の顔・肩(x1152〜1280)にかからず、画面の右端で切れない所(x1362・1462)。女性のほうが少し手前で、2人は並んで立つ。"""
import walk1222_data as W

HEAD_FAR = 56     # 奥の人の頭px(t- の人物の素材の頭56px と同じ。窓口の係官は素材を2.22倍に描くので、係官より小さい=判定待ち)
ALPHA = 0.9       # 奥の人は少しだけ弱く描く(話し相手より前に出ない)。半透明で幽霊のように見えない範囲
FAR_MIN = 0.85    # 2026-12-24 キング「キングと同じ床なら同じくらいの大きさ」: 背景の人の全身の下限(キングの全身に対する比。art.js ART1223.bgFar と同じ。12-23 は 0.65)
KING_H = {'dimmig': 297}   # その場面でキングが描かれる高さpx(tests/audit1223/arr_measure.py で測った値。test_arr1222 が実測と比べる)
AW = 1536
EDGE = 4          # 画面の外に出きってから消す余白


def frame_names(k):
    """奥を横切る人の歩き4コマ(頭56px に縮めた絵。art/prep_arr1222.py が n1222h140-wk_* から作る)"""
    return ['n1222h%d-wk_%s-%d' % (HEAD_FAR, k, i) for i in (1, 2, 3, 4)]


def sprite_names():
    return [n for w in W.WALKERS for n in frame_names(w['k'])]


# ---- 都市ごとの「人の層」。密度(dens): 1=まばら … 5=とても多い。pace=歩きの1コマの時間ms(大きいほどゆったり。見本は140ms) ----
# walk: who=歩く人(walk1222_data.WALKERS の k)・by=足もとの高さ・dir=+1 右へ/−1 左へ・every=何秒に1回通るか・at=場面に入ったとき何秒ぶん進んだ所から始めるか
# stand: n=既存の人物の絵・x,by=足もと・ph=ゆれの位相(人ごとにずらす)
CITIES = {
    'doh': dict(
        ja='ドーハ(ハマド国際空港)', dens=1, pace=200,
        look='広い空港に人がまばら、ゆったり。白いトーブ・黒っぽいスカーフの人と、乗り継ぎの旅行者(洋服)がまざる。床と壁は砂色〜クリーム色',
        # 調べたこと(確認日 2026-12-22)。資料で言い方が割れているので両方書く(素材集のルール)
        src=[
            ('B', '「Clean, spacious, not overly crowded」(利用者の書きこみ。日付は検索結果に表示なし)', 'https://foursquare.com/item/55d5a328498e1ae1057f75dc'),
            ('B', '「beautiful and spacious terminal」(利用者のレビュー・Trip Verified。日付は検索結果に表示なし)', 'https://www.airlinequality.com/airport-reviews/hamad-doha-airport/page/14/'),
            ('A', '到着の入国審査には E-gate(顔認証・数秒)があり、混む時間の列を短くしている(QNA 2026-05-28)', 'https://www.gulf-times.com/article/726344/qatar/hia-gears-up-for-pilgrim-influx-as-haj-season-winds-down'),
            ('B', '反対の声: 入国審査で 1時間40分 並んだ(2024-09-11 のレビュー)。1月は到着がいちばん混む時期のひとつ(空港公式)', 'https://ca.trustpilot.com/review/dohahamadairport.com?page=2'),
            ('A', '1月は到着の混む時期・E-gate がいちばん早い(空港公式。公開日は検索結果に表示なし)', 'https://dohahamadairport.com/alert/travel-tips-smooth-arrival-hamad-international-airport'),
            ('B', '到着の客は1階の荷物の広間へ進み、3層ぶんの高さの出迎えの広間へ出る(設計の説明)', 'https://www.archdaily.com/917458/hamad-international-airport-passenger-terminal-complex-hok'),
        ],
        scenes={
            'dimmig': dict(
                vid=r'^doh_immig',   # 到着の入国審査だけ。同じ絵を使う出発の出国審査(doh_dep_passport)には出さない
                walk=[],   # 2026-12-23: 入国審査には歩く人を置かない(上の説明)
                stand=[dict(n='t2-man-thobe-back', x=1362, by=800, z=1.1, ph=0.0),      # 252px × 1.1 = 277px = キング(297px)の 0.93 倍(2026-12-24 キング「同じ床なら同じくらい」)
                       dict(n='t2-woman-hijab-back', x=1462, by=806, z=1.1, ph=0.47)]),
        },
        alias={},   # 2026-12-23: dimmig2(話し相手が3番の窓口)は人の層なし
    ),
}

# 足りない絵(描いていない。絵は「おちゃ」)。全都市に広げるときに要るもの。city=都市・what=人物・move=動き・n=人数のめやす
NEED = [
    dict(city='doh', what='白いトーブ・赤白の頭布の男性(横向き)', move='歩き4コマ(右向き)', n=1),
    dict(city='doh', what='黒いアバヤ・スカーフの女性(横向き)', move='歩き4コマ(右向き)', n=1),
    dict(city='doh', what='えんじ色の制服の空港スタッフ(横向き)', move='歩き4コマ(右向き)', n=1),
    dict(city='doh', what='スーツケースを引く旅行者(横向き)', move='歩き4コマ＋引くスーツケース(右向き)', n=1),
]


def _walk(city, w):
    k = w['who']; src = [x for x in W.WALKERS if x['k'] == k][0]
    z = HEAD_FAR / float(W.HEAD)
    fw, fh = int(round(src['w'] * z)), int(round(src['h'] * z))
    step = max(2, int(round(W.STEP * fh)))                       # 1コマで進む量 = 表示の高さ × 0.155(walk1222 と同じ決まり。毎コマ同じ量)
    x0 = -(fw // 2 + EDGE) if w['dir'] > 0 else AW + fw // 2 + EDGE
    n = -(-(AW + fw + 2 * EDGE) // step)                         # 画面を横切りきるコマ数
    ms = CITIES[city]['pace']
    assert n * ms < w['every'] * 1000, 'arr1222: 横切る時間(%.1f秒)が every(%s秒)より長い %s' % (n * ms / 1000.0, w['every'], k)
    return dict(k=k, f=frame_names(k), w=fw, h=fh, by=w['by'], dir=w['dir'], ms=ms, step=step, x0=x0, n=n, every=w['every'], at=w['at'])


def payload():
    sc = {}
    for c, C in CITIES.items():
        for sid, S in C['scenes'].items():
            sc[sid] = dict(city=c, dens=C['dens'], vid=S['vid'], walk=[_walk(c, w) for w in S.get('walk', [])], stand=[dict(s) for s in S.get('stand', [])])
        for a, b in C.get('alias', {}).items():
            sc[a] = sc[b]
    return dict(alpha=ALPHA, hd=HEAD_FAR, sc=sc)
