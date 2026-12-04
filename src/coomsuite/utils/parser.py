"""
The command line parser for the project.
"""

from argparse import ArgumentParser
from importlib import metadata
from textwrap import dedent
from typing import Any, cast

from coomsuite import SOLVERS

from . import logging

__all__ = ["get_parser"]

VERSION = metadata.version("coomsuite")


def get_parser() -> ArgumentParser:
    """
    Return the parser for command line options.
    """
    parser = ArgumentParser(
        prog="coomsuite",
        description=dedent("""\
            The COOM suite is a package providing functionality
            to parse and solve product configuration problems specified in COOM.
            """),
    )
    levels = [
        ("error", logging.ERROR),
        ("warning", logging.WARNING),
        ("info", logging.INFO),
        ("debug", logging.DEBUG),
    ]

    def get(levels: list[tuple[str, int]], name: str) -> int | None:
        for key, val in levels:
            if key == name:
                return val
        return None  # nocoverage

    parser.add_argument(
        "--log",
        default="warning",
        choices=[val for _, val in levels],
        metavar=f"{{{','.join(key for key, _ in levels)}}}",
        help="set log level [%(default)s]",
        type=cast(Any, lambda name: get(levels, name)),
    )

    parser.add_argument("--version", "-v", action="version", version=f"%(prog)s {VERSION}")

    subparsers = parser.add_subparsers(help="Sub commands", dest="command")

    # -------------
    #  Convert parser
    # -------------
    parser_convert = subparsers.add_parser("convert", help="Convert COOM instance to ASP.")
    parser_convert.add_argument(
        "input",
        type=str,
        help="""
        Input the COOM model file corresponding to the instance. Converted instance is printed to console by default.
        Specify output directory with '--output' to save .""",
    )
    parser_convert.add_argument(
        "--output",
        "-o",
        type=str,
        default=None,
        help="Path to output directory. (Optional)",
    )

    parser_convert.add_argument("--user-input", "-u", type=str, help="Input the COOM user input.")

    # -------------
    #  Check parser
    # -------------
    parser_check = subparsers.add_parser("check", help="Check a solution in COOM or ASP.")
    parser_check.add_argument(
        "input",
        type=str,
        help="Path to the COOM model file",
    )
    parser_check.add_argument(
        "solution",
        type=str,
        help="Path to the instance file to check (.coom or .lp)",
    )

    parser_check.add_argument("--user-input", "-u", type=str, help="Input the COOM user input.")
    parser_check.add_argument(
        "--max-bound",
        "-b",
        type=int,
        default=0,
        help="Max bound for preprocessing",
    )
    # -------------
    # Solve parser
    # -------------
    parser_solve = subparsers.add_parser(
        "solve",
        help="Converts and solves the COOM instance.",
        epilog=(
            "In addition to the above commands, all usual clingo commands can be used, e.g., -n0 to print all models."
        ),
    )
    parser_solve.add_argument(
        "input",
        type=str,
        help="Path to the COOM model file to solve",
    )
    parser_solve.add_argument("--user-input", "-u", type=str, help="Input the COOM user input.")

    parser_solve.add_argument("--solver", "-s", type=str, help="Set solver", choices=SOLVERS, default="clingo")

    parser_solve.add_argument(
        "--output", "-o", type=str, help="Set console output format", choices=["asp", "coom"], default="asp"
    )
    parser_solve.add_argument("--show-facts", action="store_true", help="Show preprocessed fact format")
    parser_solve.add_argument(
        "--bounds",
        "-b",
        type=str,
        help="Solve with search for bounds for problems with unbounded cardinalities (Default is linear)",
        choices=["linear", "exponential"],
        default="linear",
    )
    parser_solve.add_argument(
        "--multishot",
        "-m",
        action="store_true",
        help="""
        Use multi-shot solving for problems with unbounded cardinalities.
        (If --bounds is not used this flag is ignored.)""",
    )
    parser_solve.add_argument(
        "--initial-bound",
        "-i",
        type=int,
        default=0,
        help="Initial bound for the incremental search algorithm (Default is 0)",
    )
    parser_solve.add_argument(
        "--step", type=int, default=1, help="Step size for linear incremental search algorithm (Default is 1)"
    )
    parser_solve.add_argument(
        "--base",
        type=float,
        default=2.0,
        help="Base of the exponential for exponential incremental search algorithm (Default is 2.0)",
    )
    parser_solve.add_argument(
        "--grounding",
        type=str,
        choices=["stepwise", "jump-extend", "jump-full"],
        default="stepwise",
        help="""
        Multishot grounding strategy: 'stepwise' grounds every bound, 'jump-extend'/'jump-full'
        only ground solved bounds using the extend/full incremental-function encoding.
        (If --multishot is not used this flag is ignored.)""",
    )
    parser_solve.add_argument(
        "--fix-externals",
        action="store_true",
        help="""
        Fix externals whose value cannot change anymore.
        (If --multishot is not used this flag is ignored.)""",
    )
    return parser
