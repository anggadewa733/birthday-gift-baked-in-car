"""The Funniest One-Line Excuse for Forgetting a Birthday — make.fun entry.

One line, at most 200 characters. The excuse confesses the forgotten
birthday to Priya, then reveals her gift baked in the car all week,
so melted chocolate now spells 'sorry' on the seat. The apology is
literal, sticky, and already ruined before she ever sees it.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, Priya — I forgot your birthday; your gift baked in my car "
    "all week, so melted chocolate now spells 'sorry' on the seat."
)

MAX_CHARS = 200
# Open one-liner band: 50-65% of the cap.
MIN_BAND = 100
MAX_BAND = 130
PERSONA_TERMS = ("birthday", "forgot", "gift", "sorry")


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert MIN_BAND <= len(entry) <= MAX_BAND, (
        f"{len(entry)} chars outside {MIN_BAND}-{MAX_BAND} band"
    )
    lowered = entry.lower()
    hits = [term for term in PERSONA_TERMS if term in lowered]
    assert len(hits) >= 2, f"only {len(hits)} persona terms: {hits}"
    assert "birthday" in lowered, "persona term birthday missing"
    assert "forgot" in lowered, "persona term forgot missing"
    # Named human + specific cause carry the setup.
    assert "Priya" in entry, "named human missing"
    assert "baked in my car" in lowered, "specific cause missing"
    # Ending must be a noun-image / verb-action, never abstract/time.
    assert entry.rstrip(".").endswith("seat"), "ending beat changed"
    # The second twist is a concrete consequence: the ruined gift
    # itself spells the apology.
    assert "melted chocolate now spells 'sorry'" in entry, (
        "consequence beat changed"
    )


def main() -> None:
    check(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
