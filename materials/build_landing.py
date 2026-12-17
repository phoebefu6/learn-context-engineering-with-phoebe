#!/usr/bin/env python3
"""Write index.html for learn-context-engineering-with-phoebe. Internal build script.

The knowledge-map data is serialised with json.dumps (never string interpolation).
Usage: python3 materials/build_landing.py
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
G, Y, O, R = "#34D399", "#FBBF24", "#FB923C", "#F87171"

from pagelib import S
META = {
 "a1": ("🔎", G, "Lay out everything inside one request, and find out which part fills the window.", ["One request", "Tokens", "The context map"], "▶ No code needed"),
 "a2": ("⚖️", G, "Decide what always stays, what is fetched when needed, and what goes.", ["Always", "When needed", "Never"], "▶ No code needed"),
 "a3": ("🎯", Y, "Whole documents or the best parts? See what a search finds, and what it walks past.", ["Best parts", "A limit", "Other words"], None),
 "a4": ("✂️", Y, "A tool can send back 17 fields when you need 11. Cut it, and keep the one that matters.", ["Fields", "Old replies", "A test"], None),
 "a5": ("📝", O, "Summary, notes or a fresh start? Find out which facts survive a day of 40 messages.", ["Summary", "Notes", "The memory policy"], "the main exercise"),
 "a6": ("📊", O, "Compare before and after on twelve questions, then on six new ones that you did not plan for.", ["Same questions", "New questions", "What it costs"], "final demo"),
}
def rows(t):
    return [(S[c][0], META[c][0], S[c][1], META[c][1], META[c][2], META[c][3], META[c][4]) for c in S if c[0] == t]
LEADER, BUILDER = rows("a"), []
SHORT = {"a1": "What it sees", "a2": "A budget", "a3": "Fetch less", "a4": "Trim tools", "a5": "Memory", "a6": "Prove it"}


def cards(rows, track):
    out = []
    for i, (f, icon, title, diff, blurb, _c, pill) in enumerate(rows):
        n = i + 1
        cnum = f"Session {n}"
        meta = f'\n        <span class="meta"><span class="pill amber">{html.escape(pill)}</span></span>' if pill else ""
        out.append(f'''      <a class="course-card" href="courses/{f}" style="--diff:{diff}">
        <span class="cicon">{icon}</span>
        <span class="cnum">{cnum}</span>
        <h3>{html.escape(title)}</h3>
        <p>{html.escape(blurb)}</p>{meta}
      </a>''')
    return "\n".join(out)


def mindmap():
    sessions = []
    for rows in (LEADER, BUILDER):
        for f, _i, _t, diff, _b, concepts, _p in rows:
            key = f.split("-")[0]
            sessions.append({"label": SHORT[key], "href": "courses/" + f, "color": diff,
                             "concepts": [{"label": c, "href": "courses/" + f} for c in concepts]})
    return {"title": "Context\nEngineering", "centerColor": "#172554", "sessions": sessions}


def path(label, steps, note):
    parts = []
    for i, (code, f) in enumerate(steps):
        if i:
            parts.append('        <span class="parr">→</span>')
        parts.append(f'        <a class="pstep" href="courses/{f}">{code}</a>')
    return (f'      <div class="path"><b>{label}</b>\n' + "\n".join(parts) +
            f'\n        <span style="font-size:.82rem;color:var(--muted)">{note}</span>\n      </div>')


def main():
    donor_style = open(os.path.join(HERE, "landing-style.css")).read()
    L = {r[0].split("-")[0]: r[0] for r in LEADER}
    paths = "\n".join([
        path("🌱 I write good prompts", [(f"S{i}", L[f"a{i}"]) for i in range(1, 7)], "in order, one or two a week"),
        path("🛠️ My assistant uses tools", [("S1", L["a1"]), ("S4", L["a4"]), ("S5", L["a5"]), ("S6", L["a6"])], "where most of the text comes from"),
        path("🧭 I run it, I do not build it", [("S1", L["a1"]), ("S2", L["a2"]), ("S6", L["a6"])], "the map, the budget, the proof"),
    ])
    page = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six hands-on sessions on what an AI assistant sees: map it, budget it, fetch less, trim tool replies, manage memory, and prove it helped. Free, by Phoebe Fu.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Context Engineering with Phoebe">
<meta property="og:description" content="Decide what your AI assistant sees at each step, and prove it got better. Six hands-on sessions.">
<meta property="og:url" content="https://phoebefu6.github.io/learn-context-engineering-with-phoebe/">
<meta property="og:image" content="https://phoebefu6.github.io/learn-context-engineering-with-phoebe/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Context Engineering with Phoebe">
<meta name="twitter:description" content="Decide what your AI assistant sees at each step, and prove it got better. Six hands-on sessions.">
<meta name="twitter:image" content="https://phoebefu6.github.io/learn-context-engineering-with-phoebe/assets/og-cover.png">
<!-- social:end -->
<title>Learn Context Engineering with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
<style>
{donor_style}</style>
</head>
<body>

<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · AI &amp; LLMs</div>
    <h1>Context <span class="accent">Engineering</span></h1>
    <p class="sub">For people who write good prompts and now build or run an AI assistant. After a few hours of work, many assistants forget what you told them, use old facts, or cost more with every message. Often the prompt is fine. The problem is everything else that is sent with it. Learn to decide what your assistant sees at each step, and to prove that it got better.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="40">40</b><span>messages in one storm day</span></div>
      <div class="stat"><b data-count="96">96</b><span>designs, 4 keep every fact</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>

<main class="wrap">

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🔎</h2>
      <p class="plede">Each session improves one part of what your assistant sees. The worked example is the ticket desk of a ferry company on a stormy day.</p>
    </div>

    <div class="course-grid">
{cards(LEADER, "")}
    </div>

    <div class="diff-legend">
      <span><i style="background:#34D399"></i>start here</span>
      <span><i style="background:#FBBF24"></i>building</span>
      <span><i style="background:#FB923C"></i>long days and proof</span>
    </div>
  </section>

  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Bring an assistant that you use or run. If you have none, the storm day is enough.</p>
{paths}
    </div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps, and they live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>

  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is real here 🧾</h2>
      <p class="plede">The company is made up and the programs are real. Here is which is which.</p>
    </div>
    <table class="clean">
      <tr><th>What you will see</th><th>Status</th></tr>
      <tr><td>Skerrow Ferries, its handbook and the storm day</td><td>Constructed for teaching, and labelled on the pages</td></tr>
      <tr><td>The programs and their numbers</td><td>Real. They run on your computer with no account and no key. <a href="https://github.com/phoebefu6/learn-context-engineering-with-phoebe/tree/main/starter">Get the starter files ↗</a></td></tr>
      <tr><td>Results of the main exercise</td><td>Calculated in your browser, and matched by a separate program. They show if a fact was in view, and not how well a model would answer</td></tr>
      <tr><td>Quotes, limits and prices</td><td>Read at the original source in December 2026. Limits and prices change, so check them again before you decide</td></tr>
    </table>
  </section>

  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">All six sessions at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>

  <footer class="pagefoot">
    <span>learn-context-engineering-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Next: <a href="https://phoebefu6.github.io/learn-ai-agents-with-phoebe/">AI Agents ↗</a></span>
  </footer>

</main>

<script>
window.MINDMAP_DATA = {json.dumps(mindmap(), indent=2, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
    with open(os.path.join(HERE, "..", "index.html"), "w") as f:
        f.write(page)
    print("wrote index.html")


if __name__ == "__main__":
    main()
