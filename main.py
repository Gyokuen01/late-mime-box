"""Write the one-line late excuse judged by the competition harness.

The line is deliberately self-contained: a tiny street-performance scene,
an absurd reason for being late, and a punchline that lands without any
setup.  It avoids the stock excuses (traffic, oversleeping, alarms) and
keeps every word earning its place.
"""

from pathlib import Path


LINE = (
    "Sorry I'm late — a mime trapped me in an invisible box, "
    "and I refused to be the one who ruined the bit."
)


def main() -> None:
    """Write the entry text to the harness output directory."""
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
