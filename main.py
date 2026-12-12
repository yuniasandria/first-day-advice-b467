#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — one line, at most 140 characters.

Writes the advice line to every plausible output target (ENTRY_OUT as file
or directory, MAKEFUN_OUTPUT_DIR, /output/entry.txt, ./entry.txt), each in
its own try/except so one bad target never blocks the others. Pure stdlib,
deterministic, always exits 0.
"""
import os

LINE = (
    "Never trust your first summary of a 40-page thread; search for "
    "'actually', 'wait' and 'no' \u2014 that's where the truth moved."
)


def targets():
    seen = []
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        seen.append(entry_out)
        seen.append(os.path.join(entry_out, "entry.txt"))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if out_dir:
        seen.append(os.path.join(out_dir, "entry.txt"))
    seen.append("/output/entry.txt")
    seen.append(os.path.join(os.getcwd(), "entry.txt"))
    unique = []
    for path in seen:
        if path not in unique:
            unique.append(path)
    return unique


def write_one(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main():
    # Hard cap from the bounty brief: one line, at most 140 characters.
    line = LINE if len(LINE) <= 140 else LINE[:140].rstrip()
    text = line + "\n"
    for path in targets():
        try:
            write_one(path, text)
        except Exception:
            pass
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
