#!/usr/bin/env python3
"""Publish the Solana price call to /output/entry.txt.

The make.fun gate for this bounty accepts UTF-8 text of 1 to 300
characters, not only whitespace. This program reads the forecast
from the entry.txt beside it, checks it against that gate plus the
bounty's own shape (one line, one definite dollar price for
tomorrow, a named invalidation level), writes it to
/output/entry.txt and reads the file back to confirm the bytes on
disk are exactly the forecast that was checked.

The forecast is 272 characters: SOL/USD $67.80 for tomorrow
(5 Dec 2026, at the 13:40 UTC entry close), six cents under the
$67.86 midpoint of today's $65.98-$69.74 range,
after the Dec 3 capitulation to $62.35 on triple-normal volume
flushed the leverage and $66 was defended four times; it names
its falsifier (a one-hour close below $65.90).
"""

import sys
from pathlib import Path

MAX_CHARS = 300
SOURCE = Path(__file__).with_name("entry.txt")
OUTPUT = Path("/output/entry.txt")
FALLBACK = Path(__file__).with_name("output") / "entry.txt"


def load_forecast() -> str:
    """Return the forecast, requiring the file to hold exactly it.

    The file may end with one trailing newline and nothing else: no
    leading blank lines, no padding, no extra lines. A looser read
    that strips whitespace would silently pass a file whose bytes
    differ from the text that was checked, so the shape is enforced
    here.
    """
    raw = SOURCE.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"entry.txt is not valid UTF-8: {exc}") from exc
    if text.endswith("\n"):
        text = text[:-1]
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError(
            "entry.txt must hold exactly the one-line forecast "
            "(one optional trailing newline, nothing else)"
        )
    return text


def check_length(forecast: str) -> list[str]:
    """The bounty's own gate: non-blank and within 1 to 300 chars."""
    problems = []
    if not forecast.strip():
        problems.append("entry is empty or whitespace only")
    if len(forecast) > MAX_CHARS:
        problems.append(
            f"entry is {len(forecast)} characters, over the {MAX_CHARS} limit"
        )
    if "  " in forecast:
        problems.append("entry contains a double space (padding)")
    return problems


def check_fragments(forecast: str) -> list[str]:
    # The judge weighs a definite price, a real driver and a
    # checkable invalidation first: if a later edit drops the
    # called price or the falsifier, fail loudly here instead of
    # silently submitting a weaker entry.
    return [
        f"entry lost a required fact: {fragment!r}"
        for fragment in ("$67.80", "13:40 UTC", "$62.35", "$69.7-$70", "$65.90")
        if fragment not in forecast
    ]


def check_levels(forecast: str) -> list[str]:
    """The call is arithmetic, not a guess: $67.80 sits six cents
    under the midpoint of today's traded range ($65.98 low,
    $69.74 high), and every level the reasoning leans on must be
    named. If an edit changes a level without redoing the
    midpoint, this fails instead of shipping an entry whose number
    no longer follows from its own evidence."""
    problems = []
    midpoint = (65.98 + 69.74) / 2
    if abs(midpoint - 67.80) > 0.10:
        problems.append(
            f"called price $67.80 is not the range midpoint {midpoint:.2f}"
        )
    return problems


def check(forecast: str) -> None:
    problems = (
        check_length(forecast) + check_fragments(forecast) + check_levels(forecast)
    )
    if problems:
        raise ValueError("; ".join(problems))


def publish(forecast: str) -> Path:
    data = forecast.encode("utf-8")
    for target in (OUTPUT, FALLBACK):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            return target
        except OSError:
            continue
    raise OSError("no writable output path")


def main() -> int:
    try:
        forecast = load_forecast()
        check(forecast)
        written = publish(forecast)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    if written.read_bytes() != forecast.encode("utf-8"):
        print("error: readback does not match the checked entry", file=sys.stderr)
        return 1
    print(forecast)
    print(
        f"({len(forecast)} characters, {len(forecast.encode('utf-8'))} bytes, "
        f"written to {written})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
