"""The Dinner Table Argument Line — entry for @wantorieta15 (account 2).

Writes one single-sentence, unpopular food opinion to entry.txt:
a line sharp enough to start an argument at any dinner table.

Pure standard library. No network, no secrets, no input files.
The output path follows MAKEFUN_OUTPUT_DIR with a /output fallback.
"""

import os

# One sentence, 101 characters, 18 words — inside the 180-character gate.
ENTRY_LINE = (
    "Putting ice in red wine isn't refreshing it, "
    "it's confessing you never liked wine in the first place."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
