"""Runs all 96 designs in starter/window.py and in assets/storm-live.js, and compares every size and every result."""
import itertools, json, os, subprocess, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); sys.path.insert(0, os.path.join(R, "starter"))
import window as W
D = [dict(zip(W.DESIGNS, v)) for v in itertools.product(*W.DESIGNS.values())]
js = lambda edit="": json.loads(subprocess.run(["node", "-e", f"const fs=require('fs');let s=fs.readFileSync('{R}/assets/storm-live.js','utf8');{edit}(0,eval)(fs.readFileSync('{R}/assets/storm-data.js','utf8')+'globalThis.STORM_DAY=STORM_DAY;');(0,eval)(s);console.log(JSON.stringify({json.dumps(D)}.map(CTX.day)))"], capture_output=True, text=True, check=True).stdout)
P = [{**r, "sizes": [list(s.values()) for s in r["sizes"]]} for r in map(W.whole_day, D)]
J, X = js(), js("s=s.replace('RECENT = 6','RECENT = 5');")
print(len(D), "designs,", sum(a != b for a, b in zip(P, J)), "differ; planted change found in", sum(a != b for a, b in zip(P, X)))
full = [(r["sent"], d) for r, d in zip(P, D) if r["results"].count("ready") == 12]
print("all 12 ready:", len(full), "lightest:", min(full, key=lambda x: x[0]))
