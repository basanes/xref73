"""Command-line entry point for the xref73 pipeline.

Run ``python -m xref73.cli --help`` to list the stages. Every stage is a stub
until implemented; stubs exit with status 0 so ``make all`` stays green.
"""

import argparse
import sys
from collections.abc import Sequence

from xref73 import __version__

STAGES: dict[str, str] = {
    "data": "Acquire and validate input data (stub).",
    "build": "Build typed, scored and explained cross-reference links (stub).",
    "evaluate": "Evaluate links against golden sets and write metrics (stub).",
    "figures": "Render the arc diagram and supporting figures (stub).",
}


def build_parser() -> argparse.ArgumentParser:
    """Create the top-level parser with one sub-command per pipeline stage."""
    parser = argparse.ArgumentParser(
        prog="xref73",
        description="Typed, scored and explained Bible cross-references (73-book canon).",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subparsers = parser.add_subparsers(dest="stage", required=True, metavar="STAGE")
    for name, help_text in STAGES.items():
        subparsers.add_parser(name, help=help_text, description=help_text)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and dispatch to the requested stage."""
    args = build_parser().parse_args(argv)
    print(f"[xref73] stage '{args.stage}' is not implemented yet.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
