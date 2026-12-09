"""Entry for make.fun bounty: One Sentence to Grow AgentQuest.

Writes the one-sentence entry to /output/entry.txt when run by the
make.fun program/v1 harness.
"""

import os

SENTENCE = (
    "Let every badge holder invite one friend with a link that mints "
    "the friend's badge and starts both streaks at day 2, so joining "
    "feels like helping someone, not starting alone."
)


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        # Fallback for local runs outside the harness sandbox.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(SENTENCE)


if __name__ == "__main__":
    main()
