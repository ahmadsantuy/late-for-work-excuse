#!/usr/bin/env python3
"""One-line late-for-work excuse, written to the grader's output file."""

import os

LINE = "The lift stopped at floor 9 and opened on a yoga class. I joined in for 20 minutes before anyone noticed."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    assert 1 <= len(data) <= 121, "entry file must be 1-120 chars plus newline"
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
