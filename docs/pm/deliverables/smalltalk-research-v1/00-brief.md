# Research brief (shared by all research agents)

Context: A Japanese English-learning game ("空港えいご物語"). The player (Japanese adult, weak at English) travels around the world. We are designing a new feature: "small talk with a stranger" — while waiting (e.g., in a local café, a queue, a waiting area), the player chooses a conversation-opener line, pronounces it, and chats with the stranger sitting next to them. The hidden lesson is the *communication pattern* (how locals start small talk), not grammar. Japanese people usually don't know how to start small talk with strangers.

Your job: for each assigned country/place, research how people there talk with strangers, and write it up in JAPANESE (English opener lines stay in English).

## What to find for each place (one section per place)
1. 知らない人への話しかけ方 — is it normal to start talking with a stranger in a café / queue / waiting place? Who starts, how, with what kind of first line? Differences by setting (city vs. small town, young vs. old) if sources say so.
2. 雑談の話題 — safe topics people actually use; topics to avoid with strangers.
3. 距離感 — physical distance, eye contact, touch, using first names, how personal questions get.
4. 無言の許容度 — is silence comfortable or awkward? Is it fine to not chat, and how do people end a chat politely?
5. よく使う現地のひとこと — a greeting/thanks word locals commonly use even when speaking English (only if sourced).

## Source rules (very important)
- Prefer primary / insider sources: official national tourism or government culture pages (e.g., Visit Finland, This is Finland, Visit Qatar, Hawaii Tourism Authority / Go Hawaii, Tourism Australia, Visit Singapore / Roots.gov.sg, Tourism Authority of Thailand, Magical Kenya, gov.uk etc.), academic research (journal articles, university pages), and people FROM that country writing about their own culture (newspaper columns, national broadcasters like YLE, BBC, ABC, SBS, The Local, Kathimerini, Nation (Kenya), Bangkok Post, Straits Times, Honolulu Star-Advertiser, etc.). The SBS "Cultural Atlas" (culturalatlas.sbs.com.au) is acceptable as a secondary source.
- Generic expat listicles and AI-content sites are weak; use only if nothing better, and mark them 二次・弱.
- Every claim needs: source name, URL, publication date (write 公開日不明 if not shown), and confidence tag: 【確認】(primary/insider source states it), 【有力】(credible secondary), 【未確認】(you could not confirm it — say so plainly). Access date for all: 2026-12-15.
- Actually open the pages (WebFetch) for the key claims; don't rely on search snippets alone.
- NO stereotypes. Describe situations and variation ("in Helsinki cafés people often ... ; with older people ..."), not character judgments ("Finns are cold"). Where sources disagree, show both. Where a popular belief is contradicted by sources, say so.
- If a fact can't be found after real searching (several wordings, official sources), write 【未確認】 and what you searched.

## English opener lines (per place)
Then give 6–8 English opener lines a traveler could naturally say to a stranger next to them *in that place*, fitting the local style you found. Requirements:
- Short (≤ 9 words ideally), everyday easy words, easy to pronounce for Japanese learners. Natural spoken English (no textbook stiffness).
- Label each with its pattern type in Japanese, from: 場所・まわりの物に触れる / 天気 / 相手の持ち物をほめる / おすすめを聞く / 席・順番・物を借りる / 手伝いを申し出る・助けを求める / 地元のことを聞く / 待ち時間・状況を共有する / その他.
- For each line: 1 short natural reply the stranger might give, and 1 follow-up line the traveler can say next.
- Mark which lines are directly based on something a source says locals do (cite which), and which are your composition (書いた: 作成).
- Also give 1–2 polite closing lines ("Enjoy your day!" type) that fit the place.
- Avoid alcohol topics, politics, religion, money/salary, health questions. Don't use real private people's names.

## Output
Write each place to its own file: /home/claude/work/research/<code>.md  (codes: nbo=Kenya, doh=Qatar/Doha, rvn=Finland, ath=Greece, rom=Italy, zur=Switzerland, fra=Germany, lon=UK, lis=Portugal, nyc=USA (New York), hnl=Hawaii, syd=Australia, sin=Singapore, bkk=Thailand). Use this layout:

```
## <国名>（<都市>）
### 1. 話しかけ方
- 内容 … 【確認】出典名, 公開日, URL
...
### 2. 雑談の話題 / 3. 距離感 / 4. 無言の許容度 / 5. 現地のひとこと
### きっかけの一言（英文）
| # | 型 | 英文 | 相手の返事 | 次のひと言 | 根拠 |
### 締めの一言
### 未確認・注意
```
Keep each file roughly 2,500–4,500 Japanese characters. Do NOT edit anything under /home/claude/kanpe-sensei-dubai. Do NOT call any mcp__hearthbot__ tools. Do not install anything. When done, reply with a 5-line summary per place (what was confirmed vs. unconfirmed), nothing else.
