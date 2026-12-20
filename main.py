"""One Packet, One Genius Upgrade.

One sentence, at most 180 characters: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade
bowl. The program writes it to /output/entry.txt.

Revision: kept brown butter as the one upgrade because a single pan
step gives aroma, gloss and depth at once, and tightened the ending
so every strand carries the result.
"""

import os

LINE = (
    "Brown a knob of butter until it smells of toasted hazelnuts, "
    "then toss the drained noodles and their seasoning through it "
    "until every strand is glossy, nutty and restaurant-deep."
)

assert len(LINE) <= 180, len(LINE)
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
