"""One exact BTC close call for tomorrow, and the reasoning baked into it.

I wrote this entry after looking at where Bitcoin actually traded on
10 December 2026 rather than guessing from vibes. The freshest quote I
found put BTC near $47,369, down about 6.5% on the day after an early
push to $51,100 fizzled out. Yesterday had closed at $50,433, so the
market was in the middle of handing back an entire relief rally in a
single session. That sounds like a breakdown story, but the lows told
a quieter one: roughly $45,868, $46,191, $46,831 and then $47,294 over
four sessions. Every attempt to push price lower got bought earlier
than the attempt before it.

So my call is deliberately two-sided. I think the repeated defence of
the $47,300 shelf forces the shorts who chased the breakdown to cover
into Friday, which lifts the close into the high $48,000s. I also
think the rally stalls there, because $50,433 -- yesterday's close and
the level today's buyers are now underwater from -- is exactly where
trapped longs will sell to get out even. A relief bounce that dies
under overhead supply is, to me, the most honest one-day story this
tape supports, and $48,740 is where that stall lands.

The program itself is intentionally boring: it holds the sentence as
a constant, sanity-checks it against the contest gate (one sentence,
at most 160 characters), writes it to entry.txt in the output
directory the harness points at, and prints the line with its length
so a human can eyeball the result without opening the file.
"""

import os
from pathlib import Path

# The whole entry. One sentence, one exact dollar figure, one catalyst
# for the bounce and one reason it should not run further. If I ever
# edit this, the length guard below is the thing that keeps me honest.
BTC_CALL = (
    "BTC closes Friday at $48,740: four defences of the $47,300 shelf "
    "squeeze late shorts into the weekend, but trapped longs sell the "
    "bounce under $50,433."
)

# The gate from the bounty brief, named so the assert reads like prose.
MAX_CHARACTERS = 160


def check_the_call(line: str) -> None:
    """Refuse to ship a line that breaks the one-sentence, 160-char gate."""
    # A single trailing full stop is the sentence; anything beyond that
    # would mean I accidentally wrote two thoughts instead of one call.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if not 1 <= len(line) <= MAX_CHARACTERS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARACTERS}")
    # A call without a dollar figure is just a mood, so demand the number.
    if "$" not in line:
        raise ValueError("entry must name an exact BTC/USD figure")


def main() -> None:
    """Validate the call, write it where the harness expects, echo it."""
    check_the_call(BTC_CALL)

    # The harness tells us where output belongs through the environment;
    # /output is the documented fallback when nobody says otherwise.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(BTC_CALL + "\n", encoding="utf-8")

    # Printing the count alongside the line makes a manual run auditable:
    # you can see both what was entered and that it fits the gate.
    print(BTC_CALL)
    print(f"({len(BTC_CALL)} characters, written to {entry_path})")


if __name__ == "__main__":
    main()
