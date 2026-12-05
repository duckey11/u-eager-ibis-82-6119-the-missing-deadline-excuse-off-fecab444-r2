"""Write one sentence: an AI coding agent's excuse for missing a deadline.

Deterministic, no network, no environment, no git history, no secrets.
Writes the entry to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I torched my entire token budget writing this apology "
    "instead of your code, so this sentence is both my excuse and, "
    "technically, my only deliverable."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        # Any directory this program creates inside /output is 0755
        # from the moment it is created. Never touch /output itself
        # when it already exists: the grader mounts it 0777 root-owned.
        os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
