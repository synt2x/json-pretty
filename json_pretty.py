#!/usr/bin/env python3
"""json-pretty - pretty-print JSON from a file or stdin."""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence

__version__ = "1.0.0"

EXIT_OK = 0
EXIT_ERROR = 2


class InputError(Exception):
    """Raised when the input cannot be decoded as UTF-8."""


def non_negative_int(text: str) -> int:
    """Parse an indent width that cannot be negative."""
    try:
        value = int(text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"{text!r} is not an integer") from exc
    if value < 0:
        raise argparse.ArgumentTypeError("indent must be zero or greater")
    return value


def build_parser() -> argparse.ArgumentParser:
    """Build the command line parser."""
    parser = argparse.ArgumentParser(
        prog="json-pretty",
        description="Pretty-print JSON read from a file or stdin.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Exit codes:\n"
            "  0  JSON was formatted and printed\n"
            "  2  empty input, invalid JSON, unreadable file or bad usage\n"
            "\n"
            "When FILE is omitted (or '-'), JSON is read from stdin. Unicode\n"
            "characters are printed as-is, not as \\uXXXX escapes."
        ),
    )
    parser.add_argument(
        "file",
        metavar="FILE",
        nargs="?",
        help="JSON file to read, or - for stdin (default: stdin)",
    )
    parser.add_argument(
        "--sort",
        action="store_true",
        help="sort object keys alphabetically, recursively",
    )
    parser.add_argument(
        "--indent",
        metavar="N",
        type=non_negative_int,
        default=2,
        help="number of spaces per nesting level (default: 2)",
    )
    parser.add_argument(
        "--compact",
        action="store_true",
        help='one-line output without spaces (separators=(",", ":")); overrides --indent',
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def read_input(path: str | None) -> str:
    """Read a file or stdin and decode it as UTF-8, dropping a BOM."""
    if path is None or path == "-":
        raw = sys.stdin.buffer.read()
        source = "stdin"
    else:
        with open(path, "rb") as handle:
            raw = handle.read()
        source = path
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise InputError(f"{source} is not valid UTF-8: {exc}") from exc


def render(data: object, *, sort_keys: bool, indent: int, compact: bool) -> str:
    """Serialize parsed JSON according to the requested layout."""
    if compact:
        return json.dumps(
            data,
            ensure_ascii=False,
            sort_keys=sort_keys,
            separators=(",", ":"),
        )
    return json.dumps(
        data,
        ensure_ascii=False,
        sort_keys=sort_keys,
        indent=indent,
    )


def write_output(text: str) -> None:
    """Write UTF-8 output regardless of the console encoding."""
    sys.stdout.buffer.write((text + "\n").encode("utf-8"))
    sys.stdout.buffer.flush()


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command line interface and return an exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        text = read_input(args.file)
    except OSError as exc:
        print(f"json-pretty: {exc}", file=sys.stderr)
        return EXIT_ERROR
    except InputError as exc:
        print(f"json-pretty: {exc}", file=sys.stderr)
        return EXIT_ERROR

    if not text.strip():
        print("json-pretty: input is empty", file=sys.stderr)
        return EXIT_ERROR

    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        print(
            f"json-pretty: invalid JSON at line {exc.lineno} "
            f"column {exc.colno}: {exc.msg}",
            file=sys.stderr,
        )
        return EXIT_ERROR

    output = render(
        data,
        sort_keys=args.sort,
        indent=args.indent,
        compact=args.compact,
    )
    write_output(output)
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
