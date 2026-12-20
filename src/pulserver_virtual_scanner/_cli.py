"""Headless scan and console entry points."""

from __future__ import annotations

import argparse
import sys


def main(argv: list[str] | None = None) -> int:
    """Run a virtual scanner command and return its exit status."""
    args = list(sys.argv[1:] if argv is None else argv)
    if args and args[0] in ("scan", "console"):
        from pulserver._memory import without_huge_page_advice

        without_huge_page_advice()
        if args[0] == "scan":
            from ._command import main as scan

            return scan(args[1:])
        from ._console import main as console

        return console(args[1:])
    parser = argparse.ArgumentParser(
        prog="pulserver-virtual-scanner",
        description="Simulate an acquisition or serve the virtual scanner console.",
    )
    parser.add_argument("command", choices=["scan", "console"])
    try:
        parser.parse_args(args)
    except SystemExit as exc:
        return int(exc.code)
    return 2


if __name__ == "__main__":
    sys.exit(main())
