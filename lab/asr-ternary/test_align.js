const assert = require('assert');
const { align } = require('./align.js');
// 1 全部通った（大文字・句読点は無視）
let r = align('Could I have a coffee, please?', 'could i have a coffee please');
assert.strictEqual(r.passed, 6); assert.deepStrictEqual(r.purple, []);
// 2 カタカナ寄りで1語が別語に聞こえた → 紫になる
r = align('I would like a cross', 'I would like a course');
assert.notStrictEqual(r.words[4].status, 'ok'); assert.deepStrictEqual(r.purple, ['course']); // 綴りの近さは発音の近さではない: near/wrong の区別は目安
// 3 まったく別の語（r/l の取り違え。綴りが遠い）
r = align('The light is red', 'The right is red');
assert.strictEqual(r.words[1].status, 'near'); assert.strictEqual(r.passed, 3);
// 4 語が落ちた
r = align('Where is the gate', 'where the gate');
assert.strictEqual(r.words[1].status, 'missing'); assert.strictEqual(r.passed, 3); assert.deepStrictEqual(r.purple, []);
// 5 余計な語が入った
r = align('Thank you', 'thank you very much');
assert.strictEqual(r.passed, 2); assert.deepStrictEqual(r.extra, ['very', 'much']);
// 6 別言語に流れた出力（Parakeet v3 のリスク）→ 全部 wrong/missing で通らない
r = align('Good morning', 'buon giorno');
assert.strictEqual(r.passed, 0);
console.log('align tests OK (6/6)');
