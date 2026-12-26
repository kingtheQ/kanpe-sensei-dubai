# 言えなかった音 → カード対応表（sound-to-card-map）

作成：2026-11-27（PM・おちゃ）。用途：合宿（マッチョルル）で出すカードの選択ロジック用。
キング決定（2026-11-27）：「ヘルプボタンを使い切ったらマッチョルルになってカードを使う。そのたびに1枚。できたら言えない発音に関連したカードを1枚チョイスしてほしい」

## 実装向けの使い方

1. プレイヤーがつまずいた（ヘルプを使い切った）セリフ・単語から、**下表の「つまずき検出の目安」に当たる音・綴り**を探す。
2. 当たったカードを1枚出す。複数当たったら **優先順位：紛らわしいペア（#40–43）＞ 個別の音（#23–39）＞ 母音（#3–22）＞ #1・#2** の順で、より具体的なものを優先する。
3. どれにも当たらない場合は、その場のセリフに含まれる語が「代表語」列にあるカードを出す。それも無ければ未使用カードから順に出す（フォールバック）。
4. 検出は綴りベースの簡易マッチでよい（完全な音声解析はしない）。目安列の綴りパターンが単語に含まれていれば候補にする。

## 対応表（全43カード）

| # | カード（ファイル） | 対象パターン | IPA | 代表語（カードの6語） | つまずき検出の目安（この音・綴りで言えなかったらこのカード） |
|---|---|---|---|---|---|
| 1 | -ill（card-ill-v3.png） | -ill | /ɪl/ | skill / drill / grill / chill / mill / pill | 語尾の「ill」で詰まる。l の前で母音が消える語（will, full 系も含む） |
| 2 | thr（card-thr-v3.png） | thr | /θr/ | three / thrill / thriller / throw / through / three-point | 「thr-」で始まる語。th の後に r が続いて舌が回らない |
| 3 | a（card-a-v3.png） | a | /æ/ | cat / map / hat / bat / battery / glasses | 短い「ア」と「エ」の中間の音。bag, cap, apple 系の a を「アー」と伸ばしてしまう |
| 4 | e（card-e-v3.png） | e | /e/ | bed / red / pen / menu / escalator / ten | 短い「エ」。egg, desk, pencil 系。escalator のような長い語の頭の e |
| 5 | i（card-i-v3.png） | i | /ɪ/ | ship / Christmas / milk / pink / sit / pig | 短い「イ」。sit を「シット」と sh で言ってしまう、fish, milk 系 |
| 6 | o（card-o-v3.png） | o | /ɒ/ | dog / hot / box / coffee / shop / clock | 短い「オ」。hot, coffee の頭の音を「オー」と伸ばしてしまう |
| 7 | u（card-u-v3.png） | u | /ʌ/ | cut / bus / cup / umbrella / duck / butter | 短い「ア」。bus, cup 系。butter の弾く tt もここ（カタカナ欄で担う） |
| 8 | a-e（card-ae-v3.png） | a-e | /eɪ/ | cake / grape / name / plate / toothpaste / complaint | 語尾の e を読んでしまう／「エイ」と伸ばせない。cake, plate, café, complaint（ai）系 |
| 9 | i-e（card-ie-v3.png） | i-e | /aɪ/ | rice / ice / fries / time / smile / nice | 「アイ」と伸ばせない。rice, time, smile 系 |
| 10 | o-e（card-oe-v3.png） | o-e | /oʊ/ | home / nose / rose / phone / notebook / globe | 「オ」で止めて「オウ」と伸ばせない。phone, notebook, globe 系 |
| 11 | ee（card-ee-v3.png） | ee | /iː/ | three / cheese / sleep / tree / see / Peanuts | 長い「イー」を短く切ってしまう。cheese, Peanuts の語尾 -ts もここ |
| 12 | ea（card-ea-v3.png） | ea | /iː/ | beach / seat / tea / eat / please / meal | ea の「イー」。beach を短く言う、meal, seat 系 |
| 13 | oo（card-oo1-v3.png） | oo | /uː/ | moon / room / food / computer / shampoo / juice | 長い「ウー」。juice を平板に言う、computer の真ん中、shampoo の後ろ系 |
| 14 | oo（card-oo2-v3.png） | oo | /ʊ/ | book / look / good / cook / foot / buffet | 短い「ウ」。book, good 系。buffet の頭の音もここ |
| 15 | ou·ow（card-ou-v3.png） | ou·ow | /aʊ/ | house / mouse / out / outlet / now / towel | 「アウ」の二重母音。outlet の OUT、towel の「アウェ」系 |
| 16 | oa·ow（card-oa-v3.png） | oa·ow | /oʊ/ | snow / soap / coat / window / stroller / road | 「オウ」の二重母音。window の語尾、soap, stroller 系 |
| 17 | ay·ai（card-ay-v3.png） | ay·ai | /eɪ/ | day / train / rain / latte / paper / say | 「エイ」の二重母音。train, paper, latte の語尾系 |
| 18 | oy·oi（card-oy-v3.png） | oy·oi | /ɔɪ/ | boy / toy / coin / join / point / toilet | 「オイ」の二重母音。toilet, coin 系 |
| 19 | ar（card-ar-v3.png） | ar | /ɑːr/ | car / park / star / card / market / apartment | r を効かせられない「アー」。card, market の頭、apartment の真ん中系 |
| 20 | er·ir·ur（card-er-v3.png） | er·ir·ur | /ɜːr/ | bird / girl / world / shirt / first / worker | 「アー」と平たく言う曖昧な r 母音。girl, world, worker 系（難関） |
| 21 | or（card-or-v3.png） | or | /ɔːr/ | fork / corn / door / water / floor / morning | 「オー」＋r。fork の語尾 k、door, water の弾く T（カタカナ欄で担う）系 |
| 22 | air（card-air-v3.png） | air | /eər/ | hair / chair / airport / stairs / pair / bear | 「エア」の音。chair, airport 系 ※beer はこのカードに入れていない（場面側。§備考） |
| 23 | th（card-th1-v3.png） | th | /θ/ | think / thing / thank / bath / month / toothbrush | 舌を出す th を「ス／シ」で言ってしまう。thank, toothbrush 系 |
| 24 | th（card-th2-v3.png） | th | /ð/ | this / that / mother / father / brother / weather | 濁る th を「ザ／ダ」で言ってしまう。this, weather 系 |
| 25 | sh（card-sh-v3.png） | sh | /ʃ/ | sheep / shop / shoes / wash / tissue / fish | 「シ」の音の出し分け。fish の語尾、tissue の ss もここ |
| 26 | ch（card-ch-v3.png） | ch | /tʃ/ | cheese / beach / chicken / lunch / keychain / cherry | 「チ」の音。chicken, cherry, keychain 系 |
| 27 | tch（card-tch-v3.png） | tch | /tʃ/ | kitchen / catch / match / switch / pitch / watch | 語尾の tch。watch, switch 系 |
| 28 | ph（card-ph-v3.png） | ph | /f/ | photo / elephant / dolphin / alphabet / furniture / trophy | f の音（上の歯を下唇に当てる）。photo, furniture 系。ph の綴りも目安 |
| 29 | wh（card-wh-v3.png） | wh | /w/ | white / where / when / what / wheel / whale | wh- で始まる疑問詞。where, what 系 |
| 30 | ck（card-ck-v3.png） | ck | /k/ | black / ticket / back / sticker / neck / rock | 語尾の ck／k を落としてしまう。ticket, sticker 系 |
| 31 | ng（card-ng-v3.png） | ng | /ŋ/ | sing / king / ring / song / long / wing | 語尾の ng を「ング」とはっきり言ってしまう。sing, long 系 |
| 32 | nk（card-nk-v3.png） | nk | /ŋk/ | sink / drink / bank / pink / trunk / monkey | nk のつながり。drink, bank 系 |
| 33 | qu（card-qu-v3.png） | qu | /kw/ | queen / quick / question / quiet / quiz / square | qu の「クワ」。question, quiet 系 |
| 34 | -ight（card-ight-v3.png） | -ight | /aɪt/ | right / light / night / flight / bright / sight | gh を読んでしまう／「アイト」と伸ばせない。flight, night 系 |
| 35 | -all（card-all-v3.png） | -all | /ɔːl/ | ball / call / small / tall / wall / fall | all の「オー」＋l。call, small 系 |
| 36 | -old（card-old-v3.png） | -old | /oʊld/ | cold / gold / old / hold / sold / told | old のつながり。cold, sold 系 |
| 37 | v（card-v-v3.png） | v | /v/ | very / visa / love / river / elevator / every | v を b で言ってしまう（唇をかまない）。visa, elevator, very 系（最重要級） |
| 38 | aw·au（card-aw-v3.png） | aw·au | /ɔː/ | sauce / draw / saw / paw / orange / august | 「オー」の長い音。sauce, orange の頭の or（＝/ɔː/）もここ |
| 39 | kn·wr（card-kn-v3.png） | kn·wr | /n/・/r/ | knife / knee / know / write / wrist / wrap | 読まない k・w を読んでしまう。know, write 系 |
| 40 | r·l（card-pair-rl-v3.png） | r·l 対 | /r/・/l/ | rice / lice / right / light / road / load | R と L の言い分け全般。rice/lice, right/light の取り違え |
| 41 | ee·i（card-pair-ee-v3.png） | ee·i 対 | /iː/・/ɪ/ | beach / bitch / sheet / shit / sheep / ship | 長い「イー」と短い「イ」の言い分け。beach, sheet, sheep/ship 系（ヤバい系含む） |
| 42 | th·s（card-pair-th-v3.png） | th·s 対 | /θ/・/s/ | three / free / think / sink / sing / thing | th と s の言い分け。three/free, think/sink 系 |
| 43 | a·u·e（card-pair-vowel-v3.png） | a·u·e 対 | /æ/・/ʌ/・/e/ | cat / cut / bed / bad / hat / heart | 短母音3つの言い分け。cat/cut, bed/bad 系 ※最小対ドリル専用のため紛れ込ませ語は入れていない |

## 備考

- 配置表（placement-table.md）で入れ替えた新語（battery, glasses, menu, escalator, Christmas, coffee, clock, umbrella, butter, toothpaste, complaint, fries, smile, notebook, globe, sleep, Peanuts, meal, computer, shampoo, buffet, outlet, towel, soap, stroller, paper, latte, toilet, market, apartment, worker, door, water, toothbrush, fish, tissue, cherry, keychain, furniture, sticker, elevator, visa, orange）はすべて代表語に含めた。
- beer はカードに入れず場面側（ロンドンのパブ／カフェの注文セリフ "A glass of beer, please."）。そのため #22 の検出目安に beer は含めない。bear でつまずいた場合は #22 を出す。
- 間引きで場面送りにした4語（mechanical pencil, custom-made, café, stapler）はカードに無いので、この対応表には出てこない。詳細は `regen-2026-11-27-memo.md`。
- 2026-12-26（キング）：ブランド名の10語を、同じ音の一般の言葉に変えた。McDonald's→clock／Starbucks→market／Nike→smile／Costco→globe／IKEA→sleep／Adidas→meal／Oreo→soap／Porsche→door／Chevrolet→fish／Chipotle→cherry。理由：教材として前面に出るため。カードの絵は `tour-src/art/cards1226.py` で1マスだけ描き直した。
