# -*- coding: utf-8 -*-
"""2026-12-23(キング決定「ドーハ本番テストの6件はおすすめどおり」): 会話の途中の、相手の相づちから硬い語を外す(ドーハだけ)。

前: キングが発音して通じたあとの相手の相づちは、どの人でも共通の11語(Okay. / Sure. / I see. / Right. / Got it. / Of course. /
    All right. / Understood. / Very well. / Certainly. / Noted.)から無作為に1つ。最後の番は fin1222(締めの一言)で直したが、
    途中の番には、砕けた旅行者・店員・ドライバーにも「Understood.」「Very well.」「Noted.」「Certainly.」が出ていた。
後: ドーハの場面(doh_)は、硬い4語(SOFT_OUT)を相づちに使わない(場面ごとの印 d['ackSoft']=1)。
    硬い人物(人物メモ docs/pm/deliverables/char1222-doha-haneda-report-v1.md で「規則どおり・表情を変えない・接客教育」とした
    審査官・税関・完ぺき主義の夜のフロント)だけ、今までどおり11語から選ぶ(KEEP)。
    相手の台詞・キングの台詞・最後の締め(fin1222)・羽田と窓口の日本語の相づち(ja223)は変えていない。
    ほかの都市は、会話の厚みの横展開(別の作業)が台詞を触っている最中なので、触っていない(キングの判定のあとに広げる)。
恒常テスト tests/test_ack1223.py。"""

SOFT_OUT = ('Understood.', 'Very well.', 'Noted.', 'Certainly.')   # 砕けた人物の相づちに使わない(キングの4語)

# 硬い語を残す人物(ドーハ)。人物メモの性格・話し方から
KEEP = {
    'doh_immig1': '入国審査の係官(国の玄関。規則どおり・表情を変えない)',
    'doh_immig2': '入国審査の係官(別の窓口。きびきびした定型文)',
    'doh_ev_f2_customs': '税関(国柄で表情を変えない)',
    'doh_dep_passport': '出国審査の係官(入国と同じ・無表情)',
    'doh_city_h1': '夜のフロント係(高級ホテルの接客教育。口ぐせ「Certainly」)',
}

CITY = 'doh_'


def apply(dl):
    """dl のドーハの場面に ackSoft=1 を足す。返り値 = (外した場面のリスト, 残した場面のリスト)"""
    soft, keep = [], []
    for vid, d in dl.items():
        if not vid.startswith(CITY) or not isinstance(d, dict):
            continue
        if vid in KEEP:
            keep.append(vid)
            continue
        d['ackSoft'] = 1
        soft.append(vid)
    missing = [v for v in KEEP if v not in dl]
    assert not missing, ('ack1223: KEEP にあるのに場面がない', missing)
    return sorted(soft), sorted(keep)
