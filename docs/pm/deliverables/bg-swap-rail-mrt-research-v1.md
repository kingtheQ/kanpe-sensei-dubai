# 背景差し替え3件（bkk_rail1・sin_mrt1・fr_syd_trouble）判断材料 v1

2026-12-14 調べ。結論：**3件とも差し替える絵がリポジトリに無いので、差し替えはしていない（コード変更なし）。** 必要な絵は2枚（バンコクの空港鉄道の駅・チャンギのMRT駅）。fr_syd_trouble は sin_mrt1 の背景を借りているので、MRT駅の絵が入れば自動で替わる。

## いまの状態（実物で確認）
| 場面 | art id | いまの背景 | 何がおかしいか |
|---|---|---|---|
| bkk_rail1（空港鉄道の駅員） | `bkkrail`（tour-src/art.js） | bangkok-arrival-v1.png（入国審査ホール） | 駅の場面なのに入国審査ホール。入国審査・列・タクシー乗り場と同じ絵 |
| sin_mrt1（駅の窓口の係） | `sinmrt`（tour-src/art.js） | singapore-arrival-v1.png（入国審査場） | 駅の窓口の場面なのに入国審査場。入国審査・列・税関と同じ絵 |
| fr_syd_trouble（電車の中で飲み物はだめという駅員） | sin_mrt1 を借りる（fr_data.py の tr.art） | 同上 | sin_mrt1 と同じ。台詞は駅・電車の話 |

探した場所：tour/assets/art（bangkok- 8枚・singapore- 11枚。駅の絵なし）、全ブランチ名、プロジェクトの添付、docs/pm（156・159・170・172・201の報告）。159の報告も「正しい背景はリポジトリの中に無い・作画はPM側」で一覧に残していた。ドーハの駅の絵（doha-metro-v1・doha-train-v1）はドーハの看板・内装なので流用しない（159と同じ判断）。

## 必要な絵（2枚）
### 1. バンコク：スワンナプーム空港のエアポート・レイル・リンクの駅（案 `bangkok-rail-v1.png`）
- 場所：空港の地下（B1が切符売り場・改札、B2がホーム）。台詞は「この電車で市内まで行けますか」「機械で切符を買って」「券売機がトークンを出す」「ドアにお気をつけて」。
- 描くもの：B1の切符売り場。タッチ画面の券売機の列、切符の窓口、金属の改札（緑の矢印）、「Airport Rail Link」「City Line」系の案内板、出発までの電光表示。
- 描かないもの：実在のロゴ・店名（これまでの背景と同じ決まり）。
### 2. シンガポール：チャンギ空港MRT駅（案 `singapore-mrt-v1.png`）
- 場所：T2とT3の間の地下。改札がホームと同じ階にあり、両端に窓口（Passenger Service Centre）と券売機、上に長い連絡橋。
- 描くもの：改札と窓口（台詞は窓口でEZ-Linkカードを買う話）、券売機、奥にホーム、路線図（台詞「路線図を見て」）、高い吹き抜け。
- 描かないもの：実在のロゴ。
### 共通の仕様（既存の到着背景と同じ）
- 1536×960・mode 'wide'。ふたり（後ろ姿）は足もと y=884（ルル x=700・キング x=836）。相手はバンコク x=1380、シンガポール x=1000（足もと y=890）。足もとが床に乗るよう、床は y≈660 より下まで広げる（バンコクの到着背景と同じ）。

## 絵が届いたらやること（コード2か所＋テスト2か所）
- tour-src/art.js：`ART.bkkrail` の bg を新しい絵に、`ART.sinmrt` の bg を新しい絵に（fr_syd_trouble は自動で替わる）。
- tour-src/tests/test_bangkok104.py の BGMAP の `bkkrail`、tour-src/tests/test_singapore103.py の BG の `sinmrt` を直す。
- 人物の位置は床の位置に合わせて確認（201の大きさ基準は今のまま）。

## 参考（実写真・説明。配置と空気感のみ参考）
- スワンナプーム駅（地下2層・B1に券売機と窓口）: https://en.wikipedia.org/wiki/Suvarnabhumi_station
- 空港鉄道の乗り方（券売機・トークン・改札・ホームの表示、写真あり。二次情報）: https://thaiest.com/thailand/bangkok/airport-rail-link
- チャンギ空港MRT駅（窓口と改札・券売機・ホーム・連絡橋の写真あり。二次情報）: https://landtransportguru.net/changi-airport-station/

## 確認できていないこと
- 写真そのものの見た目は、上の2ページの写真の説明文で確認した。写真の細部（色・天井）は、絵を作る人が上のページで実物を見ること。
- バンコクの空港鉄道の Express Line は運休中（Wikipedia）。台詞は City Line の話なので影響なし。
