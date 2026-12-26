# 目立つロゴの直し（2026-12-26 キング）

状態：枝 `logofix1226`。キングが前後の絵を見て判定してから main に入れる。

## 方針（キングの決定）
- 「店は実名にする」（docs/rules.md 5章）はそのまま。会話に出る名前、店・ホテルの看板の文字は変えない。
- 直すのは、目立つロゴそのものを大きく描いた絵、発音カードのブランド名、ドーハの黄色いクマ。色味と場所の感じは残す。
- 1文字だけ変えるような直し方はしない。
- 分け方の目安：マーク（字でない絵のしるし）の幅が、背景の横幅 1536px の 4% 以上なら直す。帽子の2人と駅員は、大きな絵と同じマーク、または前に消すと決めたマークなので直す。

## 直した絵（18枚＋クマ1枚＋カード10枚＋動画1本）
| 場面 | 絵 | 直し方 |
|---|---|---|
| 羽田ゲート | haneda-departure-gate-v2-ow / -star | 機体の社名と尾翼のマークを消す。尾翼の色は残す |
| ナイロビのゲート | nairobi-gate-plane | 同上 |
| ロンドンのゲート | london-gate-plane | 赤白紺の模様を、紺の尾翼と赤い線に |
| ロンドンの地下鉄 | lon-tube / london-tube-entrance-bit / london-airport-info-bit / london-station-info-bit | 赤い丸を赤い四角の板に。青い板と「UNDERGROUND」の字は残す |
| 駅員・橋の人・ピザ屋 | n1218h154-l_platform / n1218h154-n_bridge / n1218h78-n_pizza | 帽子のマークを消す |
| フランクフルト空港 | frankfurt-airport-info-hall-bit | しるしを消し「Frankfurt Airport」の字だけに |
| フランクフルトの切符売り場 | frankfurt-reisezentrum-bit | 四角いしるし2つを消す |
| ローマの空港の駅 | rome-airport-station-bit | しるしを消し、「Leonardo Express」「Trenitalia」はふつうの字に |
| ローマの空港のパン屋 | rome-airport-bakery-bit | 丸い紋章を、桃色の板と「PANELLA」の字に |
| シドニーの郵便局 | syd-post-office | 丸いしるし3つを封筒の絵に |
| シドニーの免税店 | sydney-dutyfree-bit | 赤いしるしだけ消す。「HEINEMANN」の字は残す |
| シンガポールの窓口 | sin-airport-counter | かばんのしるし、花のしるし、地球にのった文字を消す。店名の字は残す |
| ドーハの南の広場 | doha-lampbear-v1 | 黄色い大きなクマのまま、かさのない頭・首巻き・手をふる姿に |
| カラオケの動画 | travel-together-telop.mp4 | 羽田の場面（約5秒・141コマ）の尾翼のマークと機体の社名を消す。長さとコマ数は同じ |

## 発音カード
McDonald's→clock、Starbucks→market、Nike→smile、Costco→globe、IKEA→sleep、Adidas→meal、Oreo→soap、Porsche→door、Chevrolet→fish、Chipotle→cherry。
正本の2つの表（docs/materials/phonics-cards-v3）とカードの絵、つまずき検出の語をそろえて変えた。例文・まとまり・カードの選び方の順番は変えていない。

## 作り方と確かめ方
- 道具：`tour-src/art/logofix1226.py`・`cards1226.py`・`video1226.py`。元の絵（bf9aca2）から毎回同じ結果になる。
- 恒常テスト：`tour-src/tests/test_logofix1226.py`。元の webp と画素で比べる3本のテストは、同じ直しをかけた結果と比べる形にした。羽田のゲート2枚と人物3人は、確かめた版の記録を新しくした。
