# The starter: one storm day at a ferry desk

You need Python 3.9 or newer. There is nothing to install, no key and no account. Nothing contacts the internet.

```
python map_request.py --turn 26        what is in one request, and how large is each part
python try_design.py                   are the needed facts in view at twelve questions
python trim.py                         cut a tool reply, and see what is lost
python report.py --chat notes          before and after, with six new questions
python map_request.py --turn 33 --save write one whole request to a text file
```

`map_request.py`, `try_design.py` and `report.py` take the same four choices:

| Option | Values |
|---|---|
| `--handbook` | `all`, `best1`, `best3`, `list3` (the best three parts, with a word list) |
| `--fields` | `raw`, `needed`, `short` |
| `--replies` | `all`, `newest` |
| `--chat` | `all`, `recent`, `summary`, `notes` |

Without options, everything is sent.

| File | Job |
|---|---|
| `storm_day.json` | The instructions, the handbook, 40 turns, the tool replies and the questions |
| `window.py` | Builds exactly what would be sent, and checks what is in it |
| `trim.py` | Your exercise for session 4 |
| `test_starter.py` | Runs everything, in a few seconds |

**What this can tell you:** whether a fact was in view when the question came. **What it cannot tell you:** how well a real model would answer. To try that, save a request and paste it into an assistant that you are allowed to use.

Token counts are estimates: about four characters for one token. Skerrow Ferries, its handbook and this day are constructed.
