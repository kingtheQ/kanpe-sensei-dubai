# -*- coding: utf-8 -*-
"""2026-12-26(監査の8位): 場面の終わりに日本語で1つだけ見せる、その国の決まり(画面は rule1226.js)。英語の台詞は変えない。
出典(どれも 2026-12-26 に確認):
  シドニー検疫: 豪 農業省 https://www.agriculture.gov.au/travelling/to-australia/studying-in-australia (食べ物・植物・動物の品は必ず申告、罰金、ビザの取り消しもありうる。更新日の表示なし)
                豪 国境警備隊 https://www.abf.gov.au/entering-and-leaving-australia/can-you-bring-it-in/categories/food (食べ物は入国カードで申告。更新 2026-10-09)
  ニューヨーク税関: 米 税関・国境警備局 https://www.cbp.gov/travel/clearing-cbp/bringing-agricultural-products-united-states (農産物は申告、申告しない禁止品は没収・罰金。更新 2024-05-01)
  ボンダイの旗: healthdirect(豪 政府の健康案内) https://www.healthdirect.gov.au/beach-safety (赤と黄色の旗のあいだで泳ぐ。確認 2024-11) / https://www.healthdirect.gov.au/jellyfish-stings (海でも浜でもさわらない、ライフガードへ。確認 2024-10)
"""
RULE = {
 'syd_quarantine1': "オーストラリアでは、食べ物は少しでも必ず申告。だまって通ると、罰金やビザの取り消しになることがあります。",
 'nyc_customs1': "アメリカでは、食べ物があれば必ず申告。持ちこめない物をだまっていると、取りあげられて罰金になることがあります。",
 'syd_x_flags': "泳ぐのは、赤と黄色の旗のあいだだけ。青いクラゲは、砂の上でもさわらない。刺されたらライフガードへ。",
}
