"""
The coomsuite project.
"""

from tempfile import NamedTemporaryFile

from antlr4 import FileStream
from clingo import Control, SolveResult
from clingo.application import clingo_main

from .application import COOMSolverApp
from .preprocess import check_user_input, preprocess
from .utils import coom2asp, get_encoding, run_antlr4_visitor
from .utils.logging import get_logger

log = get_logger("main")

SOLVERS = ["clingo", "flingo"]


def write_facts(facts: str, outfile: str) -> None:  # nocoverage
    """
    Write ASP facts to a file.

    Args:
        facts (str): ASP facts
        outfile (str): Output file
    """
    with open(outfile, "w", encoding="utf8") as f:
        f.write("%%% serialized COOM facts \n")
        f.write(facts)
    log.info("ASP file saved in %s", outfile)


def convert_coom(coom_model: str, coom_user: str | None = None) -> tuple[str, bool, bool]:  # nocoverage
    """
    Convert a COOM instance into ASP.

    Args:
        coom_model (str): COOM model file .coom
        coom_user (str, optional): COOM user input file .coom
    """
    unbounded = False
    optimize = False

    input_stream_model = FileStream(coom_model, encoding="utf-8")
    asp_instance = "\n".join(
        [f"coom_{a}" if a != "" else a for a in run_antlr4_visitor(input_stream_model, grammar="model")]
    )

    if "#sup" in asp_instance:
        unbounded = True
    if "coom_minimize" in asp_instance or "coom_maximize" in asp_instance:
        optimize = True
    if coom_user is not None:
        input_stream_user = FileStream(coom_user, encoding="utf-8")
        asp_instance += "\n".join(
            [f"coom_{a}" if a != "" else a for a in run_antlr4_visitor(input_stream_user, grammar="user")]
        )

    return asp_instance, unbounded, optimize


def check_solution(model_facts: str, solution_file: str) -> SolveResult:
    """
    Check a solution to a COOM model specified in the COOM or ASP output format.
    """
    ctl = Control(message_limit=0)
    ctl.add(model_facts)

    if solution_file.endswith(".coom"):
        with open(solution_file, mode="r") as f:
            solution_facts = f.readlines()
        solution_facts = " ".join([f"{coom2asp(f)}." for f in solution_facts])
        ctl.add(solution_facts)
    elif solution_file.endswith(".lp"):
        ctl.load(solution_file)

    encoding = "solution-check.lp"
    ctl.load(get_encoding(encoding))

    ctl.ground()
    return ctl.solve()


def solve(
    serialized_facts: str,
    solver: str,
    max_bound: int,
    clingo_args: list[str],
    output: str,
) -> int:  # nocoverage
    """
    Preprocesses and solves a serialized COOM instance.
    """
    # Preprocess serialized ASP facts
    processed_facts = preprocess(
        serialized_facts=serialized_facts,
        max_bound=max_bound,
        discrete=solver == "clingo",
    )
    check_user_input(processed_facts)

    # TODO: compare with adding via backend or other methods
    with NamedTemporaryFile(mode="w", delete=False) as tmp:
        tmp_name = tmp.name
        tmp.write("".join(processed_facts))

    # Solve the ASP instance
    return clingo_main(
        COOMSolverApp(
            options={
                "solver": solver,
                "output_format": output,
            }
        ),
        [tmp_name] + clingo_args,
    )
