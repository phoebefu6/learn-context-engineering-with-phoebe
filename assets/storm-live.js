/* The Storm Day: builds what an assistant would be sent in 40 turns and checks twelve questions.
   CTX.day(design) is pure and mirrors starter/window.py; materials/compare_storm.py checks that both agree. */
(function (root) {
  "use strict";
  var D = root.STORM_DAY || (typeof STORM_DAY !== "undefined" ? STORM_DAY : null); if (!D) return;
  var RECENT = 6, SAME = { insulin: "medicine", tablets: "medicine", cold: "temperature", hotel: "hotel overnight", bike: "bicycle", kids: "children", camper: "vehicle", van: "vehicle", lost: "found" };
  var PARTS = ["instructions", "handbook", "memory", "chat", "tool replies", "question"];
  function tokens(t) { return Math.ceil(t.length / 4); }
  function strip(w) { return w.replace(/s+$/, ""); }
  function words(t) { var o = {}; (t.toLowerCase().match(/[a-z]{3,}/g) || []).forEach(function (w) { o[strip(w)] = 1; }); return o; }
  function search(q, parts, limit, same) {
    Object.keys(same || {}).forEach(function (s) { if (words(q)[strip(s)]) q += " " + same[s]; });
    var bags = parts.map(function (p) { return words(p.title + " " + p.text); }), qs = Object.keys(words(q)), rare = {};
    qs.forEach(function (w) { var n = bags.filter(function (b) { return b[w]; }).length; if (n) rare[w] = Math.log(parts.length / n); });
    var sc = bags.map(function (b, i) { var s = 0; Object.keys(rare).forEach(function (w) { if (b[w]) s += rare[w]; }); return [Math.round(s * 1e6), i]; });
    return sc.sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; }).slice(0, limit).map(function (x) { return parts[x[1]]; });
  }
  function json(rows, fields) {
    var keep = fields === "raw" ? null : D.keep_fields[fields];
    return "[" + rows.map(function (r) { return "{" + Object.keys(r).filter(function (k) { return !keep || keep.indexOf(k) >= 0; }).map(function (k) { return JSON.stringify(k) + ": " + JSON.stringify(r[k]); }).join(", ") + "}"; }).join(", ") + "]";
  }
  function build(turn, c) {
    var past = D.turns.slice(0, turn - 1), now = D.turns[turn - 1], B = D.handbook;
    var book = c.handbook === "all" ? B : search(now.user, B, c.handbook === "best1" ? 1 : 3, c.handbook === "list3" ? SAME : null);
    var rep = past.concat([now]).filter(function (t) { return t.tool; }).map(function (t) { return t.tool; }); if (c.replies === "newest") rep = rep.slice(-1);
    var cut = Math.max(0, past.length - RECENT), old = c.chat === "all" ? past : past.slice(0, cut), recent = c.chat === "all" ? past : past.slice(cut), mem = "";
    if (c.chat === "summary") mem = old.map(function (t) { return t.gist; }).join("\n");
    if (c.chat === "notes") { var n = {}; past.forEach(function (t) { Object.keys(t.note || {}).forEach(function (k) { n[k] = t.note[k]; }); }); mem = Object.keys(n).map(function (k) { return k + ": " + n[k]; }).join("\n"); }
    return { instructions: D.instructions + "\n" + D.tools, handbook: book.map(function (p) { return p.title + ". " + p.text; }).join("\n"), memory: mem,
      chat: recent.map(function (t) { return "Staff: " + t.user + "\nAssistant: " + t.reply; }).join("\n"),
      "tool replies": rep.map(function (r) { return r.name + ": " + json(r.rows, c.fields); }).join("\n"), question: now.user, titles: c.handbook === "all" ? null : book.map(function (p) { return p.title; }) };
  }
  function sizes(p) { return PARTS.map(function (k) { return tokens(p[k]); }); }
  function sum(a) { return a.reduce(function (x, y) { return x + y; }, 0); }
  function check(q, p) {
    var t = PARTS.map(function (k) { return p[k]; }).join("\n"), has = function (w) { return t.indexOf(w) >= 0; };
    if (sum(sizes(p)) > D.window) return "too big";
    if (!q.needs.every(function (n) { return n.some(has); })) return "missing";
    return q.old && has(q.old) ? "old version" : "ready";
  }
  function day(c) {
    var sz = D.turns.map(function (t) { return sizes(build(t.turn, c)); }), tot = sz.map(sum);
    return { sizes: sz, results: D.questions.map(function (q) { return check(q, build(q.turn, c)); }), sent: sum(tot.filter(function (x) { return x <= D.window; })), largest: Math.max.apply(null, tot), refused: tot.filter(function (x) { return x > D.window; }).length };
  }
  var ROWS = {
    handbook: [["The handbook", "20 parts, about 2,100 tokens"], [["all", "All of it"], ["best1", "Best part"], ["best3", "Best 3 parts"], ["list3", "Best 3, with a word list"]]],
    fields: [["Fields in a tool reply", "A sailing list has 17 fields for each of 22 sailings"], [["raw", "All 17"], ["needed", "The 11 we need"], ["short", "Only 3"]]],
    replies: [["Earlier tool replies", "Ten replies arrive during the day"], [["all", "Keep them all"], ["newest", "Only the newest"]]],
    chat: [["The chat so far", "\"Recent\" means the last 6 turns"], [["all", "All of it"], ["recent", "Recent only"], ["summary", "A summary, and recent"], ["notes", "Notes, and recent"]]]
  };
  var MODES = {
    budget: { show: ["replies", "chat"], c: { handbook: "all", fields: "needed", replies: "all", chat: "all" }, only: { chat: ["all", "recent"] }, fix: "Already set: the whole handbook, and 11 fields in each tool reply." },
    search: { show: ["handbook"], c: { handbook: "best1", fields: "needed", replies: "newest", chat: "notes" }, fix: "Already set: 11 fields, only the newest tool reply, and notes. Sessions 4 and 5 explain them." },
    tools: { show: ["fields", "replies"], c: { handbook: "list3", fields: "raw", replies: "all", chat: "notes" }, fix: "Already set: the best 3 handbook parts with a word list, and notes." },
    full: { show: ["handbook", "fields", "replies", "chat"], c: { handbook: "all", fields: "raw", replies: "all", chat: "all" }, fix: "It starts with everything, as many first versions do." }
  };
  root.CTX = { day: day, rows: ROWS, modes: MODES };
  if (typeof document === "undefined") return;
  var mount = document.getElementById("ctx-bench"); if (!mount) return;
  var M = MODES[mount.getAttribute("data-mode") || "full"], c = {}, pick = null; Object.keys(M.c).forEach(function (k) { c[k] = M.c[k]; });
  var FILL = ["#172554", "#8AD4F7", "#1E40AF", "#CFDCF6", "#7C93C9", "#172554"], NAMES = ["Instructions", "Handbook", "Summary or notes", "Chat", "Tool replies"];
  var SAY = { ready: "ready", missing: "missing", "old version": "old version too", "too big": "too big" };
  function el(t, k, x) { var e = document.createElement(t); if (k) e.className = k; if (x != null) e.textContent = x; return e; }
  function num(n) { return String(n).replace(/\B(?=(\d{3})+$)/g, ","); }
  function count(r, k) { return r.results.filter(function (x) { return x === k; }).length; }
  function verdict(r) {
    var n = count(r, "ready"), big = count(r, "too big"), miss = count(r, "missing"), old = count(r, "old version"), s = [];
    if (r.refused) return ["is-bad", r.refused + " of 40 requests are too big for the window, so they fail. Only " + n + " of 12 questions have their facts in view."];
    if (miss) s.push(miss + (miss === 1 ? " question has" : " questions have") + " a fact missing");
    if (old) s.push(old + (old === 1 ? " sees" : " see") + " an old version next to the new one");
    if (s.length) return [miss ? "is-bad" : "is-ok", n + " of 12 are ready. " + s.join(", and ") + ". No error appears."];
    if (c.fields === "needed" && c.handbook === "list3") return ["is-good", "All 12 are ready, with " + num(r.sent) + " tokens for the day. No other design that gets all 12 sends fewer."];
    return ["is-ok", "All 12 are ready, with " + num(r.sent) + " tokens for the day. Can you send less and still have all 12?"];
  }
  function row(key) {
    var R = ROWS[key], d = el("div", "ctx-need"), h = el("div", "ctx-nh"), o = el("div", "ctx-opts"); h.appendChild(el("b", null, R[0][0])); h.appendChild(el("span", null, R[0][1])); d.appendChild(h);
    R[1].forEach(function (x) {
      if (M.only && M.only[key] && M.only[key].indexOf(x[0]) < 0) return;
      var on = c[key] === x[0], b = el("button", "ctx-chip" + (on ? " is-on" : ""), x[1]); b.type = "button"; b.setAttribute("aria-pressed", on ? "true" : "false"); b.setAttribute("data-k", key + x[0]);
      b.onclick = function () { c[key] = x[0]; draw(key + x[0]); }; o.appendChild(b);
    });
    d.appendChild(o); return d;
  }
  function chart(r) {
    var small = mount.clientWidth && mount.clientWidth < 560, W = small ? 340 : 760, H = small ? 190 : 210, L = 46, B = 24, top = Math.max(D.window * 1.12, r.largest * 1.04), y = function (v) { return H - B - v / top * (H - B - 10); }, bw = (W - L - 6) / 40, s = "";
    r.sizes.forEach(function (z, i) { var at = 0; z.forEach(function (v, k) { if (!v) return; s += '<rect x="' + (L + i * bw + 1).toFixed(1) + '" y="' + y(at + v).toFixed(1) + '" width="' + (bw - (small ? 1 : 2)).toFixed(1) + '" height="' + Math.max(.6, y(at) - y(at + v)).toFixed(1) + '" fill="' + FILL[k] + '"/>'; at += v; }); });
    s += '<path d="M' + L + " " + y(D.window).toFixed(1) + " L" + W + " " + y(D.window).toFixed(1) + '" stroke="#991B1B" stroke-width="2" stroke-dasharray="6 4"/>';
    [1, 10, 20, 30, 40].forEach(function (t) { s += '<text x="' + (L + (t - .5) * bw).toFixed(1) + '" y="' + (H - 6) + '" text-anchor="middle">' + t + "</text>"; });
    s += '<text x="' + (L - 6) + '" y="' + (y(D.window) + 4).toFixed(1) + '" text-anchor="end" class="ctx-lim">10,000</text><text x="' + (L - 6) + '" y="' + (H - B) + '" text-anchor="end">0</text>';
    var d = el("div", "ctx-chart"); d.innerHTML = '<svg viewBox="0 0 ' + W + " " + H + '" role="img" aria-label="Size of the request at each of 40 turns. The largest is ' + num(r.largest) + " tokens. The window holds 10,000." + '">' + s + "</svg>"; return d;
  }
  function draw(focus) {
    var r = day(c); mount.textContent = ""; mount.className = "ctx-panel";
    mount.appendChild(el("p", "ctx-title", "The Storm Day"));
    mount.appendChild(el("p", "ctx-intro", "One desk, 40 turns, and a window of 10,000 tokens. Choose what the assistant is sent. " + M.fix));
    M.show.forEach(function (k) { mount.appendChild(row(k)); });
    var v = verdict(r), ve = el("div", "ctx-verdict " + v[0], v[1]); ve.setAttribute("role", "status"); mount.appendChild(ve);
    var ms = el("div", "ctx-metrics");
    [["Questions ready", count(r, "ready") + " of 12", "all needed facts in view", count(r, "ready") < 8], ["Largest request", num(r.largest), "the window holds 10,000", r.refused], ["Tokens for the day", num(r.sent), r.refused ? (40 - r.refused) + " requests were sent" : "40 requests were sent", 0], ["Input cost", "$" + (r.sent * 2 / 1e6).toFixed(2), "at $2 for a million tokens", 0]].forEach(function (x) {
      var b = el("div", "ctx-metric" + (x[3] ? " is-over" : "")); b.appendChild(el("span", "ctx-mlabel", x[0])); b.appendChild(el("span", "ctx-mvalue", x[1])); b.appendChild(el("span", "ctx-munit", x[2])); ms.appendChild(b);
    });
    mount.appendChild(ms);
    mount.appendChild(el("p", "ctx-sub", "Size of the request at each turn"));
    mount.appendChild(chart(r));
    var lg = el("div", "ctx-legend"); NAMES.forEach(function (n, i) { var x = el("span"), k = el("i"); k.style.background = FILL[i]; x.appendChild(k); x.appendChild(document.createTextNode(n)); lg.appendChild(x); }); mount.appendChild(lg);
    mount.appendChild(el("p", "ctx-sub", "Twelve questions. Click one to see why"));
    var g = el("div", "ctx-qs");
    D.questions.forEach(function (q, i) {
      var k = r.results[i], b = el("button", "ctx-qb is-" + k.replace(" ", "-")); b.type = "button"; b.setAttribute("aria-pressed", pick === i ? "true" : "false"); b.setAttribute("data-k", "q" + i);
      b.appendChild(el("span", "ctx-qt", "Turn " + q.turn)); b.appendChild(el("b", null, q.short)); b.appendChild(el("span", "ctx-qs-s", SAY[k])); b.onclick = function () { pick = i; draw("q" + i); }; g.appendChild(b);
    });
    mount.appendChild(g);
    if (pick !== null) {
      var q = D.questions[pick], p = build(q.turn, c), a = el("div", "ctx-answer"), k = r.results[pick], all = PARTS.map(function (x) { return p[x]; }).join("\n");
      a.appendChild(el("div", null, "Staff ask: \"" + D.turns[q.turn - 1].user + "\""));
      if (k === "too big") a.appendChild(el("div", null, "This request has about " + num(sum(sizes(p))) + " tokens. It does not fit, so nothing is answered."));
      else q.needs.forEach(function (n) { var f = n.filter(function (w) { return all.indexOf(w) >= 0; })[0], at = f && PARTS.filter(function (x) { return p[x].indexOf(f) >= 0; }); a.appendChild(el("div", null, f ? "In view: \"" + f.replace(/"/g, "") + "\" (" + at.join(", ") + ")" : "Not in view: \"" + n[0].replace(/"/g, "") + "\"")); });
      if (k === "old version") a.appendChild(el("div", null, "Also in view: \"" + q.old.replace(/"/g, "") + "\". That was true earlier in the day."));
      if (p.titles && k !== "too big" && q.where.indexOf("handbook") >= 0) a.appendChild(el("div", null, "The search chose: " + p.titles.join("; ") + "."));
      mount.appendChild(a);
    }
    mount.appendChild(el("p", "ctx-attr", "Constructed day, calculated in your browser. A question is ready when its facts are in the text that would be sent. This does not show how well a real model would answer. Tokens are estimated: four characters for one. The price is the one for Claude Sonnet 5.5 on 17 December 2026, without caching and without output."));
    if (focus) { var f = mount.querySelector('[data-k="' + focus + '"]'); if (f) f.focus({ preventScroll: true }); }
  }
  draw();
})(typeof window === "undefined" ? globalThis : window);
