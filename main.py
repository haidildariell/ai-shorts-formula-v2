#!/usr/bin/env python3
"""Best AI Shorts Formula v2 — writes entry.txt deterministically.

Formula (279 chars, ASCII): hook lock + caption system + retention
beat map + tool chain, applied beat-by-beat to the testnet Short example.
"""
import os

ENTRY_TEXT = (
    "H:lock 06:00 alarm,bal mv;'AI farmed testnet overnight',loop '05:00 broke'. "
    "C:wbw,InterB,ctr,$/time yellow(eye),3wds/beat. "
    "R:0-2 hook,2-8s 02:00/03:30/05:00 1ln ea,8s FAIL rehook,8-20s fail,20s BAL rehook,20-28s bal,28-30s 'Tmrw:sell?' loop. "
    "T:GPT,ELv3,CCcap,cut2s,BGM-18dB,9:16."
)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert all(ord(ch) < 128 for ch in text), "entry must be ASCII only"
    out = os.path.join(here, "entry.txt")
    with open(out, "w", encoding="ascii", newline="\n") as fh:
        fh.write(text + "\n")
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
