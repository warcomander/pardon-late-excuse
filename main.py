"""Pardon — graded late-excuse app listing.

Deterministic, no network, no input. Writes the single App Store
description to /output/entry.txt. The listing opens with what the app
does, proves it with concrete numbers (1,204 excuses, Boss Memory
veto, Proof Pack screenshot, 97/100 sample), and closes with the
download invitation.
"""

import os

ENTRY = (
    "Pardon writes the excuse your boss forgives — graded 1–100, "
    "sent in 2 taps, timed between rants. ★4.9 · 87k disarmed\n"
    "• 1,204 excuses by culprit: toddler, cat, train, landlord, Mercury\n"
    "• Boss Memory replays what YOUR boss forgave; repeats vetoed\n"
    "• Proof Pack: live ETA + delay screenshot attached\n"
    "• Tone dial from Sheepish to Act of God, matched to your boss\n"
    'Today 97/100: "Sorry, 14 late — a goose took my shoe. '
    'It has seniority now."\n'
    "Download Pardon: arrive late, leave forgiven."
)


def main() -> None:
    assert ENTRY.strip()
    assert 1 <= len(ENTRY) <= 500
    assert ENTRY.startswith("Pardon writes")
    assert "1,204 excuses" in ENTRY and "Boss Memory" in ENTRY
    assert "97/100" in ENTRY and "Mercury" in ENTRY
    assert ENTRY.endswith("leave forgiven.")
    assert '"Sorry, 14 late' in ENTRY and ENTRY.count("•") == 4
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
