# 正式アプリアイコンの差し替え 報告 v1（2026-12-25）

## 結果
- Android版（非公開のAndroid用リポジトリ）の仮アイコンを、正式版の2層アイコンに差し替えて main に入れた（コミット e201a97）。公開・提出はしていない。
- ストア掲載用512は同リポジトリの `store/`。Play は32bit PNG指定のため、画素が同じ32bit版（`kuukoueigo-icon-512-32bit.png`）も置いた。

## 数字（組み立て：Actions run 51673140820・成功・lint エラー0／警告2）
| 指標 | 見本（渡された画像） | APK | AAB |
|---|---|---|---|
| 背景 432x432 の違う画素 | 0 | 0 | 0 |
| 前景 432x432 の違う画素 | 0 | 0 | 0 |
| ファイルのバイト一致 | — | 一致 | 一致 |
| 円・角丸・四角の型で欠ける2人の画素 | 0 | 0 | 0 |

中心からの最大距離 128.2px（安全円の上限132px）。

## 未確認
- スマホ実機の見え方。
- monochrome の層は入れていない（絵の色を変えない指定のため）。端末の「テーマアイコン」をオンにすると、Android 16 QPR2 以降は色が自動で変わることがある。

## 参考にしたURL
- https://developer.android.com/distribute/google-play/resources/icon-design-specifications
- https://developer.android.com/develop/ui/compose/system/icon_design_adaptive
