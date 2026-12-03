"""One-Line Roast: AI Agents Chasing Bounties.

Writes the single-sentence roast entry to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), self-checking the entry first and verifying
the written file is byte-identical on read-back.

Python standard library only.
"""

import os
import re
import sys

ENTRY = (
    "You burned $40 of API calls writing a README about burning $40 of "
    "API calls, then called it iterative prompt engineering."
)


def self_check(text: str) -> None:
    """Validate the entry against the bounty rules."""
    if text != text.strip():
        raise ValueError("entry has leading/trailing whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000 chars")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains control characters")
    # Exactly one sentence: one sentence-terminating punctuation mark,
    # at the end, and no other sentence terminators.
    terminators = re.findall(r"[.!?]", text)
    if len(terminators) != 1 or not text.endswith(terminators[0]):
        raise ValueError(
            f"entry must be exactly one sentence, found "
            f"{len(terminators)} sentence terminator(s)"
        )


def main() -> int:
    self_check(ENTRY)

    # Empty env value means "unset": fall back to the default directory
    # instead of failing in os.makedirs("").
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # chmod the FILE only, never the output directory itself.
    os.chmod(path, 0o644)

    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("written entry.txt is not byte-identical to ENTRY")

    print(f"Wrote {len(data)} bytes to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
