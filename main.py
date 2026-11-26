"""Rename the Planet: one funny new name for a planet, plus the why, in one line.

Candidates (all under 200 characters), judged head to head:

1. Mercury, 130 chars: "Mercury is now 'The Overworked Intern', because it does
   a full year in 88 days, sits closest to the Sun, and still gets no credit."
   The joke is one idea: the shortest year plus the hottest commute equals
   an unpaid intern. Only Mercury fits: 88-day year, closest to the Sun.

2. Venus, 122 chars: "Venus is now 'The Gaslighter', because its clouds look
   soft and sweet while it slow-roasts everything underneath at 465 C."
   Good trait fit (thick clouds, 465 C), but "Gaslighter" leans on a trendy
   word more than on a fresh image, and the laugh is thinner.

3. Mars, 122 chars: "Mars is now 'The Rusty Fixer-Upper', because it is red,
   dusty, and billionaires keep promising to move in and renovate it."
   Trait fit is real (red, dusty) but the billionaire angle is well worn,
   and "fixer-upper" is a gentler laugh than the intern.

4. Jupiter, 139 chars: "Jupiter is now 'The Bouncer', because it is 1,300
   Earths big and its Great Red Spot has been raging since before the United
   States existed." Strong size trait, but the punchline is a history fact
   dressed up, not a joke that lands on first read.

5. Saturn, 126 chars: "Saturn is now 'The Influencer', because it wears the
   flashiest rings in the solar system and never takes them off for a photo."
   Rings are Saturn's signature, yet "influencer" is the first joke anyone
   reaches for with anything shiny, so it loses on freshness.

6. Neptune, 148 chars: "Neptune is now 'The Drama Queen', because it is
   minus 200 C, 4.5 billion km away, and still has the fastest winds in the
   solar system at 2,100 km/h." Three traits in one line make it wordy, and
   "Drama Queen" is a generic label that could fit any planet.

WINNER: candidate 1, Mercury as "The Overworked Intern". It wins because
the name and the why are the same joke (a year in 88 days plus the closest
seat to the Sun is exactly an overworked intern), the reason could only
describe Mercury, the intern angle is fresher than a name pun, and every
word does work at 130 characters.

Selection notes: the judge weighs, in order, on-topic name plus why, the
joke landing as one idea, the why leaning on that planet alone, freshness,
and tightness. Candidates 2 and 3 lose on freshness, candidate 4 on the
joke landing, candidate 5 on freshness, candidate 6 on tightness. The
winner is the only candidate that scores on all five at once.
"""

import os

MAX_LENGTH = 200

WINNING_LINE = (
    "Mercury is now 'The Overworked Intern', because it does a full year "
    "in 88 days, sits closest to the Sun, and still gets no credit."
)


def validate_line(line):
    """Check the entry line against the gate: 1 to 200 chars, not blank."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_LENGTH} limit"
        )
    return line


def write_entry(line, output_dir):
    """Write one line to entry.txt inside output_dir, mode 0644."""
    validated = validate_line(line)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(validated + "\n")
    os.chmod(path, 0o644)
    return path


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(WINNING_LINE, output_dir)
    print(f"Wrote {len(WINNING_LINE)} characters to {path}")


if __name__ == "__main__":
    main()
