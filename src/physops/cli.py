"""
PhysOps Command Line Interface
=============================

Repository entry-point for future
decision-assurance workflows.

Author:
    Dr Siddharth Kulkarni

Repository:
    PhysOps
"""

from __future__ import annotations

import argparse

from physops import __version__
from physops.core.constants import (
    PHYSOPS_NAME,
)


def build_parser() -> argparse.ArgumentParser:
    """
    Build CLI parser.
    """

    parser = argparse.ArgumentParser(
        prog="physops",
        description=(
            "Decision assurance for "
            "physical systems."
        ),
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help="Display version information.",
    )

    return parser


def main() -> int:
    """
    CLI entry point.
    """

    parser = build_parser()

    args = parser.parse_args()

    if args.version:

        print(
            f"{PHYSOPS_NAME} "
            f"{__version__}"
        )

        return 0

    parser.print_help()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
