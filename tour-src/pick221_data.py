# -*- coding: utf-8 -*-
"""タスク221(キング決定 2026-12-14): 賢者の広間のチケット選び。2枚をくらべて、どちらで世界一周するか考えて選ぶ。
  数字・条件は公式情報で確認できたものだけ(確認日 CHECKED)。確認できなかったもの(提携航空会社の数・スターの値段の決まり方・ワンワールドの寄れる町の数など)は入れない。
  デモ画像(sage-hall-demo-v3)の数字は仮置きなので使わない。出典は SOURCES と docs/pm/deliverables/221-report-v1.md。
  画面に「復習」「テスト」「測定」は出さない。"""
CHECKED = '2026-12-14'
QUESTION = 'どっちで世界一周する？'
CARDS = {
    # スター: 寄れる町 2〜15(公式「a minimum of 2 and a maximum of 15 stopovers」/ オーストリア航空「Minimum of 2 / Maximum of 15」)
    'star': dict(en='STAR ALLIANCE', kana='スターアライアンス', rtw='Round the World', rtwj='世界一周',
                 key='寄れる町', val='2〜15', src=['star_rtw', 'os_rtw']),
    # ワンワールド: 値段は大陸の数で決まる・3〜6大陸(公式「the number of continents you visit」「three to six continents」/ 運賃規則 PDF「3 to 6 continents」)
    'ow': dict(en='oneworld Explorer', kana='ワンワールドエクスプローラー', rtw='Round the World', rtwj='世界一周',
               key='値段は大陸の数', val='3〜6大陸', src=['ow_rtw', 'ow_pdf']),
}
# 2枚に共通の決まり(どちらも公式で確認)。スター=16便まで(「maximum of 16 flights」「Maximum Flight Coupons: 16」)・ワンワールド=3〜16便(「between three and 16 flights」)
#   向き: スター「Follow one global direction (East or West)」・ワンワールド「continuous forward direction, east or west」
BOTH = ['飛行機は16便まで', '東か西へ、一方向に進む']
SOURCES = {
    'star_rtw': ('Star Alliance 公式 Round the World', 'https://www.roundtheworld.staralliance.com/staralliance/en/round-the-world'),
    'os_rtw': ('オーストリア航空(スターアライアンス加盟)公式 Round the World', 'https://austrian.com/au/en/around-the-world-staralliance'),
    'ow_rtw': ('oneworld 公式 Round the World', 'https://www.oneworld.com/round-the-world'),
    'ow_pdf': ('oneworld 公式 運賃規則(oneworld Explorer・Rule 3015)', 'https://www.oneworld.com/images/faqs/oneworldFAQPDF.pdf'),
}
# tkcities1228(キング決定 2026-12-28「券を選ぶ画面に、遊べる町の数を出してください」): このゲームで遊べる町の数(公式の券の決まりではないので、CARDS とは分ける)。
#   {n} は画面を出すときに、旅の区間(trip.js の LEGS)の中の場面のある町(IMPL)を数えて入れる。いまはスター15・ワンワールド10(どちらも羽田を入れた数。owroute1228 で5から10になった)。かたまりごとに分けてあるのは、狭い画面でことばの途中で折り返さないため
TOWN1228 = {
    'star': ['このゲームで', '遊べる町 {n}'],
    'ow': ['遊べる町 {n}・', '少し短い旅'],
}
BANNED = ('復習', 'テスト', '測定')

def js():
    out = dict(q=QUESTION, both=BOTH, cards=dict((k, dict(en=v['en'], kana=v['kana'], rtw=v['rtw'], rtwj=v['rtwj'], key=v['key'], val=v['val'])) for k, v in CARDS.items()))
    s = repr(out)
    assert not any(b in s for b in BANNED)
    return out
