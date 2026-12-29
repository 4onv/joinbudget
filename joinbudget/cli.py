"""Command-line entry point."""

import argparse
import json
import sys

from .core import InputError, analyze


def _limit(raw):
    n = int(raw)
    if n < 0:
        raise argparse.ArgumentTypeError("expected a nonnegative integer")
    return n


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Check a CSV join without writing joined rows.", allow_abbrev=False
    )
    parser.add_argument("left")
    parser.add_argument("right")
    parser.add_argument(
        "--key",
        action="append",
        required=True,
        help="left column, repeat for composite keys",
    )
    parser.add_argument(
        "--right-key",
        action="append",
        help="right counterpart, in order (defaults to left keys)",
    )
    parser.add_argument("--amount", help="left column in decimal currency units")
    parser.add_argument("--blanks", choices=["error", "unmatched"], default="unmatched")
    separators = {"comma": ",", "tab": "\t", "pipe": "|", "semicolon": ";"}
    parser.add_argument("--delimiter", choices=separators, default="comma")
    parser.add_argument(
        "--join",
        choices=["left", "right", "inner", "full"],
        default="left",
        help="select row budget target (default left)",
    )
    parser.add_argument("--max-rows", type=_limit)
    parser.add_argument("--max-unmatched-left", type=_limit)
    parser.add_argument(
        "--unique",
        choices=["left", "right", "both"],
        help="require unique nonblank keys",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)
    try:
        report = analyze(
            args.left,
            args.right,
            keys=args.key,
            right_keys=args.right_key,
            amount=args.amount,
            blanks=args.blanks,
            delimiter=separators[args.delimiter],
        )
    except InputError as exc:
        parser.error(str(exc))
    failures = []
    if args.max_rows is not None and report["rows"][args.join] > args.max_rows:
        failures.append(f"{args.join} row limit exceeded")
    if (
        args.max_unmatched_left is not None
        and report["left"]["unmatched_rows"] > args.max_unmatched_left
    ):
        failures.append("unmatched left limit exceeded")
    for side in ("left", "right"):
        if args.unique in (side, "both") and report[side]["duplicate_keys"]:
            failures.append(f"{side} keys repeated")
    if args.json:
        print(json.dumps({**report, "violations": failures}, sort_keys=True))
    else:
        for name, section in report.items():
            if isinstance(section, dict):
                section = "  ".join(f"{k}={v}" for k, v in section.items())
            print(f"{name}: {section}")
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
    return int(bool(failures))
