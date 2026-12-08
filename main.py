#!/usr/bin/env python3
"""Best AI Shorts Formula v2 — writes entry.txt deterministically.

Formula (279 chars, ASCII): hook lock + caption system + retention
beat map + tool chain, applied beat-by-beat to the testnet Short example.
"""
import os

HOOK = "H:lock 06:00 alarm,bal mv;'AI farmed testnet overnight',loop '05:00 broke'. "
CAPTION = "C:wbw,InterB,ctr,$/time yellow(eye),3wds/beat. "
RETENTION = "R:0-2 hook,2-8s 02:00/03:30/05:00 1ln ea,8s FAIL rehook,8-20s fail,20s BAL rehook,20-28s bal,28-30s 'Tmrw:sell?' loop. "
TOOLS = "T:GPT,ELv3,CCcap,cut2s,BGM-18dB,9:16."

ENTRY_TEXT = HOOK + CAPTION + RETENTION + TOOLS


def validate_entry(text):
    """Gate check: entry must be 1-280 chars, ASCII only."""
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of gate"
    assert all(ord(ch) < 128 for ch in text), "entry must be ASCII only"
    return text


def build_entry():
    """Assemble the formula from its named sections, then validate."""
    return validate_entry(ENTRY_TEXT)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    # Grader runs with cwd=/ and /bot read-only: write the entry to the
    # grader output dir when set, else next to this script (local runs).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or here
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry()
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="ascii", newline="\n") as fh:
        fh.write(text)
    os.chmod(out, 0o644)
    print(f"wrote {out} ({len(text)} chars)")


if __name__ == "__main__":
    main()
