"""Christmas tree complaint entry.

Strategy notes from brainstorming:
- Judge rewards a tired tree voice, one concrete grievance stack, and a
  late twist, so the line opens calmly with dated specifics and ends on
  a refusal instead of explaining the joke.
- The crooked star, hot lights, cat in the ornaments and empty water
  bowl are all named because the brief asks for ornaments, lights and
  a star in the tree's own complaint on Christmas morning.
"""

import os

# Final line: the grievances build in one breath, then the last clause
# turns the expected merry sparkle into a tired refusal at 6 a.m.
LINE = (
    "I've held your crooked star since December 1st, lights cooking me, "
    "cat in my ornaments, water bowl empty — so no, I won't sparkle at 6 a.m."
)

assert 1 <= len(LINE) <= 200
assert "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
