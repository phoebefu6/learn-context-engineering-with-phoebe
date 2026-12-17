"""Shows what is in one request, and how large each part is. Example: python map_request.py --turn 26"""
from pathlib import Path

import options
from window import DAY, build, tokens

a, design = options.read("What does the assistant see at one turn?", lambda p: (p.add_argument("--turn", type=int, default=26), p.add_argument("--save", action="store_true")))
parts = build(a.turn, design)
sizes = {name: tokens(text) for name, text in parts.items()}
total = sum(sizes.values())
print(f"Turn {a.turn}: about {total:,} tokens. The window holds {DAY['window']:,}.")
for name, size in sizes.items():
    print(f"  {name:13}{size:7,}  {100 * size / total:3.0f}%  {'#' * round(40 * size / total)}")
if total > DAY["window"]:
    print(f"Too big by {total - DAY['window']:,} tokens. The request would be refused.")
if a.save:
    Path("out").mkdir(exist_ok=True)
    file = Path(f"out/turn-{a.turn}.txt")
    file.write_text("\n\n".join(f"=== {name} ===\n{text}" for name, text in parts.items() if text), encoding="utf-8")
    print(f"Saved to {file}. You can read it, or paste it into an assistant.")
