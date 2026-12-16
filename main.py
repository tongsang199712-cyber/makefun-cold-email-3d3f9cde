"""make.fun entry: writes the entry text to /output/entry.txt.

Falls back to output/entry.txt when /output is not writable (local runs).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ENTRY = 'SUBJECT (pick 1):\n1. {{FirstName}}, quick idea for {{Company}}\n2. Saw {{Trigger}} — worth a look?\n3. {{Pain}} at {{Company}}?\n4. 15 min to {{Outcome}}?\n\nEMAIL:\nHi {{FirstName}},\n\nSaw {{Trigger: e.g. you hired 3 reps / opened a 2nd site}}. Most {{Role}}s tell me {{Pain}} quietly costs them {{Cost}} a week, so I made a 1-page teardown showing how {{PeerCompany}} fixed it with {{Product}} — no pitch deck, just the before/after numbers.\n\nWorth a look? Reply "send" and I\'ll share it here. No call needed; if it\'s useful we can do 15 min Thu 10am, if not I\'ll close the loop.\n\nP.S. {{Proof: e.g. {{PeerCompany}} cut {{Pain}} 31% in 6 weeks.}}\n\n— {{Sender}}, {{YourCompany}}\n\nFOLLOW-UP (Day 3):\nHi {{FirstName}} — floating this up. Want me to send the {{PeerCompany}} teardown, or should I close the loop? Reply "send" or "no" and I\'ll act on it either way.\n— {{Sender}}'

LIMIT = 1000


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry length {len(text)} outside 1..{LIMIT}"
    assert text.strip(), "entry must not be only white space"
    assert "SUBJECT (pick 1):" in ENTRY
    assert "FOLLOW-UP (Day 3):" in ENTRY
    assert 'Reply "send"' in ENTRY
    assert "{{Trigger:" in ENTRY and "{{PeerCompany}}" in ENTRY
    out = None
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = "output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(text)
    print(f"\n[chars: {len(text)} / {LIMIT}] written to {out}")


if __name__ == "__main__":
    main()
