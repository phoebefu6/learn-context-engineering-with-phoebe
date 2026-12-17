# Agent brief - every session page of learn-context-engineering-with-phoebe

Internal. Never link from a page. REPO = ~/Documents/Claude_Work/github_repo/learn-context-engineering-with-phoebe

You write CONTENT ONLY, as Python: one file per session, `REPO/materials/src/<code>.py`, defining `PAGE`.
`pagelib.py` adds all boilerplate. If your target file exists, do not overwrite it: report and stop.
Touch no other file. Never commit or push.

Build with: `cd REPO && python3 materials/build.py <code>`. It refuses to write a page that breaks a rule and says why.
Fix and rerun until it prints "wrote". Then LOOK at your figures:
`cd ~/Documents/claude_work/course-estate-audit && node shot-page.js learn-context-engineering-with-phoebe/courses/<file>.html /private/tmp/claude-504/ctxp-<code>`
and Read `/private/tmp/claude-504/ctxp-<code>-figs.png`. Fix overlaps, arrows crossing words, empty-looking or lopsided layouts.

## Read first
1. `REPO/materials/src/a1.py` and `a5.py`: copy the PAGE shape, depth and voice exactly. Match their length.
2. `REPO/materials/pagelib.py`: figure functions (box, label, arrow, path, line, dot, bar, person, screen, phone, doc, bell,
   dial, socket, door, brick, stack, speech, fig, table). Read the docstrings for sizes.
3. `REPO/materials/official-course-map.md`: all case numbers (sections 3, 3b) and all quotable facts (section 4), and the seams.

## Content rules
- Use ONLY numbers from the map. New small constructed details are fine when clearly part of the Skerrow Ferries story and
  consistent with it; say "constructed" at first use on the page (in `intro`) and in each Skerrow Ferries story. Never
  invent a statistic, study, survey or real-company fact. Quote sources only with the map's words, in double quotes.
  Where the map says contested or an opinion, show both sides.
- Three parts. Each: covers, h2, mins 5, lede, fig, 2 to 3 cards (about 2 live and 1 self-study), story. At least one story
  per page uses a verified source from section 4 that fits; the others may be constructed Skerrow Ferries stories.
- The build-along (`demo`) is 22 minutes, four timed steps, hands-on with the learner's OWN assistant (or the storm day); filled
  Skerrow Ferries example in the prompt boxes; one `bad` example. The output is the document in the title.
- Quiz: 3 questions testing judgement, not memory; 4 plausible options of similar length; vary `a` (0-based); `why` teaches.
- Where a sibling course owns a subject, link it once with its absolute URL and do not reteach it. Link other sessions by
  file name from `pagelib.S` only where useful.
- Every session should build on the previous one's document and hand over to the next (`next`).

## Voice (strict)
Plain, warm English for a busy analyst whose first language may not be English. Short sentences, common words. One idea per
sentence. Explain any term in the same sentence. Use the same word for the same thing. Say "the person who runs the assistant", "the person at the desk",
"the duty manager"; never name people; use they.
Avoid: leverage, robust, seamless, unlock value, landscape, synergy, stakeholders (say who), "it's not X, it's Y" patterns,
catchy fragments, rhetorical questions in series, lists of three for rhythm, idioms.
Never: em dash or en dash (hyphen only), "this course", draw, bet, cross marks, multiplication sign (write "times" or "by"),
any real employer or client of the author, salary or career promises, "built with".

## Figures (four per page: a, b, c in parts, d in the build-along; id = code + letter, e.g. "a4a")
- Draw the MECHANISM, and at least two figures per page must be led by drawn objects (a person receiving a bell, a screen
  with nothing on it, a plug meeting a socket, a drum of data, a door at a gate, pages in a pile), arranged so the picture
  explains the point before the words do. Real charts where there are numbers. Do not make four rows of boxes.
- Vary the composition inside the page: e.g. one scene, one chart, one map or table, one flow.
- Canvas 880 wide, margins 30. Drawn objects carry no text: put a `label` beside or below. Nothing may overlap; no line or
  arrow may cross text. Arrows start and end 4px away from shapes. Minimum 12px between neighbouring objects.
- Sky blue (fill="mint") marks the ONE thing the figure is about. Red only for a wrong way or a failure. `fill="pri"` gives white text.
- Text fit is enforced: the builder raises when words do not fit. Shorten words before growing boxes.
- `aria` describes the data and the point. `caption` states the takeaway in lower case.

Return only: each file path with one line of coverage, plus any contradiction you found in the map. No code in the reply.

## Extra rules here
- The company and its day are constructed. The programs and their numbers are real. Keep that distinction, and never claim that a fact in view means a good answer.
- Code on pages: short, copied from `REPO/starter/` and unchanged, in `<pre><code>` inside a card, at most 14 lines, escape < > &. One sentence before it says what it does. Output you show must be in the map or one you ran. Run it in a copy under /private/tmp/claude-504/<your code>/, never inside REPO/starter.
- The learner writes prompts well and may know little Python. Explain token, window, turn, tool reply, and any other special word at first use in each session.
- The exercise widget: `widget='    <div id="ctx-bench" data-mode="MODE"></div>\n    <noscript><p>The exercise needs JavaScript. The figures above show its main result.</p></noscript>\n'` and `scripts` exactly as in a5.py (two script tags).
- Where the map says CONTESTED, show both sides and let the learner decide. Say who has an interest.
- "Session" wording: "session 3", never "module" or "track". Say "assistant", not "chatbot".
- Quote marks inside a Python string that is not triple-quoted: escape them.
