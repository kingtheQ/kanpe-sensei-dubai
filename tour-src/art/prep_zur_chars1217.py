# -*- coding: utf-8 -*-
"""2026-12-17 チューリッヒの話し相手19人(おちゃの素材 zurich-chars-pack)を、背景を透過にして tour/assets/art/npc/ に出す。
使い方: python3 -I tour-src/art/prep_zur_chars1217.py   (元絵は tour-src/art/zur1217-src/。1024×1024 の JPEG。要 Pillow / numpy / scipy)
ルール(キング): 描き直し・色の変更・構図の変更はしない。やることは「切り抜き」と「縮小」だけ。
  切り抜き = 背景(白かクリーム色。四隅の色)に近い色(差 BG_THR 以下)のうち、ふちからつながる画素を透明にする。
            ふちに残った明るい1画素の輪(JPEG のにじみ)は、人物の黒い輪郭線の外側だけ消す。人物の塊だけ残す。
  人物だけ切り取る: 机・カウンター・券売機・手すり・椅子・店の棚など、背景に同じ物が描かれている物は消す(CUT。元絵の座標の四角で消す)。手に持つ物・身につける物は残す。
  縮小 = NEAREST だけ(ドットの粒を保つ。平滑化しない)。
出力名: n1217h<頭px>-<話者ID>.png(頭px=帽子・髪の上端〜あご。art.js の artNHead がこの名前から頭pxを読み、キングの頭に合わせる倍率を決める)。
  立つ相手の頭px = 154.3×背景の倍率 f(キングの頭 140.5×f ×1.098。倍率はほぼ1=縮小の1回だけ)。カウンター越しの係員の頭px = 頭が画面で 118px(小さい背景ではキングの頭の1.08倍)になる値(gen_zurfra_art1217.py の zs は1)。
あごの位置(CHIN) = 顔の肌色の塊の下端+輪郭線(元絵の画素)。コンタクトシート tour-src/tests/zur_chars_sheet.py で目で確認する。"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'zur1217-src')
OUT = os.path.join(HERE, '..', '..', 'tour', 'assets', 'art', 'npc')
BG_THR = 14
LAST = {}
# 元絵のファイル → 話者ID(ファイル名と tour-src/zur_vol_data.py の場面の人物名の突き合わせ。zip の README に表は無い)
FILES = {'01-watch': 'z_watch', '02-chocolate-box': 'z_choc', '03-fondue-staff': 'z_fondue', '04-fondue-neighbor': 'z_fneigh', '05-fondue-bill': 'z_fbill',
         '06-tram-ticket': 'z_zone', '07-tram-passenger': 'z_lost', '08-breakfast': 'z_bfast', '09-checkout': 'z_checkout', '10-lindenhof': 'z_linden',
         '11-church-guide': 'z_gross', '12-church-desk': 'z_frau', '13-alley': 'z_alley', '14-pier': 'z_boat', '15-lake-cafe': 'z_lake',
         '16-chocolate-museum': 'z_lindt', '17-chocolate-shop': 'z_choc2', '18-cheese': 'z_cheese', '19-pajama': 'z_quiet'}
# 背景の倍率 f(art.js の ARTBG253。ふたりの頭は 140.5×f)。立つ相手の頭px = round(154.3×f)。カウンター越し(clerk)は 118px(小さい背景は 1.08×140.5×f)になる頭px = 118/f(zs=1)
F = {'z_watch': 1.1, 'z_choc': 1.1, 'z_fondue': 1.25, 'z_fneigh': 1.25, 'z_fbill': 1.25, 'z_zone': .85, 'z_lost': .85, 'z_bfast': 1.25, 'z_checkout': 1.1, 'z_linden': .8,
     'z_gross': .85, 'z_frau': .8, 'z_alley': .75, 'z_boat': .8, 'z_lake': .75, 'z_lindt': 1.0, 'z_choc2': 1.0, 'z_cheese': .75, 'z_quiet': 1.1}
CLERK = ('z_watch', 'z_choc', 'z_lindt', 'z_choc2', 'z_checkout', 'z_cheese')   # カウンター・売り台の向こうに立つ(clerk)
HEAD = {k: (int(round(min(118.0, 1.08 * 140.5 * F[k]) / F[k])) if k in CLERK else int(round(154.3 * F[k]))) for k in FILES.values()}
# 人物だけ切り取る: 元絵の座標(x0,y0,x1,y1。x1,y1 は含まない)の四角を消す。そのあと人物の塊だけ残す。
# 消す物(背景に同じ物がある): 05=会計の机とレジ 06=券売機(別の塊) 07=吊り革の棒(左は手のところから上、右の棒と手) 08=朝食のワゴン 09=フロントの机とベル 10=石の地面・双眼鏡・立て札(足もとの地面は別の処理)
#   11=パンフレット棚(別の塊) 12=机(別の塊) 13=木箱 14=浮き輪と杭とロープ 15=テーブル(別の塊) 16・17=台(別の塊) 03=椅子(別の塊) 04=リュック・小さな机とカップ・地面の影(椅子は座る場所なので残す)
CUT = {'z_fbill': [(664, 0, 1024, 690), (647, 690, 1024, 1024)],
       'z_lost': [(0, 0, 330, 292), (697, 0, 1024, 1024)],
       'z_bfast': [(0, 640, 428, 1024)],
       'z_checkout': [(662, 0, 1024, 650), (612, 650, 1024, 700), (598, 700, 1024, 1024)],
       'z_alley': [(650, 0, 1024, 770), (612, 770, 1024, 1024)],
       'z_boat': [(665, 0, 1024, 745), (620, 745, 1024, 1024)],
       'z_linden': [(0, 735, 395, 1024), (625, 735, 1024, 1024), (0, 885, 1024, 1024), (645, 690, 1024, 735), (492, 758, 536, 1024)],
       'z_fneigh': [(0, 499, 342, 1024), (0, 751, 467, 1024), (655, 744, 1024, 851), (692, 640, 1024, 1024), (0, 922, 1024, 1024)]}
# 人物のなかに閉じこめられた背景色の穴(椅子の脚のあいだ・ひざのあいだ)は透明にする(四角のなかだけ)
HOLES = {'z_fneigh': [(540, 780, 610, 856), (342, 660, 372, 730)]}
# 色で消す(その色に近い画素を消す。人物の輪郭線とは別の色)。10=足もとの石畳(明るいベージュ)、04=地面の影
SHADOW = {'z_linden': ((395, 752, 625, 1024), 110), 'z_fneigh': ((0, 840, 1024, 1024), 0)}
# あご(切り抜いた絵の上端からの元絵の画素)。顔の肌色の塊の「行ごとの幅」が最大幅の45%を下回る手前の行を基本にし、目で見て線がずれた人だけ直した値
CHIN = {}
# 頭の上端から差し引く高さ(元絵の画素): ニット帽のポンポン(06)は頭に数えない(ほかの人は髪の上端が頭の上端=キングの頭と同じ測り方)
HTOP = {'z_zone': 64}


def redrawn1224(name):
    """2026-12-24 に作り直しの絵(people1224.py の117人)へ替えた絵名か。前の元絵から作った絵で上書きしない"""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import people1224; return people1224.is_redraw(name)


def cutout(stem, key=None):
    a = np.array(Image.open(os.path.join(SRC, stem + '.jpg')).convert('RGB')).astype(int)
    h, w = a.shape[:2]
    bg = np.median(np.concatenate([a[:12, :12].reshape(-1, 3), a[:12, -12:].reshape(-1, 3), a[-12:, :12].reshape(-1, 3), a[-12:, -12:].reshape(-1, 3)]), axis=0)
    lab, _ = ndimage.label(np.abs(a - bg).max(axis=2) <= BG_THR)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fg = ~np.isin(lab, list(edge))
    for (x0, y0, x1, y1) in CUT.get(key, []): fg[y0:y1, x0:x1] = False
    if key in SHADOW:   # 地面の明るい色(輝度が lim より高く、色味が薄い)の画素を、四角のなかで消す。箱の中の人物の画素は輝度が低い
        (x0, y0, x1, y1), lim = SHADOW[key]
        sub = a[y0:y1, x0:x1]; lum = sub.mean(axis=2)
        if key == 'z_fneigh':   # 地面の影: 背景色より少し暗いベージュ(R 195〜225・G 180〜212・B 150〜190 でほぼ灰褐色)
            m = (np.abs(sub - np.array([213, 199, 170])).max(axis=2) <= 16)
        else:
            m = lum > lim
        fg[y0:y1, x0:x1] &= ~m
    for (x0, y0, x1, y1) in HOLES.get(key, []):
        fg[y0:y1, x0:x1] &= ~(np.abs(a[y0:y1, x0:x1] - bg).max(axis=2) <= BG_THR)
    # ふちの1画素の輪: 背景に接する画素のうち明るい(最大チャンネル>150)ものを2回までむく(人物の輪郭線は黒いので残る)
    for _ in range(2):
        er = ndimage.binary_erosion(fg, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]]))
        rim = fg & ~er & (a.max(axis=2) > 150)
        fg = fg & ~rim
    l2, n = ndimage.label(fg)
    keep = l2 == (int(np.argmax(ndimage.sum(fg, l2, range(1, n + 1)))) + 1)
    im = Image.fromarray(np.dstack([a * keep[:, :, None], keep * 255]).astype(np.uint8), 'RGBA')
    LAST[key] = im.getchannel('A').getbbox()   # 切り抜きの元絵での位置(確認用)
    return im.crop(LAST[key])


def face_chin(im):
    """切り抜いた絵の、あごの行(顔の肌色の塊=上半分にある最大の塊。行ごとの左右の幅が最大の97%に達した行から、幅が45%を下回る手前まで)"""
    a = np.array(im.convert('RGB')).astype(int); al = np.array(im.getchannel('A')) > 0
    skin = (a[:, :, 0] > 225) & (a[:, :, 1] > 165) & (a[:, :, 1] < 225) & (a[:, :, 2] > 110) & (a[:, :, 2] < 190) & al
    sl, sn = ndimage.label(skin)
    sizes = ndimage.sum(skin, sl, range(1, sn + 1))
    for i in np.argsort(sizes)[::-1][:6]:
        m = sl == i + 1
        if np.where(m)[0].mean() < im.height * .5:
            break
    wd = np.array([(np.ptp(np.where(m[r])[0]) + 1) if m[r].any() else 0 for r in range(im.height)])
    r = int(np.argmax(wd >= 0.97 * wd.max()))
    while r < im.height - 1 and wd[r + 1] >= 0.45 * wd.max():
        r += 1
    return r + 1


def render(stem, key):
    im = cutout(stem, key)
    chin = CHIN.get(key) or face_chin(im)
    k = HEAD[key] / (chin - HTOP.get(key, 0))
    out = im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.NEAREST)
    a = np.array(out); lab, n = ndimage.label(a[:, :, 3] > 0, structure=np.ones((3, 3)))   # 縮小でちぎれた数画素のごみ(斜めにもつながらない塊)は消す
    if n > 1:
        a[lab != (int(np.argmax(ndimage.sum(lab > 0, lab, range(1, n + 1)))) + 1)] = 0; out = Image.fromarray(a, 'RGBA')
    return im, chin, out


def main():
    os.makedirs(OUT, exist_ok=True)
    for stem, key in FILES.items():
        im, chin, out = render(stem, key)
        name = 'n1217h%d-%s.png' % (HEAD[key], key)
        if redrawn1224(name): print('2026-12-24 の作り直しの絵なので上書きしない', name); continue
        out.save(os.path.join(OUT, name))
        print('%-22s %4dx%-4d あご%3d → %-26s %3dx%-3d (頭 %d・全身 %.2f頭身)' % (stem, im.width, im.height, chin, name, out.width, out.height, HEAD[key], im.height / chin))


if __name__ == '__main__':
    main()
