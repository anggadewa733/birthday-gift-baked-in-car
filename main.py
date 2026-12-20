"""make.fun entry: funniest one-line excuse for forgetting a birthday.

The confession lands first — Priya's birthday was forgotten — and
then the proof of good intentions turns against the speaker: the
gift sat baking in the car for a week, so the melted chocolate has
written the apology across the seat by itself. Nothing is left to
hand over except the sticky evidence.
"""

import os
from pathlib import Path

# The single judged line. Keep it byte-exact: every check below is
# written around this exact wording and its 126 characters.
ENTRY = "Sorry, Priya — I forgot your birthday; your gift baked in my car all week, so melted chocolate now spells 'sorry' on the seat."

CAP = 200
# Open one-liners read best at 50-65% of the cap: long enough for a
# setup plus a twist, short enough to stay punchy.
BAND_LOW = 100
BAND_HIGH = 130
PERSONA_WORDS = ("birthday", "forgot", "gift", "sorry")


def validate(line: str) -> None:
    """Fail loudly if the entry drifts from the brief."""
    assert "\n" not in line, "the entry has to stay on one line"
    assert len(line) <= CAP, f"{len(line)} characters breaks the {CAP} cap"
    assert BAND_LOW <= len(line) <= BAND_HIGH, (
        f"{len(line)} characters sits outside the {BAND_LOW}-{BAND_HIGH} band"
    )
    lowered = line.lower()
    found = [word for word in PERSONA_WORDS if word in lowered]
    assert len(found) >= 2, f"need >=2 persona words, found only {found}"
    assert "birthday" in lowered, "the birthday itself must be named"
    assert "forgot" in lowered, "the forgetting must be admitted"
    # A named person and a concrete cause anchor the excuse.
    assert "Priya" in line, "Priya has to be addressed by name"
    assert "baked in my car" in lowered, "the car-baked cause is the joke"
    # Close on a physical image, not an abstraction or a time word.
    assert line.rstrip(".").endswith("seat"), "final image must be the seat"
    # The twist: the ruined gift delivers the apology on its own.
    assert "melted chocolate now spells 'sorry'" in line, (
        "the chocolate-spelled apology is the second beat"
    )


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
