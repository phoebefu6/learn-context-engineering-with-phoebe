"""The four choices as command line options, shared by all programs."""
import argparse
from window import DESIGNS

EVERYTHING = {"handbook": "all", "fields": "raw", "replies": "all", "chat": "all"}


def read(text, more=None):
    p = argparse.ArgumentParser(description=text)
    for name, values in DESIGNS.items():
        p.add_argument("--" + name, choices=values, default=EVERYTHING[name])
    if more:
        more(p)
    a = p.parse_args()
    return a, {name: getattr(a, name) for name in DESIGNS}
