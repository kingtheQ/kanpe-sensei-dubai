# テストを GitHub Actions で回す(tour-src/ci)

push のたびに、`tour-src/tests/test_*.py`(ブラウザのテストを含む)と node のテスト2本(`relay/test/worker.test.mjs`・`lab/asr-ternary/test_align.js`)を全部回す。ワークフローは `.github/workflows/tests.yml`。

## 結果の見かた
- GitHub の「Actions」→ 実行 → **Summary** に表が出る。分類は5つ。
  - **新しい失敗**: 既知の失敗の一覧にないテストが落ちた。CI が赤くなる。注釈にもテストの名前が出る。
  - **既知の失敗**: `known_failures.json` に載っているテストが落ちた。CI は赤くしない。
  - **直った**: 既知の失敗の一覧に載っているのに通った。一覧から消してよい合図(消すまでは赤くしない)。
  - **不安定**: 1回目に失敗し、やり直しで通った。赤くしないが、一覧に出す。
  - **結果がない**: 分割のジョブが最後まで動かなかった。CI が赤くなる(ワークフローが壊れた合図)。
- 失敗したら1回だけやり直す(時間切れ・5分以上かかって落ちたもの・既知の失敗はやり直さない)。
- 失敗したテストの出力は、実行ページの下の成果物 `ci-results-<分割>` の `logs/` にある(14日残る)。

## 決まり
- 使うのは公開リポジトリの標準ランナー(ubuntu-24.04)の無料枠だけ。有料ランナー・Secrets・鍵は使わない。
- テストは1本ずつ別のプロセスで `python3 tour-src/tests/test_x.py` として起動し、終了コード 0 で成功。1つの分割の中では同時に2本ずつ回す(`--jobs 2`)。ただしページを作り直すテスト(中で `build.py` などを動かすもの)は、ほかのテストに書きかけのページを読ませないよう、先に1本ずつ回す(`timings.json` の `"exclusive"` で1本ずつ上書きできる)。時間切れは1本 420秒(`timings.json` の `"timeout"` で1本ずつ上書きできる。終わるのに時間がかかるテストは1500秒、終わらないことが分かっているテストは600秒)。時間切れのときは、別のプロセスグループで動くブラウザも含めて止める。分割の持ち時間は38分(`--budget`)で、使い切ったら残りは「回せなかった」として赤くする(ジョブの上限45分より前に結果を残すため)。終了コードを返さない古いテスト(sys.exit を書いていない9本)は、出力の「NG  」で始まる行で失敗とみなす。そのうち判定の行もないもの(test_routes・test_trip030 など)は、途中で止まったときだけ失敗になる。
- 分割の数は `tests.yml` の `env.SHARDS` と `matrix.shard`(1..N)の2か所。変えるときは両方とジョブ名の「/N」をそろえる(`test_ci_workflow.py` が見張る)。全体の目安は30分以内。長くなったら分割を増やす(無料の同時実行はアカウント全体で20ジョブまで。Pages の公開にも1つ使うので、16にしている)。
- 分割は `timings.json`(前回の秒数)を使って時間がそろうように分ける。新しい時間は実行ごとに成果物 `ci-report` の `timings.json` に出るので、ずれてきたらそれで置きかえる。
- 依存は `requirements.txt`(版を固定)。ブラウザ(Playwright の Chromium)はキャッシュする。日本語フォント(Noto CJK)を入れて回す。
- `test_ci_workflow.py`(恒常テスト・ブラウザ不要)がワークフローの形(権限・アクションの固定・分割の数・全テストの割り当て)を見張る。毎週月曜 3:00(日本時間)にも1回回り、push のない週も壊れていないかを見る。

## 既知の失敗を足す・消す
- `known_failures.json` の `tests` に `"test_x.py": {"note": "理由", "since": "日付", "status": "fail か timeout"}` を足す。理由(note)は必ず書く。
- 直ったら消す。消し忘れても「直った」と表示されるだけで赤くはならない。

## 手元で回す
```
pip install -r tour-src/ci/requirements.txt && python3 -m playwright install chromium
python3 tour-src/ci/run_tests.py --only test_x.py test_y.py
python3 tour-src/ci/run_tests.py --plan --of 16 --jobs 2   # 分割の中身の見積もり
```
