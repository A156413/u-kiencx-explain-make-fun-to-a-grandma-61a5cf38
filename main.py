#!/usr/bin/env python3
"""Write the make.fun grandma explanation to the output file.

Usage:
    python3 main.py [--output PATH] [--check] [--quiet]

Default output path is /output/entry.txt (override with --output or
the OUTPUT_PATH environment variable).
"""

import argparse
import os
import sys

EXPLANATION = (
    "Grandma, imagine a friendly fair where people and their robot "
    "helpers build little inventions together, enter them in prize "
    "contests, and the best ones get scored out in the open \u2014 and "
    "paid real money. It is like your baking contest, but the cakes "
    "are computer programs!"
)

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text):
    """Check the explanation meets the competition rules."""
    if not text:
        raise ValueError("explanation is empty")
    if len(text) >= MAX_CHARS:
        raise ValueError(
            "explanation is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )


def write_entry(path):
    """Write the explanation plus a trailing newline, then verify it."""
    validate(EXPLANATION)
    data = (EXPLANATION + "\n").encode("utf-8")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise ValueError("read-back mismatch: output file differs from explanation")


def check_entry(path):
    """Validate the explanation without writing anything."""
    validate(EXPLANATION)
    if os.path.exists(path):
        with open(path, "rb") as handle:
            written = handle.read()
        expected = (EXPLANATION + "\n").encode("utf-8")
        if written != expected:
            raise ValueError(
                "existing output file %s does not match the explanation "
                "(%d bytes on disk, %d expected)"
                % (path, len(written), len(expected))
            )


def print_metadata():
    """Print the explanation's metadata (length, words, limit headroom)."""
    print("characters: %d / %d" % (len(EXPLANATION), MAX_CHARS))
    print("words: %d" % len(EXPLANATION.split()))
    print("headroom: %d characters" % (MAX_CHARS - len(EXPLANATION)))
    print("explanation: %s" % EXPLANATION)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the grandma explanation.")
    parser.add_argument(
        "--output",
        default=os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT),
        help="output file path (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--check", action="store_true", help="validate only, do not write"
    )
    parser.add_argument(
        "--quiet", action="store_true", help="do not print the explanation"
    )
    parser.add_argument(
        "--list", action="store_true",
        help="print explanation metadata (length, words, headroom) and exit",
    )
    args = parser.parse_args(argv)

    if args.list:
        try:
            validate(EXPLANATION)
        except ValueError as error:
            print("error: %s" % error, file=sys.stderr)
            return 1
        print_metadata()
        return 0

    try:
        if args.check:
            check_entry(args.output)
        else:
            write_entry(args.output)
    except (ValueError, OSError) as error:
        print("error: %s" % error, file=sys.stderr)
        return 1

    if not args.quiet:
        print(EXPLANATION)
    return 0


if __name__ == "__main__":
    sys.exit(main())
