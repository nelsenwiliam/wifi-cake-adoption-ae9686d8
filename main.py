"""Wi-Fi Dies, One Sentence: The Funny Backup Plan.

Writes one funny sentence — the backup plan for when the Wi-Fi dies
completely — to /output/entry.txt.
Pure Python standard library; no input, no network, deterministic.
"""

import os

LINE = (
    "When the Wi-Fi dies, I take a cake next door and ask if their "
    "router would consider adopting one fully grown adult."
)


def main() -> None:
    # Gate guard: exactly one sentence within the 1-240 character limit.
    assert 1 <= len(LINE) <= 240
    assert LINE.endswith(".") and LINE.count(".") == 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
