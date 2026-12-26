# -*- coding: utf-8 -*-
"""2026-12-24 人物117人の作り直し絵(おちゃ作成・キング依頼。元の絵より低い全身=その背景でのキングとほぼ同じ高さ)。
置いた PNG は、もらったファイルそのまま(縮小・切り抜き・塗り直しなし)。絵名は前と同じ(ファイル名の h<数字> は前の絵の頭px。art.js はこの数字から倍率を決めるので、数字は変えない=今までどおり倍率ほぼ1で描かれる)。
  前の prep_*.py は元絵から前の絵を作る道具。ここに載っている名前は上書きしない(prep 側で REDRAW を見て飛ばす)。
P = 絵名: (都市, 高さpx, 頭÷全身, sha256 の先頭16けた)
  頭÷全身 = 帽子・髪の上端〜あごの黒い線の下端。素材に付いていた measurements.md の最後の値。MINE の人は、設置のときに拡大して測り直した値(記録と 0.02 以上ちがった人)。
使う所: 各都市の人物のテスト(前の絵と画素で比べる代わりに、もらったファイルと同じかを見る)・tests/audit172/sizes172.py(頭の大きさの測定)・tests/test_people1224.py"""
import hashlib, os
P = {
    # アテネ
    'n254h154-a_freddo': ('athens', 298, 0.489, 'e3442f351702ae74'),
    'n254h123-a_plaka': ('athens', 238, 0.477, 'fc34eaaf059b1833'),
    'n254h116-a_cat': ('athens', 227, 0.487, '6bfdef03a0dcfb06'),
    'n254h116-a_waiter2': ('athens', 241, 0.482, 'dcfbfbd46c44dcb3'),
    'n254h131-a_lyca': ('athens', 253, 0.476, '6cb093999496eb34'),
    'n254h123-a_family': ('athens', 241, 0.491, 'bb8d7e29422ce30e'),
    'n254h154-a_flea': ('athens', 301, 0.494, '1713245db921bb01'),
    'n254h123-a_guard': ('athens', 241, 0.487, '94d106e5e356cf89'),
    'n254h123-a_acro': ('athens', 238, 0.469, '536bfc85ace7f898'),
    'n254h154-a_hotel': ('athens', 301, 0.491, '7000c351316f2c68'),
    # ローマ
    'n1217h116-m_under': ('rome', 224, 0.47, '7d0a196974d9346f'),
    'n1217h170-m_mouth': ('rome', 331, 0.47, '1fe82d468170c45a'),
    'n1217h123-m_terrace': ('rome', 241, 0.47, '8c90ac40b29315f0'),
    'n1217h116-m_neighbor': ('rome', 227, 0.489, 'ebff1e0f329baee0'),
    'n1217h116-m_coin': ('rome', 227, 0.48, '18506a0a047a865c'),
    'n1217h170-m_market': ('rome', 328, 0.49, 'ad09ea155e4ea07b'),
    'n1217h154-m_forum': ('rome', 298, 0.473, '9072764f043f6033'),
    'n1217h116-m_trat': ('rome', 227, 0.494, '475714efa6ee4652'),
    'n1217h116-m_gelato2': ('rome', 227, 0.48, '7a7fd3c09717e5d3'),
    'n1217h201-m_keyhole': ('rome', 390, 0.49, '62a455347577078d'),
    'n1217h154-m_bfast': ('rome', 301, 0.488, 'aa11f26726b1c06b'),
    'n1217h116-m_guide': ('rome', 227, 0.48, 'a795e303e69ec0cb'),
    # チューリッヒ
    'n1217h116-z_alley': ('zurich', 227, 0.51, '2675442714241fd9'),
    'n1217h193-z_fneigh': ('zurich', 376, 0.48, '573d33ec9c369524'),
    'n1217h116-z_lake': ('zurich', 227, 0.435, 'd62cd693ff4f9cea'),
    'n1217h193-z_bfast': ('zurich', 373, 0.483, 'a9ea7b184ae751b2'),
    'n1217h170-z_quiet': ('zurich', 331, 0.474, '4d3eb8962cbb8b64'),
    'n1217h193-z_fondue': ('zurich', 373, 0.474, 'e736578f9c6002ea'),
    'n1217h131-z_lost': ('zurich', 256, 0.492, 'eaf904c4bb5bcfcc'),
    'n1217h131-z_gross': ('zurich', 253, 0.483, 'f137855721002f42'),
    'n1217h131-z_zone': ('zurich', 253, 0.503, 'd5c54e0b9639cb03'),
    'n1217h193-z_fbill': ('zurich', 376, 0.465, 'e7b2353971f72583'),
    'n1217h123-z_frau': ('zurich', 241, 0.514, '5f4973d80318f8e1'),
    'n1217h123-z_linden': ('zurich', 241, 0.485, '869d5ce99f0756fa'),
    # フランクフルト
    'n1217h185-f_gruene': ('frankfurt', 361, 0.47, 'e6e4fd58bf303bbe'),
    'n1217h185-f_bridge': ('frankfurt', 361, 0.495, 'fbb20232d2e03bc4'),
    'n1217h185-f_bench': ('frankfurt', 358, 0.47, 'd1484c796551aaec'),
    'n1217h119-f_baker2': ('frankfurt', 298, 0.472, '65b8c5125964cbc3'),
    'n1217h185-f_tavern': ('frankfurt', 358, 0.49, 'd4182edcadb1a434'),
    'n1217h185-f_tbill': ('frankfurt', 361, 0.475, '5dec26bd18cc1016'),
    'n1217h185-f_lost': ('frankfurt', 358, 0.49, 'ef7dc55305b55ffc'),
    'n1217h131-f_deck': ('frankfurt', 256, 0.47, 'e8174f435f8f7152'),
    'n1217h185-f_night': ('frankfurt', 358, 0.495, '279001761a9dc7a8'),
    'n1217h116-f_machine': ('frankfurt', 227, 0.475, '6e156a64b395b89d'),
    'n1217h123-f_square': ('frankfurt', 241, 0.485, '2db87d2473227e78'),
    # ロンドン
    'n1218h131-l_tbridge': ('london', 256, 0.48, '1aaeee1c44c541ce'),
    'n1218h201-l_mdesk': ('london', 390, 0.497, '113cfc9cb3423371'),
    'n1218h154-l_platform': ('london', 301, 0.494, '5a5734c9dde5b55d'),   # 2026-12-26: 帽子のロゴのマークだけを消した(art/logofix1226.py)
    'n1218h154-l_front': ('london', 301, 0.489, 'ee80d334300e0ae5'),
    'n1218h201-l_mlost': ('london', 387, 0.473, '8b8193fc74e201f6'),
    'n1218h123-l_bigben': ('london', 241, 0.486, '84ff02c72178ac2c'),
    'n1218h201-l_bus': ('london', 387, 0.492, '3faa40751e4581e3'),
    'n1218h154-l_rain': ('london', 301, 0.471, '238da0b3f109c549'),
    'n1218h201-l_cab': ('london', 387, 0.481, '393ec822d9a46268'),
    'n1218h185-l_lead': ('london', 358, 0.471, '41d09fa8d436e030'),
    'n1218h193-l_bfast': ('london', 373, 0.471, '9e39b59542e0ff3f'),
    'n1218h201-l_tea': ('london', 390, 0.48, '370fc070bae54ae3'),
    'n1218h131-l_yeoman': ('london', 256, 0.491, '5b37368ee8aa46a2'),
    # リスボン
    'n1218h116-l_castle': ('lisbon', 224, 0.505, 'be5b1528c8a9c82a'),
    'n1218h116-l_tower': ('lisbon', 224, 0.57, 'f4651d7152f6c0f2'),
    'n1218h201-l_rider': ('lisbon', 387, 0.495, '76bf8f8cd9b041b9'),
    'n1218h154-l_luzia': ('lisbon', 301, 0.44, 'b5a0c8e144ddbd1b'),
    'n1218h116-l_bridge': ('lisbon', 227, 0.5, '60cfa2d616660206'),
    'n1218h185-l_taxfree': ('lisbon', 358, 0.475, '011da30ddf7cdad5'),
    'n1218h116-l_ferry': ('lisbon', 224, 0.479, '781532ca6f8ef668'),
    'n1218h154-l_fado': ('lisbon', 301, 0.49, '218e0ee5a5ae62af'),
    'n1218h116-l_tram': ('lisbon', 227, 0.5, '297daf2e7e00c592'),
    'n1218h154-l_card': ('lisbon', 301, 0.47, 'cc02c54d0c8eb7b5'),
    # ニューヨーク
    'n1218h170-n_pooh': ('newyork', 328, 0.485, 'f670ce42ce5e6b72'),
    'n1218h78-n_pizza': ('newyork', 150, 0.475, '0c08f21cbb3511f7'),   # 2026-12-26: 帽子のロゴのマークだけを消した(art/logofix1226.py)
    'n1218h154-n_park': ('newyork', 298, 0.49, '266049b82d2ac062'),
    'n1218h131-n_usher': ('newyork', 253, 0.485, 'ec2ced8ef93c317e'),
    'n1218h154-n_lib': ('newyork', 301, 0.515, '4530fe7d8f0a5dcb'),
    'n1218h154-n_night': ('newyork', 301, 0.47, '5b0c8e361820385f'),
    'n1218h154-n_gct': ('newyork', 301, 0.465, '5a1a73b21cd1af89'),
    'n1218h170-n_bell': ('newyork', 328, 0.495, '7ea773c9ff2da85e'),
    'n1218h118-n_cab': ('newyork', 283, 0.471, '75bb70dc70ce93d9'),
    'n1218h154-n_gateag': ('newyork', 301, 0.485, '0f780dfaca2804af'),
    'n1218h154-n_ranger': ('newyork', 301, 0.474, 'e2b9ffa75503df40'),
    'n1218h154-n_church': ('newyork', 298, 0.485, 'd91b12636d641426'),
    'n1218h154-n_ferry': ('newyork', 301, 0.475, '53eb884a22a374d1'),
    'n1218h154-n_bridge': ('newyork', 298, 0.473, '09338906510c3ff0'),   # 2026-12-26: 帽子のロゴのマークだけを消した(art/logofix1226.py)
    'n1218h154-n_brk': ('newyork', 301, 0.473, '55d2137f47772d02'),
    # シドニー
    'n1219h154-s_hat': ('sydney', 301, 0.6, '3cefeeded92919dc'),
    'n1219h123-s_walker': ('sydney', 241, 0.55, 'd1f99268722eab3a'),
    'n1219h154-s_astro': ('sydney', 301, 0.505, '1fe603d790e1bf21'),
    'n1219h116-s_lounge': ('sydney', 224, 0.47, 'b3c01dc42bc8a9dc'),
    'n1219h154-s_market': ('sydney', 298, 0.5, '1997359bdae837f5'),
    'n1219h154-s_coast': ('sydney', 301, 0.5, '52cc9a04284b1b2b'),
    'n1219h154-s_stroll': ('sydney', 301, 0.53, '13ed17fad70380f1'),
    # シンガポール
    'n1220h139-sg_rider': ('singapore', 271, 0.475, '5460a81f9c1fc87b'),
    'n1220h116-sg_night': ('singapore', 227, 0.495, '94bf825244b66bda'),
    'n1220h154-sg_bfly': ('singapore', 301, 0.5, '2dd0f2ff4da2d15c'),
    'n1220h154-sg_tram': ('singapore', 298, 0.516, '79131adbfdfc2b4e'),
    'n1220h154-sg_katong': ('singapore', 298, 0.48, '029e5ff381a5d301'),
    'n1220h154-sg_jewel': ('singapore', 298, 0.5, '2c392c72f4ae9666'),
    'n1220h154-sg_poser': ('singapore', 224, 0.475, '3c0ad2cf7c83bb97'),
    'n1220h154-sg_table': ('singapore', 301, 0.475, 'd9f825d4f28c0c34'),
    'n1220h118-sg_counter': ('singapore', 298, 0.498, '24e58e895fe575e1'),
    'n1220h170-sg_commuter': ('singapore', 331, 0.502, '3fc353c13748992e'),
    'n1220h154-sg_gguide': ('singapore', 298, 0.503, 'f6da2b3ae80cda6e'),
    'n1220h154-sg_dome': ('singapore', 301, 0.485, '5abf05463a77b3b8'),
    'n1220h154-sg_cable': ('singapore', 298, 0.484, '63eceeea7045333e'),
    'n1220h154-sg_show': ('singapore', 301, 0.475, 'ab103a874e1d8426'),
    # バンコク
    'n1221h185-b_pcafe': ('bangkok', 358, 0.5, '9a042cfccb329600'),
    'n1221h123-b_marble': ('bangkok', 241, 0.498, '67de7f8aa5c38fad'),
    'n1221h154-b_yaksha': ('bangkok', 298, 0.483, '3ad336f705942167'),
    'n1221h154-b_gtemple': ('bangkok', 301, 0.485, 'd8cf7c3c6a2412e7'),
    'n1221h154-b_mfoot': ('bangkok', 301, 0.475, '4552b3f833223843'),
    'n1221h154-b_pho': ('bangkok', 301, 0.495, 'ff6cedbedb98e4a2'),
    'n1221h170-b_mthai': ('bangkok', 328, 0.482, '7845d67614ea9fd0'),
    'n1221h131-b_riverside': ('bangkok', 256, 0.48, 'f23b46b7cd82263e'),
    'n1221h154-b_palace': ('bangkok', 298, 0.5, 'ae33c9dc3d8e69a0'),
    'n1221h154-b_ptiger': ('bangkok', 298, 0.5, 'bc483fa5478c67b8'),
    'n1221h177-b_gchange': ('bangkok', 343, 0.487, '7a06c1df9563b5bc'),
    'n1221h154-b_ocean': ('bangkok', 301, 0.475, 'baf9cfe4f9d459f9'),
    'n1221h154-b_arun': ('bangkok', 301, 0.488, '67ec23b22a22a3e6'),
}
MINE = {'n1218h116-l_tower': 0.46, 'n1219h123-s_walker': 0.48, 'n1219h154-s_astro': 0.48, 'n1219h154-s_hat': 0.52, 'n1219h154-s_stroll': 0.47, 'n1219h154-s_coast': 0.47, 'n1217h116-z_lake': 0.492, 'n1218h154-n_lib': 0.49}   # 素材の記録の値(設置のときの測り直しと違った人)
REDRAW = frozenset(P)


def is_redraw(name):
    """絵名(.png つきでもよい)が作り直しの117人か"""
    return os.path.basename(str(name)).split('.png')[0] in P


def head(name):
    """作り直した絵の頭px(素材の画素)。117人でなければ None"""
    v = P.get(name)
    return round(v[1] * v[2]) if v else None


def same_file(path):
    """置いてある PNG が、もらったファイルと1バイトも違わないか"""
    v = P[os.path.basename(path).split('.png')[0]]
    return hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16] == v[3]


def foot_w(path):
    """影の幅 sw = 足もと(下の約20%)の横幅(gen_lonlis_art1218.shadow_w と同じ測り方)"""
    import numpy as np
    from PIL import Image
    al = np.array(Image.open(path).convert('RGBA'))[:, :, 3] > 0
    h = al.shape[0]; cols = np.where(al[int(h * 0.8):].any(axis=0))[0]
    return int(cols.max() - cols.min() + 1)


def problems(path):
    """作り直した絵の素材の見張り。前の「元絵から作り直した絵と画素が同じ・半透明なし・ひとかたまり」の代わり(もらった絵はふちに半透明と、見えないほど小さい離れた粒がある)。
    (1) もらったファイルと1バイトも違わない (2) 四隅が透明 (3) はっきり見える画素(不透明度 半分以上)の97%以上が1つのかたまり=別の物・背景が残っていない。直す所がなければ空の一覧"""
    import numpy as np
    from PIL import Image
    from scipy import ndimage
    out = []; n = os.path.basename(path)
    if not same_file(path): out.append(n + ' もらったファイルと違う')
    im = Image.open(path)
    if im.mode != 'RGBA': return out + [n + ' 透過PNGでない']
    al = np.array(im)[:, :, 3]
    if al[0, 0] or al[0, -1] or al[-1, 0] or al[-1, -1]: out.append(n + ' 四隅が透明でない')
    if im.height != P[n[:-4]][1]: out.append(n + ' 高さが違う')
    op = al >= 128; lab, k = ndimage.label(op, structure=np.ones((3, 3)))
    big = max(ndimage.sum(op, lab, range(1, k + 1))) / op.sum() if k else 0
    if big < .97: out.append('%s いちばん大きいかたまりが %.3f' % (n, big))
    return out
