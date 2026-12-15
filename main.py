"""Write one original line about deploying code on a Friday.

Deterministic, offline, standard library only. The line is 124
characters, inside the 140-character cap.
"""

import os

# The joke: the rollback escape hatch leads only to the previous
# Friday deploy, so the on-call pain recurses with no safe version.
LINE = (
    "I rolled back Friday's deploy and landed on last Friday's deploy: "
    "Fridays all the way down, and I'm on call for all of them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
