"""One Sentence That Fixes Coding Agents.

Writes a single system prompt line, under 200 characters, that targets a
real coding-agent failure mode: calling library functions the agent has not
verified. The line is written to paste into a system prompt or CLAUDE.md
unchanged, and it closes the verification loop instead of restating advice.
"""

import os
import sys

SENTENCE = (
    "Never call a library function you have not verified against the "
    "installed docs or source; if you cannot verify it, say what you could "
    "not confirm instead of inventing the call."
)

# The sealed gate: 1 to 200 characters of UTF-8 text, not only whitespace.
MAX_CHARS = 200


def main() -> int:
    text = SENTENCE.strip()
    if not text:
        print("error: sentence is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"error: sentence is {len(text)} chars, over {MAX_CHARS}",
              file=sys.stderr)
        return 1
    if text != SENTENCE:
        print("error: sentence was altered", file=sys.stderr)
        return 1

    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back: the graded file must be exactly the sentence.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("error: written file differs from sentence", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {out_path} (verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
