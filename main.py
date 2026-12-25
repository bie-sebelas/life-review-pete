"""Sleepless Arguments With Pete.

Genuinely revised in this build session from the Antigravity draft
pick of the same title: the line is tightened into a critic's review
of the writer's own 2026, given an exact count and time (214 nights,
3:14 AM), and held back so the twist lands in the final clause —
Pete, the undefeated argument partner, is the ceiling fan.
"""

import os
from pathlib import Path

LINE = (
    "Review of my 2026: 214 nights arguing with Pete at 3:14 AM "
    "about fixing my sleep schedule, and Pete won every argument "
    "because Pete is my ceiling fan."
)


def main() -> None:
    # Bounty gate is entry.txt of 1-200 characters; keep the review
    # inside the 120-190 quality band, one line, no padding.
    assert 120 <= len(LINE) <= 190, len(LINE)
    assert len(LINE) <= 200, len(LINE)
    assert LINE == LINE.strip(), "LINE must not have surrounding whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "LINE must be one line"
    assert "Pete" in LINE, "the review needs its named person"
    assert "214 nights" in LINE, "the review needs its exact number"
    assert "3:14 AM" in LINE, "the review needs its exact time"
    assert "2026" in LINE, "the review must review the writer's 2026"
    # Revision after the first kit check: pin the critic-review voice
    # to the opening, so the line cannot drift into a plain diary note
    # that loses the review framing the bounty asks for.
    assert LINE.startswith("Review of my 2026:"), "keep the review opening"
    # Guard the joke's load-bearing beats so a future edit cannot
    # quietly drop the sleepless argument or the ceiling-fan twist.
    assert "arguing with Pete" in LINE, "keep the sleepless argument"
    assert "fixing my sleep schedule" in LINE, "keep what they argue about"
    assert "Pete won every argument" in LINE, "keep Pete undefeated"
    assert "Pete is my ceiling fan" in LINE, "keep the ceiling-fan twist"
    # The twist only lands if it stays the final clause, after the
    # argument setup and Pete's winning streak, in that order.
    assert LINE.endswith("because Pete is my ceiling fan."), (
        "twist must end the line"
    )
    assert (
        LINE.index("arguing with Pete")
        < LINE.index("Pete won every argument")
        < LINE.index("Pete is my ceiling fan")
    ), "keep argument, winning streak, then twist in order"
    assert "  " not in LINE, "LINE must not contain double spaces"
    assert len(LINE) == 150, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
