#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Load-Bearing Excuse: The One-Line Contest".

Gate: entry.txt must be UTF-8, 1-200 characters, a single line with no
newline. This stdlib-only program writes the entry to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and reads it back to
verify the gate before reporting success.
"""

import os
import sys

ENTRY = (
    "I left the hardcoded tenant UUID in auth.rs: the session cache now "
    "treats it as the tenant registry, so deleting one mock line logs out "
    "all 18,402 live sessions."
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    payload = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as handle:
        handle.write(payload)

    with open(entry_path, "rb") as handle:
        read_back = handle.read()

    if read_back != payload:
        print("FAIL: read-back bytes differ from written bytes", file=sys.stderr)
        return 1

    text = read_back.decode("utf-8")
    if not 1 <= len(text) <= 200:
        print(f"FAIL: entry is {len(text)} characters, gate is 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("FAIL: entry must be a single line without newline", file=sys.stderr)
        return 1
    if not text.endswith("18,402 live sessions."):
        print("FAIL: entry does not end with the expected closing clause", file=sys.stderr)
        return 1
    if text != text.strip():
        print("FAIL: entry has leading or trailing whitespace", file=sys.stderr)
        return 1
    for artifact in ("hardcoded tenant UUID", "auth.rs", "session cache"):
        if artifact not in text:
            print(f"FAIL: entry is missing its load-bearing artifact: {artifact}", file=sys.stderr)
            return 1

    print(f"OK: wrote {entry_path} ({len(text)} characters, {len(payload)} bytes, one line)")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
