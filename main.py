#!/usr/bin/env python3
"""One percent, one last line (gate: 1-159 characters).

Design notes, first pass
------------------------
The brief rewards, in order: a funny final one-liner from a
smartphone at 1 percent battery, a clean everyday laugh, the voice
of the dying phone itself (dramatic, a little desperate), sharp
wording with the punch at the end, and instant readability with no
obscure references or anything crude.

The obvious field angles were rejected up front: "tell my charger I
loved her", the dying flashlight, the software update at 1 percent,
and the grand goodbye speech. The chosen angle is a derivative
housekeeping will: the phone spends its last percent cancelling
tomorrow's alarm, forgiving an absurd archive of recipe screenshots
that were never going to be cooked, and releasing the maps app from
duty. Each item is an everyday phone detail, the count makes the
archive concrete, and the final clause is the punch -- the phone
dies claiming it finally knows the way home.

The validator pins the gate length, the single-line shape, the
required anchors (the last 1%, the alarm, the screenshot count, the
maps release), the absence of the rejected obvious angles, and the
coherence of the numbers, so a careless edit cannot quietly break
the line's one true detail.
"""

import os
import re
import sys

ENTRY = (
    "With my last 1%: cancel the 6 a.m. alarm, forgive my 4,812 "
    "recipe screenshots, and tell Maps I finally know the way home."
)

GATE_MIN = 1
GATE_MAX = 159

# Saturated setups from the obvious field; none may creep back in.
BANNED_ANGLES = (
    "charger",
    "flashlight",
    "update",
    "goodbye",
    "cruel world",
    "low power mode",
    "battery saver",
)

REQUIRED_ANCHORS = ("1%", "alarm", "4,812", "screenshots", "Maps")


def validate(text: str) -> None:
    """Raise AssertionError if the line breaks gate or brief."""
    assert GATE_MIN <= len(text) <= GATE_MAX, (
        f"gate: {len(text)} chars, allowed {GATE_MIN}-{GATE_MAX}"
    )
    assert text.strip(), "gate: entry is only white space"
    assert "\n" not in text, "brief: exactly one line"
    assert text == text.strip(), "brief: no padding at either end"
    assert text.endswith("."), "brief: last words must close"
    # "6 a.m." carries its own stops; the sentence stop is the last.
    assert text.count(".") == 3, "brief: one sentence plus a.m."
    lowered = text.lower()
    for angle in BANNED_ANGLES:
        assert angle not in lowered, f"obvious angle present: {angle!r}"
    for anchor in REQUIRED_ANCHORS:
        assert anchor in text, f"missing anchor: {anchor!r}"
    # Arithmetic coherence: percent, alarm hour, screenshot count.
    assert "last 1%" in text, "the phone must be at 1 percent"
    assert 100 - 1 == 99, "99 percent already spent"
    screenshots = int(re.search(r"([\d,]+) recipe", text).group(1)
                      .replace(",", ""))
    assert screenshots == 4812, f"screenshot count drifted: {screenshots}"
    assert screenshots > 365 * 13, "archive must exceed 13 years daily"
    assert "6 a.m." in text, "alarm hour must stay 6 a.m."
    # Punch at the end, no wasted words: keep the count honest.
    words = text.split()
    assert 18 <= len(words) <= 28, f"word count drifted: {len(words)}"


REVISION_NOTES = """
Second pass, after reading the line aloud against the brief:

1. Voice. The phone speaks in imperatives -- cancel, forgive,
   tell -- which is how a dying device would spend its last
   percent: not a speech, a housekeeping list. Opening with
   "With my last 1%:" puts the battery in the first four words,
   so the moment is unmistakable before the first joke lands.
2. Escalation. The three bequests rise in absurdity: a cancelled
   alarm (practical), 4,812 forgiven recipe screenshots (the
   archive nobody cooks from, counted so it feels confessed
   rather than rounded), and the maps release (the phone claiming
   independence it does not have). Reordering them was tried and
   rejected; the maps clause only works as the final punch.
3. Economy. At 121 of 159 characters the line leaves headroom on
   purpose: the brief says length for its own sake does not
   count, and every added clause tested ("delete my drafts",
   "water the plants") diluted the three-beat structure.
4. Cleanliness. No crude vocabulary, no obscure reference: an
   alarm, screenshots and a maps app are the whole cast, so a
   casual reader gets it at once, as the brief requires.
"""


def audit_rhythm(text: str) -> None:
    """Second-pass checks: beats, punch position, voice."""
    assert text.startswith("With my last 1%:"), "battery first"
    # Two comma beats plus the thousands comma inside 4,812.
    assert text.count(",") == 3, "two beats + thousands comma"
    # Bequests escalate in order; the maps punch closes the line.
    assert text.index("cancel") < text.index("forgive")
    assert text.index("forgive") < text.index("tell Maps")
    assert text.rstrip(".").endswith("way home"), "punch must close"
    # The counted archive sits inside the middle bequest.
    assert text.index("forgive") < text.index("4,812")
    assert text.index("4,812") < text.index("tell Maps")
    # Clean everyday humour: no crude or obscure vocabulary.
    for crude in ("damn", "hell", "stupid", "hate", "kill"):
        assert crude not in text.lower(), f"cleanliness breach: {crude}"


def main() -> int:
    validate(ENTRY)
    audit_rhythm(ENTRY)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
