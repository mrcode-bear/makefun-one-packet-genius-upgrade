"""One Packet, One Genius Upgrade — a single-sentence entry.

The upgrade is a carbonara-style emulsion: the seasoning packet is
whisked into an egg yolk loosened with hot noodle water, so the sauce
clings to the noodles instead of pooling as a thin, salty broth.
"""

import os

LINE = (
    "Whisk the seasoning packet into an egg yolk with a splash of hot "
    "noodle water, then toss the drained noodles through it until every "
    "strand gleams glossy, golden and silkily rich."
)

MAX_CHARS = 180


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
