// 期待文と「聞こえた文」を単語単位で突き合わせる（紫の聞き返し／通った・通ってない用）。
// モデルに依存しない純粋関数。ブラウザでも node でも動く。
(function (root) {
  function norm(s) {
    return String(s || '').toLowerCase().replace(/[’‘]/g, "'")
      .replace(/[^a-z0-9' ]+/g, ' ').split(/\s+/).filter(Boolean);
  }
  function lev(a, b) {
    const m = a.length, n = b.length, d = [];
    for (let i = 0; i <= m; i++) { d[i] = [i]; }
    for (let j = 1; j <= n; j++) d[0][j] = j;
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++)
      d[i][j] = Math.min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (a[i-1] === b[j-1] ? 0 : 1));
    return d[m][n];
  }
  // 戻り値: { words:[{expected, heard, status}], passed, total, purple:[heard...] }
  // status: ok（通った）/ near（綴りが近い別語）/ wrong（別の語）/ missing（聞こえない）
  function align(expectedText, heardText) {
    const e = norm(expectedText), h = norm(heardText);
    const m = e.length, n = h.length;
    const cost = (i, j) => e[i] === h[j] ? 0 : 1;
    const d = [];
    for (let i = 0; i <= m; i++) { d[i] = []; for (let j = 0; j <= n; j++) d[i][j] = 0; }
    for (let i = 1; i <= m; i++) d[i][0] = i;
    for (let j = 1; j <= n; j++) d[0][j] = j;
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++)
      d[i][j] = Math.min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + cost(i-1, j-1));
    const out = []; const extra = [];
    let i = m, j = n;
    while (i > 0 || j > 0) {
      if (i > 0 && j > 0 && d[i][j] === d[i-1][j-1] + cost(i-1, j-1)) {
        const same = e[i-1] === h[j-1];
        let st = 'ok';
        if (!same) { const r = lev(e[i-1], h[j-1]) / Math.max(e[i-1].length, h[j-1].length); st = r <= 0.34 ? 'near' : 'wrong'; }
        out.push({ expected: e[i-1], heard: h[j-1], status: st }); i--; j--;
      } else if (i > 0 && d[i][j] === d[i-1][j] + 1) {
        out.push({ expected: e[i-1], heard: null, status: 'missing' }); i--;
      } else { extra.push(h[j-1]); j--; }
    }
    out.reverse();
    const passed = out.filter(w => w.status === 'ok').length;
    const purple = out.filter(w => w.status === 'near' || w.status === 'wrong').map(w => w.heard);
    return { words: out, passed, total: m, purple, extra: extra.reverse() };
  }
  const api = { norm, align };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.AsrAlign = api;
})(typeof self !== 'undefined' ? self : this);
