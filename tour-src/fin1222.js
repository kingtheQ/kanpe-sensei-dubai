/* ===== 2026-12-22夜(キング実機・ドーハ本番「砕けた会話のあとの締めの言葉が不自然」): 会話の最後の、相手の締めの一言 =====
   前: 最後の番でも、共通の相槌(THANKS: Okay. / Got it. / Understood. / Very well. / Noted. …)から無作為に1つ。
   後: 最後の番(その番に相手の一言 rep がないとき)は、場面ごとに決めた締め(d.fin。tour-src/fin1222_data.py が人物とキングの最後の台詞から決める)を言う。
       d.fin が '' の場面は言わない(最後の相手がルル)。d.fin のない場面(その場で作る場面など)は、今までの相槌から硬い一言(FIN_STIFF)だけ外して選ぶ。
   途中の番の相槌・言い直して通じたときの「Oh, close!」(G.ack)・羽田と窓口の日本語の相槌(ja223)は今までどおり。 */
var FIN_STIFF=/^(?:got it|understood|very well|noted|certainly)\b/i;
function fin1222(){
 try{var S=G.scene,T=S&&S.turns&&S.turns[G.ti];
  if(!S||G.camp||!T||G.ti!==S.turns.length-1||T.rep||(S.d&&S.d.camp78))return null;
  var f=S.d&&S.d.fin;if(typeof f==='string')return f;
  for(var i=0;i<8;i++){var a=pickAck();if(!FIN_STIFF.test(a))return a}
  return 'Okay.'}catch(e){return null}}
