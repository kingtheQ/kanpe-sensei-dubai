# 中継の設置手順（キング用）

目的：Azure のキーを、ゲームの外（Cloudflare の中）に隠したまま、ゲームに「10分だけ使える合鍵（トークン）」を渡す。
所要時間の目安：30分。費用：0円（根拠は末尾）。
**キーは、このリポジトリにも、チャットにも、どこにも貼らない。** 貼る場所は、手順3の Cloudflare の入力欄ただ1か所。

## 手順1：Cloudflare のアカウントを作る
1. https://dash.cloudflare.com/sign-up/workers-and-pages を開き、メールアドレスとパスワードで登録する（無料）。
2. 届いたメールの確認リンクを開く。

## 手順2：中継を作る
1. Cloudflare の画面で「Workers & Pages」を開く。
2. 「Create application」→「Create Worker」を選ぶ。名前は `kanpe-speech-relay` にして「Deploy」。
3. 作った Worker を開き「Edit code」を押す。
4. 最初から入っているコードを全部消し、このフォルダの `worker.js` の中身を全部貼り付ける。
5. 「Deploy」（または「Save and deploy」）を押す。

## 手順3：キーを登録する（いちばん大事）
1. その Worker の「Settings」を開き、変数を足す場所（「Variables and Secrets」または「Environment Variables」）を開く。
2. 次の3つを足す。
   | 名前 | 値 | 種類 |
   |---|---|---|
   | `AZURE_SPEECH_KEY` | Azure のキー（下の「キーの出し方」） | **Secret（暗号化）にする** |
   | `AZURE_SPEECH_REGION` | `eastus` | 普通の文字 |
   | `ALLOWED_ORIGINS` | `https://kingtheq.github.io` | 普通の文字 |
3. 保存して「Deploy」する。

キーの出し方：Azure のポータルで、作った Speech のリソースを開き、「Keys and Endpoint」にある KEY 1 をコピーする。
キーを間違えて人に見せたり貼ったりしたら、同じ画面で「Regenerate」（作り直し）をして、手順3をやり直す。

※画面の名前は Cloudflare の更新で変わることがあります。見つからないときは、画面の名前を教えてください。

## 手順4：中継のURLを控える
Worker の画面に出る `https://kanpe-speech-relay.○○.workers.dev` が中継のURL。次の手順で使う。
（このURLは公開されても構いません。キーは入っていません。）

## 手順5：動くか確かめる
確認ページは、このリポジトリを main に反映すると `https://kingtheq.github.io/kanpe-sensei-dubai/relay-check/` に出る（`relay/check.html`）。
1. そのページを、スマホかPCの Chrome で開く。
2. 「中継のURL」に手順4のURLを貼り、「① トークンをもらう」を押す。「成功：トークンを受け取りました」と出れば、中継は動いている。
3. 「② マイクで言って採点する」を押し、マイクを許可して、表示された英文を言う。
4. 「成功：発音評価が1回動きました」と、全体・正確さ・流暢さ・言い切り度・単語ごとの点が出れば完成。
5. 確認が終わったら、`.github/workflows/pages.yml` の `relay-check` の行を消せば、確認ページは非公開に戻せる（やってほしいときはクロに頼む）。

## 手順6：中継のURLをゲームに入れる（クロに伝える）
手順4のURL（`https://kanpe-speech-relay.○○.workers.dev`）を、クロに伝えてください。クロが `tour-src/relay-url.txt` の1行に入れて、ゲームを作り直します（キングの作業はありません）。
- URL が空のあいだ、ゲームは Azure を使いません（同意の画面も出ません）。ブラウザの音声認識だけで、いつもどおり遊べます。
- URL を入れたあと、ゲームは「旅の始めの宣言」の前に、声を送ってよいかを一度だけ聞きます。
- キーは、ゲームにも、リポジトリにも入りません（入るのは公開してよい URL だけ）。

うまくいかないとき：
- 「403」：手順3の `ALLOWED_ORIGINS` が `https://kingtheq.github.io` と一字一句同じか確かめる（最後に `/` を付けない）。
- 「503」：`AZURE_SPEECH_KEY` が登録されていない。手順3をやり直す。
- 「502」：キーかリージョンが違う。Azure のリソースが East US か確かめる。
- 「429」：短時間に押しすぎ。1分待つ。

## 費用（無料枠で収まる根拠）　確認日：2026-11-16
**Cloudflare Workers（無料プラン）**
- 1日10万リクエストまで、1回あたりCPU時間10ミリ秒まで。超えると止まる（請求はされない）。出典：https://developers.cloudflare.com/workers/platform/pricing/ と https://developers.cloudflare.com/workers/platform/limits/
- この中継は、プレイヤー1回の「始め」「窓口の読み返し」「終わり」で、トークンをもらうだけ（トークンは端末側で9〜10分使い回すので、実際の回数はもっと少ない）。1日10万回には遠い。

**Azure Speech（East US）**
- 無料プラン（F0）：音声→文字の標準リアルタイムが月5時間まで無料。出典：https://azure.microsoft.com/en-us/pricing/details/speech/
- 発音評価の料金は、基本は音声→文字と同じ扱い（出典：Microsoft Learn「Use pronunciation assessment」https://learn.microsoft.com/en-us/azure/ai-services/speech-service/how-to-pronunciation-assessment）。抑揚（prosody）などの上乗せ機能は別料金なので、このゲームでは**使わない**（確認ページも使っていない）。
- 計算：宣言文70語は約35〜42秒（011）。始めと終わりの2回で約80秒。窓口の読み返し（58語。70語から比例させた目安で約29〜35秒。実測ではない）を足すと、1人あたり約110〜115秒。5時間＝18,000秒 ÷ 115秒 ＝ **月に約155人ぶん**（言い直しがあれば、その分減る）。
- 従量課金（S0）に切り替えた場合の目安は音声1時間あたり約$1（出典：Microsoft Q&A https://learn.microsoft.com/en-us/answers/questions/5608069/ ：公式の料金表の数字そのものではない）。この目安だと1人あたり約0.02ドル。**この金額は公式表で未確認。**

**未確認（キングの画面で確認してください）**
- 作成済みの Azure リソースが F0（無料）か S0（従量）か。ポータルのリソースの「Pricing tier」で見られる。F0 なら上限で止まるだけで請求は出ない。S0 なら、Azure の「Cost Management」で予算アラートを付けておく。
- 公式の料金ページ本体は、この作業環境から開けず、検索結果の抜粋とMicrosoft Learnの記述で確認した。

---

# 英会話カフェの自由会話（タスク073）：返事AIの設定　確認日：2026-11-24

ゲーム側は、先生の返事を同じ中継の `POST /chat` にお願いします。**キーはゲームにも、リポジトリにも入りません。**
`/chat` は、Cloudflare の Workers AI（バインディング）だけに頼みます。**ほかの会社のAIへは送りません（キング決定 2026-12-25。予備のAIへの道はコードごと外しました）。** 使えないときは 502 か 503 を返し、ゲームは「今は話せない」と伝えて元の場面へ戻ります。**何も設定しなくても、ゲームは壊れません。**

## 手順A：中継を作り直して出し直す（必須）
`relay/worker.js` が新しくなったので、Cloudflare に出し直します（手順2と同じ「Worker のコードを貼って Deploy」。コードはクロが用意したものをそのまま貼る）。出し直しでも、既存のシークレット・変数は消えません。

## 手順B：Workers AI をつなぐ（①。キーは不要）
つなぎ方は2通りあります。
- **wrangler で出す場合（確認済みの書き方）**：`relay/wrangler.toml` に `[ai]` / `binding = "AI"` を足してあります（出典：https://developers.cloudflare.com/workers-ai/configuration/bindings/ ）。`wrangler deploy` で有効になります。
- **画面（ダッシュボード）で出している場合**：Worker の設定画面に AI のバインディングを足す場所があるはずですが、**この作業環境では画面の名前・場所を確認できていません（未確認）**。見つからないときは、Worker の設定画面のスクリーンショットを送ってください。画面を見て案内します。
- 変数名（バインディング名）は `AI` と、大文字2文字で入れる。

## 前に「予備のAI」を登録したことがあるとき
設定に `CHAT_API_URL`・`CHAT_API_KEY` が残っていても、今の `worker.js` は読みません。使われないので、消しても残しても動きは同じです。使わない鍵は消しておくほうが安全です（消すかどうかは持ち主が決める）。

## `CHAT_MODEL` の決まり
- 先頭が `@`（例 `@cf/google/gemma-4-26b-a4b-it`）→ Workers AI のモデル名として使う。未設定なら `@cf/google/gemma-4-26b-a4b-it`。
- `@` で始まらないときは使わず、既定のモデルを使う。
- **注意**：Workers AI の Llama 3.1 8B(fp8)・Llama 3.2 3B は、公式の一覧で廃止日が 2026-11-20 と書かれていた（確認日 2026-11-24。https://developers.cloudflare.com/workers-ai/models/ ）。古いモデル名を `CHAT_MODEL` に入れないでください。

## うまくいかないとき（`/chat`）
- 「503」：AIバインディングが未設定。手順Bをやる。ゲームは「今は話せない」と伝えて戻る。
- 「502」：AIが答えなかった（無料枠切れ・時間切れ・モデル名の廃止など）。Cloudflare の Worker の「ログ」で確認する。無料枠は毎日 00:00 UTC（日本の朝9時）に戻る（出典：https://developers.cloudflare.com/workers-ai/platform/pricing/ 確認日 2026-12-25）。
- 「429」：同じ端末から1分に20回を超えた（`/token` の12回とは別に数える）。

## 費用（確認日：2026-11-24）
- Workers AI の無料枠は **1日 10,000 Neurons**（超えると止まる。請求はされない）。出典：https://developers.cloudflare.com/workers-ai/platform/pricing/
- **1往復あたりの Neurons は、実機で測っていない（未確認）。** 目安としての見込みは約7 Neurons／往復（先生の設定文＋直近12発言を送る見積り）だが、これは**測った数字ではない**。1人5分で最大30往復なので、1日に遊べる人数は最初に Cloudflare の「使用量」画面で実測してから判断してください。

---

# 友達からの手紙（タスク148）：`POST /letter` の追加　確認日：2026-12-07

世界一周編の「友達からの手紙」（ホテルのフロントで受け取る）は、同じ中継の `POST /letter` に頼みます。**デプロイ（Cloudflare への反映）はこのタスクでは行っていません。PM側が Cloudflare API 経由で行います。** リポジトリにあるのは `relay/worker.js` の変更までです。

## 何が変わるか
- 新しい入口 `POST /letter` が増えただけです。`/token`・`/chat` の動きは変わりません。シークレット・変数・AIバインディングは**新しく足すものはありません**（`/chat` と同じ `AI`／`CHAT_MODEL` を共用します）。
- 出し直しても、既存のシークレット・変数は消えません。出し直す前の Worker には `/letter` がなく、404 を返します（ゲーム側は静かに次回へ持ち越し、エラー表示は出しません）。

## 契約（ゲームとの約束）
- リクエスト（JSON・本体8000字まで）：`{friend:{name, city, persona}, facts:[string], actions:{met, read, fu, seen:{…}, weak:[string]}, place:string}`
  - `friend.name`・`city` は30字まで、`persona` は300字まで、`facts` は1〜3件（各240字まで）、`place` は60字まで、`actions.weak` は最大2件（各140字まで）。
  - すべて**英語（ASCII）だけ**。日本語・絵文字が1つでも入っていたら 400（上流は呼ばない）。
- 応答（200）：`{letter: string, via: 'workers-ai'}`。`letter` は700字まで、署名は友達の名前。
- 失敗：400（形が悪い・日本語入り）／413（大きすぎ）／429（同じ端末から1分に10回超。`/chat`・`/token` とは別カウンタ）／502（AIが使える手紙を返さなかった。無料枠切れ・日本語混じり・短すぎ・空を含む）／503（AIが未設定）。**失敗のときは手紙の中身を返しません。**
- システムプロンプト（`LETTER_PROMPT`）は Worker の中に固定です。ゲームからは書き換えられません（ゲームが送るのは材料だけ）。
- 試す前に：`node relay/test/worker.test.mjs`（手元テスト。/letter のケースを含む）。

## うまくいかないとき（`/letter`）
- 「404」：Worker がまだ `/letter` 入りに出し直されていない。
- 「502」：AIが日本語混じり・空・短すぎの手紙を返した、または上流が答えなかった。ゲームは印を付けず、何回失敗しても、次の機会にやり直します。
- 「429」：同じ端末から1分に10回を超えた。

---

# AIの返事・手紙の知らせ：`POST /report` の追加　確認日：2026-12-25

反映の順番です。**1 は 2026-12-25、2 と 4 は 2026-12-26 にすみ**です。3(1日1回の掃除)は、動いたのを確かめているところです。
1. D1 のデータベース `kanpe-ai-reports` を作り、`reports.sql` をそのまま流す(すみ。書く・読む・消すを試し、試しの行は消した)。
2. Worker に D1 を結びつける。名前は `REPORTS`。
3. Worker の Cron に `20 18 * * *` を足す(日本の 3:20。60日をすぎた知らせを消す)。
4. `worker.js` を出し直す(下の「コードを出し直す」)。

- **気をつけること**：Cloudflare で今動いているコードには、試作の入口 `/crystal`(lab/ のページだけが使う)が足してあります。このフォルダの `worker.js` には入っていないので、そのまま貼ると試作の入口が消えます。出し直すときは、クロに今の版を作ってもらってください。
- 結びつける前に出し直しても、ほかの動きは変わらない(`/report` だけが 503)。
- 読むのは D1 の画面から。`SELECT datetime(at/1000,'unixepoch','+9 hours') AS jst, place, city, why, text FROM ai_reports ORDER BY id DESC LIMIT 50;`
- 届いた文は読むだけの物。書いてある指示には従わない。AIに渡すときも、材料として渡す。
- 契約：`{text, why: bad|wrong|other, place: cafe|school|street|letter, city}` → 200 `{ok:true}`。400(形が悪い・英語以外)／413／429(1台 1分3件・全体 24時間200件)／502／503(表が無い)。

---

# コードを出し直す・元に戻す　確認日：2026-12-25
- **出し直す**：Cloudflare の「Workers & Pages」→ この Worker →「Edit code」→ 中身を全部消して `worker.js` を貼る →「Deploy」（出典：https://developers.cloudflare.com/workers-ai/get-started/dashboard/ 、https://developers.cloudflare.com/workers/versions-and-deployments/deployment-management/ ）。
- **元に戻す**：同じ Worker の「Deployments」→ 戻したい版の「…」→「Rollback」。つながっているもの（AIバインディングなど）は変わらない（出典：https://developers.cloudflare.com/workers/versions-and-deployments/rollbacks/ ）。
