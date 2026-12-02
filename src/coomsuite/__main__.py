"""
The main entry point for the application.
"""

import sys
from os.path import basename, join, splitext

from . import check_solution, convert_coom, solve, write_facts
from .bounds.solver import BoundSolver
from .preprocess import preprocess
from .utils.logging import configure_logging, get_logger
from .utils.parser import get_parser


def main() -> None:
    """
    Run the main function.
    """
    parser = get_parser()
    args, solver_args = parser.parse_known_args()
    configure_logging(sys.stderr, args.log, sys.stderr.isatty())

    log = get_logger("main")

    # log.info("info")
    # log.warning("warning")
    # log.debug("debug")
    # log.error("error")

    log.info("Converting COOM file %s", args.input)
    serialized_facts, unbounded, optimize = convert_coom(
        args.input, coom_user=args.user_input if args.user_input else None
    )

    if args.command == "convert":
        if args.output is None:
            print(serialized_facts)
        else:
            write_facts(serialized_facts, join(args.output, splitext(basename(args.input))[0] + "-coom.lp"))
    elif args.command == "check":
        # with TemporaryDirectory() as temp_dir:
        #     temp_file = join(temp_dir, "serialized-facts.lp")
        #     log.info("Saving serialized facts to %s", temp_file)
        #     write_facts(serialized_facts, temp_file)

        processed_facts = preprocess(
            serialized_facts=serialized_facts,
            max_bound=args.max_bound,
            discrete=True,
        )
        result = check_solution("".join(processed_facts), args.solution)
        print(result)

    elif args.command == "solve":
        log.info("Solving COOM file %s", args.input)

        # with TemporaryDirectory() as temp_dir:
        #     temp_file = join(temp_dir, "serialized-facts.lp")
        #     log.info("Saving serialized facts to %s", temp_file)
        #     write_facts(serialized_facts, temp_file)

        if args.show_facts:
            print(
                "\n".join(
                    preprocess(
                        serialized_facts=serialized_facts,
                        max_bound=args.initial_bound,
                        discrete=True,
                        multishot=args.multishot,
                    )
                )
            )  # nocoverage
        elif unbounded:
            bound_solver = BoundSolver(serialized_facts, args.solver, solver_args + ["--opt-mode=ignore"], args.output)
            bound = bound_solver.get_bounds(
                algorithm=args.bounds,
                initial_bound=args.initial_bound,
                step=args.step,
                base=args.base,
                use_multishot=args.multishot,
                grounding=args.grounding,
                fix_externals=args.fix_externals,
            )
            if bound is None:
                sys.exit(1)
            if optimize:
                print(f"\n Optimizing with minimal upper bound {bound}.")
                solve(serialized_facts, args.solver, bound, solver_args, args.output)
                print(f"\n The minimal upper bound is {bound}.")
            else:
                print(f"\n The minimal upper bound is {bound}.")
        else:
            solve(serialized_facts, args.solver, 0, solver_args, args.output)


if __name__ == "__main__":
    main()
