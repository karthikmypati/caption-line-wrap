"""Wrap each caption independently to a character budget. Keep long words intact and identify lines that still exceed the budget."""
import argparse
import json
import sys
from pathlib import Path
import textwrap


def analyze(data):
    """Process a decoded JSON value and return a JSON-compatible result."""
    wrapper = textwrap.TextWrapper(width=data["width"], break_long_words=False, break_on_hyphens=False)
    out = []
    for caption in data["captions"]:
        lines = wrapper.wrap(caption)
        out.append({"lines": lines, "overflow": any(len(s) > data["width"] for s in lines)})
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", nargs="?", default=Path(__file__).with_name("example.json"),
                        help="JSON input path, or - to read standard input")
    args = parser.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        result = analyze(json.loads(raw))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, TypeError, LookupError, ArithmeticError, AttributeError) as exc:
        parser.error(f"Check the input file and field types ({type(exc).__name__})")


if __name__ == "__main__":
    main()
