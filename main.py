#!/usr/bin/env python3
"""The Monday Morning Commit Message — make.fun entry.

Writes one sentence, in the voice of a git commit message, explaining
why production broke on Monday morning, to /output/entry.txt.

The line: "fix: Monday's outage was caused by the blameless postmortem
for Friday's outage, which blamed the intern, who left in March"

Why this line: the setup names a blameless postmortem — a process that
by definition blames nobody — and the turn flips it: the postmortem
blamed the intern. The final beat sharpens the flip instead of
explaining it: the intern left in March, so the blame landed on
someone who was already gone. One sentence, one punch, no filler.
Deterministic, offline, standard library only.
"""

import os
import stat

TEXT = "fix: Monday's outage was caused by the blameless postmortem for Friday's outage, which blamed the intern, who left in March"

# Gate: the sealed scorer only accepts UTF-8 text of 1 to 200 characters.
# Keep the text inside that gate at build time, not at grade time.
MAX_CHARS = 200
assert 1 <= len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} characters, gate is 1-{MAX_CHARS}"

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        # Gate G15: the output folder must be readable by all users (0755).
        # makedirs follows the umask, so set it explicitly; if the folder
        # already belongs to the harness, a failed chmod must not fail the run.
        try:
            os.chmod(output_dir, 0o755)
        except OSError:
            pass
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
