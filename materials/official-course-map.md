# Source map - Context Engineering

Internal. Single track, 6 sessions of 45 minutes, codes a1 to a6; say "session 1" to "session 6" on pages.
For people who write decent prompts and now build or run an assistant. Basic Python helps. Sessions 1 and 2 also work without code.
Result: an assistant of their own (or the practice one) whose context is mapped, budgeted, and shown to be better with a before-and-after report.

## 1. Sessions
| Session | Makes | Exercise mode |
|---|---|---|
| 1 What does it actually see? | a context map with a size for each part | none; starter map_request.py |
| 2 Give every part a budget | a one-page context budget: always, when needed, never | data-mode="budget" (replies and chat) |
| 3 Fetch less, but the right part | a retrieval rule with a limit | data-mode="search" (handbook) |
| 4 Trim what the tools send back | a trimming function with a test | data-mode="tools" (fields and replies); starter trim.py |
| 5 Long chats and memory | a memory policy: keep, summarise, forget | data-mode="full" (all four) |
| 6 Prove it helped | a before-and-after report and a 5-minute demo | none; starter report.py |

## 2. Seams (link once, do not reteach). Base https://phoebefu6.github.io/<slug>/
learn-prompt-engineering-with-phoebe (wording, where to put long documents; s1) · learn-rag-with-phoebe (building search: chunks, embeddings, reranking; s3) ·
learn-ai-agents-with-phoebe (loops, tools, guardrails; s4) · learn-mcp-with-phoebe (connecting tools; s4) · learn-llm-inference-with-phoebe (cache prices, serving; s2) ·
learn-agent-secrets-access-with-phoebe (keys and private data out of the window; s5) · learn-ai-evals-with-phoebe (full evaluation; s6)

## 3. Running case: all constructed
Skerrow Ferries is a constructed ferry company. Its assistant helps staff at the ticket desk in Northhaven on a storm day. Staff write, the assistant answers; passengers never talk to it.
Roles only, no names; they/them: the person at the desk, the duty manager, the deck crew, the person who runs the assistant. Say on pages: "Skerrow Ferries and its storm day are constructed. The programs and their numbers are real: you can run them."
The day: 40 turns (a turn = one message from staff and one answer). Every turn sends ONE complete request. Window in this exercise: 10,000 tokens (made small on purpose, so one day can fill it).
Parts of a request: instructions and tool descriptions 363 tokens; handbook, 20 parts, 2,077; chat (2,020 at turn 40); tool replies; the question.
A sailing list has 22 sailings with 17 fields: 2,163 tokens raw; 1,193 with the 11 needed fields; 347 with 3 fields (sailing, status, departs). Ten tool replies arrive in the day (9 sailing lists, 1 booking).
Not needed fields: crew_code, tide_table_ref, fuel_plan, berth, last_updated_by, record_uuid.

Key turns: 2 booking 2207 needs the lift, moved to SK108 at 13:15 · 6 storm rule: changes free until 12:00 · 11 duty manager agrees 40 pounds for booking 2231 · 14 booking 2240, camper, 742 cm long (tool reply) · 21 rule changes: free until 18:00 · 26 new list: SK114 and SK117 cancelled · 28 booking 2219 lost a bag, call before 19:00 · 37 booking 2252 wants a refund of 210 pounds.
Twelve questions, at turns 4, 9, 18, 20, 24, 27, 30, 31, 33, 35, 38, 40. Each is: ready (all facts in view), missing, old version too (the new AND the old fact are in view), or too big (request does not fit, fails).

REAL RUNS (exact numbers)
- map_request.py --turn 26, everything: about 19,128 tokens, window 10,000, too big by 9,128. Tool replies 15,305 = 80%; handbook 2,077 = 11%; chat 1,368 = 7%; instructions 363 = 2%; question 15.
- --turn 4, everything: 4,819 tokens: handbook 43%, tool replies 2,174 = 45%, instructions 8%, chat 4%.
- --turn 26, best design: 2,261 tokens: tool replies 1,199 (53%), instructions 363 (16%), handbook 318 (14%), chat 309 (14%), notes 57 (3%).
- Everything for the whole day: 2 of 12 ready; 28 of 40 requests too big, the first at turn 13; largest 24,130.
Session 2 (whole handbook, 11 fields): keep all replies + all chat: 4 ready, 19 requests too big from turn 22, largest 15,302. Keep all replies + recent chat: 4 ready, 18 too big. NEWEST reply + all chat: 10 ready, none too big, 184,979 tokens (turn 24 old version too; turn 33 missing). Newest reply + recent chat: 8 ready, 154,410 tokens (18, 30, 33, 40 missing). Lesson: cut old tool replies first; cutting the chat loses facts.
Session 3 (11 fields, newest reply, notes): all of the handbook 12 ready, 156,423 tokens, $0.31; best part 10 ready, 77,598 (31 insulin, 35 school group missing); best 3 parts 11 ready, 86,040 (31 missing); best 3 with a word list 12 ready, 86,029, $0.17.
  Why 31 fails: staff say "insulin" and "cold"; the handbook says "medicine" and "low temperature". The search chose Passengers with reduced mobility; Complaints; Pets and other animals. With the list: Medical items on board comes first. Why 35 needs 3 parts: it needs Food and drink during a delay AND Groups and schools, which came second and third.
  The search is the simplest that works: a part scores for each word it shares with the question, rare words count more. Not a vector search.
Session 4 (best 3 with list, notes): raw + all replies: 2 ready, 25 requests too big from turn 16, largest 20,762. raw + newest: 12 ready, 122,207 tokens. 11 fields + all: 7 ready, 9 too big from turn 32, turn 27 old version too. 11 fields + newest: 12 ready, 86,029. 3 fields + all: 10 ready, 114,216 (9 missing, 27 old version too). 3 fields + newest: 11 ready, 54,640 (turn 9 missing: the height limit was cut).
  trim.py with 3 fields: "Before: 2,163 tokens, 17 fields. After: 347 tokens, 3 fields." then four lines "cannot answer: ..." and "4 of 5 questions lost their facts."
  Turn 27: with all replies, SK114 is "running" in six older lists and "cancelled" in the newest.
Session 5 (best 3 with list, 11 fields, newest reply): all chat 10 ready, 114,585 (24 old version too, 33 missing); recent only 8 ready, 84,016 (18, 30, 33, 40 missing); summary and recent 8 ready, 88,615 (18, 30, 33 missing, 24 old version too); notes and recent 12 ready, 86,029. At turn 40 the summary has 272 tokens, the notes 87.
  The summary is ONE short sentence for each older turn, written by us in advance: "A payment for booking 2231 was agreed." loses the 40 pounds; "Booking 2207 was moved to a later sailing." loses the lift. A real model's summary will differ. Notes have one line per case and a new line replaces the old one: "storm rule: changes are free until 18:00 today".
All 96 designs: 4 get all 12; 32 have requests that are too big. Lightest with all 12: 86,029 tokens.
Session 6, report.py with the best design: same 12 questions 2 before, 12 after; SIX NEW QUESTIONS written before we looked at the results: 5 of 6 after ("A phone left behind" missing: the caller "left" a phone, the handbook says "found"). With the WHOLE handbook instead: 12 of 12 and 6 of 6, 156,423 tokens, $0.31 instead of $0.17. So for a handbook this small, sending all of it may be the better choice: 14 cents a day buys safety. New questions before: 0 of 6 (too big).
  Tokens for each request that was sent: 6,584 before, 2,150 after (whole handbook: 3,910).
Costs: $2.00 for a million input tokens (Claude Sonnet 5.5, pricing page, 17 December 2026), no caching, no output.

Be honest everywhere: "ready" means the facts are in the text that would be sent. It does not measure a model's answer. Tokens are estimated at four characters each.

## 4. Verified facts (read at source 2026-12-17; quote only these words; say the date for anything that changes)
| id | Source | Usable words |
|---|---|---|
| ANT | Anthropic, Effective context engineering for AI agents, 29 September 2025 | goal: "finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome" · models have an "attention budget" · compaction: "taking a conversation nearing the context window limit, summarizing its contents" · "One of the safest lightest touch forms of compaction is tool result clearing" · agents can keep "lightweight identifiers (file paths, stored queries, web links, etc.)" and load when needed |
| WIN | Claude documentation, Context windows | "Everything in the request counts toward the context window" · too large: "the API returns a 400" error · "As token count grows, accuracy and recall degrade, a phenomenon known as context rot." · windows of 1 million tokens on newer models, 200,000 on others (December 2026) |
| TOOL | Anthropic, Writing effective tools for AI agents, 11 September 2025 | tools should "return only high signal information back to agents" · "We suggest implementing some combination of pagination, range selection, filtering, and/or truncation" · "For Claude Code, we restrict tool responses to 25,000 tokens by default." |
| EDIT | Claude documentation, Context editing (beta) | clears old tool results "when conversation context grows beyond your configured threshold" · cost: "Invalidates cached prompt prefixes when content is cleared." |
| MEM | Claude documentation, Memory tool | "Claude requests file operations, and your application runs them." The files stay with you |
| COUNT | Claude documentation, Token counting | "The token count is an estimate." |
| OAI | OpenAI documentation, Conversation state | "each text generation request is independent and stateless" · "Even when using `previous_response_id`, all previous input tokens for responses in the chain are billed as input tokens in the API." |
| OAIC | OpenAI documentation, Compaction | its compacted item is "opaque and not intended to be human-interpretable" |
| CACHE | OpenAI documentation, Prompt caching | "Cache reuse requires the entire rendered prefix to match." · "Put stable developer instructions and shared reference material first." |
| BOOK | OpenAI Cookbook, session memory | trimming: "Forgets long-range context abruptly" · summaries: "If a bad fact enters the summary, it can poison future behavior" |
| GEM | Google, Gemini documentation, long context and tokens | "a token is equivalent to about 4 characters" · "100 tokens is equal to about 60-80 English words." · "You can get ~99% on a single query, but you have to pay the input token cost every time you send that query." · with several facts to find, "the model does not perform with the same accuracy" |
| LITM | Liu and others, Lost in the Middle, 2023 | "performance is often highest when relevant information occurs at the beginning or end of the input context". Models of 2023 |
| ROT | Hong, Troynikov, Huber, Context Rot, Chroma, July 2025, 18 models | "performance grows increasingly unreliable as input length grows" · "Even a single distractor reduces performance relative to the baseline". Chroma sells a search database, so it has an interest; the authors say length and difficulty are hard to separate |
| TURN | Laban and others, LLMs Get Lost In Multi-Turn Conversation, May 2025, 15 models | "an average drop of 39% across six generation tasks" when the task arrives in pieces; the user was simulated by another model |
| IRR | Shi and others, 2023 | "the model performance is dramatically decreased when irrelevant information is included." School mathematics, models of 2023 |
| FAIL | Drew Breunig, June 2025, blog | names four failures: context poisoning (an error enters and is repeated), distraction (too long), confusion (extra content is used), clash (parts disagree). A practitioner's names, not a standard |
| MANUS | Manus, Context Engineering for AI Agents, 18 July 2025 (a company about its own product) | cache hit rate "is the single most important metric for a production-stage AI agent" · "leave the wrong turns in the context" · "we treat the file system as the ultimate context" · input to output about 100:1 |
| COG | Cognition, Don't Build Multi-Agents, 12 June 2025 (a company that sells an agent) | "Share context, and share full agent traces, not just individual messages." Contrast ANT: "specialized sub-agents can handle focused tasks with clean context windows" |

CONTESTED, show both sides: how much length hurts (GEM's 99% for one fact against ROT and LITM) · erase mistakes or keep them (MANUS keep; FAIL poisoning) · helpers with a clean window (ANT for, COG against) · clearing old content saves tokens but breaks the cache (EDIT, MANUS).

## 5. Not covered: building a vector search, training models, caching prices in depth, multi-agent design, prompt injection (name it once in s3 or s5: text that you fetch is data, not orders; link Secrets & Access for AI Agents).

## 6. Added later (measured 2026-12-17)
- The answer counts toward the window: OpenAI, conversation state (input, output and reasoning tokens all count). PARAPHRASE.
- Turn 31 without the list: Medical items is fifth (3.8); with it first (9.8). 20 titles = about 112 tokens; largest best-3 result 338.
- "Does the ship have wifi?" returns three parts that do not answer it. Adding elevator = lift brings reduced mobility first; the day stays 12 of 12.
- Session 4: 11 fields with names written once = about 565 tokens (563 or 568, by layout). Booking reply 98 tokens, 9 fields 44. No shorter KEEP list passes; without seats 1,093.
- Session 6, one change at a time: ready 2, 10, 10, 12, 12; tokens sent 79,018 (12 requests), 221,157, 184,979, 156,423, 86,029.
