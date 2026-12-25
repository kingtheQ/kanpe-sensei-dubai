-- AIの返事・手紙の知らせ(POST /report)を置く表。Cloudflare D1 に1回だけ作る。
-- 書くのは5つだけ: 時刻・場面の種類・町・理由・AIの文。声・遊んでいる人の発言・IPアドレス・端末の番号は書かない。60日で消える(worker.js)。
CREATE TABLE IF NOT EXISTS ai_reports (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  at INTEGER NOT NULL,
  place TEXT NOT NULL,
  city TEXT NOT NULL,
  why TEXT NOT NULL,
  text TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS ai_reports_at ON ai_reports (at);
