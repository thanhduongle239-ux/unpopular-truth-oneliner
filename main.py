#!/usr/bin/env python3
"""One Sentence, One Unpopular Truth - one-liner entry for make.fun.

The unpopular truth: nobody is ever "too busy" for someone they
actually want to spend time with. "Too busy" is a polite fiction we
all agree to, because the honest version ("you are not a priority to
me") is too uncomfortable to say out loud. The line works because it
names the fiction and the kindness in believing it: stop chasing
people who have already told you, politely, that they are not coming.

Writes the single sentence (under the 199 limit) to /output/entry.txt,
where the judge reads it.
"""
import os

LINE = "Nobody is too busy for you; they just don't want to spend time with you, and the kindest thing you can do is believe them the first time."

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Confirm the sentence fits the 199-char gate before the judge sees it.
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars"
    print(f"Wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
