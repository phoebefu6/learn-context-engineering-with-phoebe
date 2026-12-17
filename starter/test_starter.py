"""Runs every program and checks the results that the sessions quote. Needs only Python."""
import subprocess
import sys

import trim
import window as w

BEST = ["--handbook", "list3", "--fields", "needed", "--replies", "newest", "--chat", "notes"]


def run(*a):
    r = subprocess.run([sys.executable, *a], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout


def ok(name, true):
    print("pass" if true else "FAIL", name)
    assert true, name


ok("everything at turn 26 does not fit", "Too big by" in run("map_request.py"))
ok("sending everything: 2 of 12 ready", "Ready: 2 of 12" in run("try_design.py"))
ok("the best design: 12 of 12 ready", "Ready: 12 of 12" in run("try_design.py", *BEST))
out = run("report.py", *BEST)
ok("new questions: 5 of 6 ready", "New questions: ready 0 before, 5 after, of 6" in out)
ok("trimming to three fields loses four questions", len(trim.lost(["sailing", "status", "departs"])) == 4)
ok("the needed fields lose nothing", trim.lost(w.DAY["keep_fields"]["needed"]) == [])
ok("a new note replaces the old one", w.notes_before(40)["storm rule"] == "changes are free until 18:00 today")
run("map_request.py", "--turn", "33", "--save", *BEST)
ok("a saved request holds the camper length", "742 cm" in open("out/turn-33.txt", encoding="utf-8").read())
print("all passed")
