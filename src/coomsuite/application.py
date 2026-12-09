"""
Clingo application class extended to solve COOM configuration problems.
"""

import textwrap
from collections.abc import Callable, Sequence
from typing import Any

import constraint_handler
from clingcon import ClingconTheory
from clingo import Control, Model, Symbol
from clingo.application import Application, ApplicationOptions, Flag
from clingo.ast import Location, Position, ProgramBuilder, Rule, parse_files
from clingo.script import enable_python
from clingo.symbol import Function, Number, String, SymbolType
from clingolpx import ClingoLPXTheory
from flingo.__main__ import CSP, DEF, MAX_INT, MIN_INT, Statistic
from flingo.__main__ import AppConfig as FlingoConfig
from flingo.parsing import THEORY, HeadBodyTransformer
from flingo.translator import Translator

from .utils import add_facts_backend, asp2coom, get_encoding
from .utils.logging import get_logger

# mypy: allow-untyped-calls
log = get_logger("main")


def rational2float(rational: str, precision: int | None = None) -> float:
    """
    Convert a rational number as a string to a float with optional rounding precision.
    """
    try:
        numerator, denominator = rational.split("/")
    except ValueError:
        numerator = rational
        denominator = 1
    value = float(numerator) / float(denominator)
    if precision:
        value = round(value, precision)
    return value


def _get_valuation(model: Model, solver: str) -> list[Symbol]:
    """
    Create value/2 predicates of hybrid solvers for model output.
    """

    def _convert_lpx(args: list[Symbol]) -> list[Symbol]:
        """
        Convert clingo-lpx assignments to integers if possible.
        """
        variable, value = args
        is_int = model.contains(Function("datatype", [variable, String("int")]))
        if is_int:
            return [variable, Number(int(value.string))]
        precision_iter = iter(a.arguments[1].number for a in model.symbols(atoms=True) if a.name == "precision")
        precision = next(precision_iter, None)
        return [variable, String(str(rational2float(value.string, precision)))]

    if solver in ["flingo", "clingcon"]:
        return [
            Function("value", assignment.arguments)
            for assignment in model.symbols(theory=True)
            if assignment.name == CSP
            and len(assignment.arguments) == 2
            and assignment.arguments[0].type is SymbolType.String
            and model.contains(Function("include", [String(assignment.arguments[0].string)]))
        ]
    elif solver == "clingolpx":
        return [
            Function("value", _convert_lpx(assignment.arguments))
            for assignment in model.symbols(theory=True)
            if assignment.name == "__lpx"
            and len(assignment.arguments) == 2
            and assignment.arguments[0].type is SymbolType.String
            and model.contains(Function("include", [String(assignment.arguments[0].string)]))
        ]
    raise ValueError(f"Unknown solver {solver}.")  # nocoverage


def _sym_to_prg(symbols: Sequence[Symbol], output: str | None = "asp") -> str:  # nocoverage
    """
    Convert symbols into a program.
    """
    sorted_symbols = sorted(symbols)
    if output == "asp":
        output_list = [f"{s!s}" for s in sorted_symbols]
    elif output == "coom":
        output_list = [f"{asp2coom(s)}" for s in sorted_symbols]
    else:
        raise ValueError(f"Unrecognized output format: {output}")
    return "\n".join(output_list)


class COOMSolverApp(Application):
    """
    Application class extending clingo.
    """

    _options: dict[str, Any]
    _istest: bool
    _log_level: str
    config: Any
    _propagator: ClingconTheory | ClingoLPXTheory
    program_name: str = "COOM Suite"
    version: str = "1.3.0"

    def __init__(
        self,
        log_level: str = "",
        facts: list[Symbol] | None = None,
        options: dict[str, Any] | None = None,
        istest: bool = False,
    ) -> None:
        """
        Create application.
        """
        self._facts = list(facts) if facts is not None else []
        self._options = {"solver": "clingo", "output_format": "asp"} if options is None else options
        self._istest = istest
        self._log_level = "WARNING" if log_level == "" else log_level
        self.config = FlingoConfig(MIN_INT, MAX_INT, Flag(False), Flag(False), DEF)
        if self._options["solver"] == "clingolpx":
            self._propagator = ClingoLPXTheory()
        else:
            self._propagator = ClingconTheory()

    def parse_log_level(self, log_level: str) -> bool:  # nocoverage
        """
        Parse log.
        """
        if log_level is not None:
            self._log_level = log_level.upper()
            return self._log_level in ["INFO", "WARNING", "DEBUG", "ERROR"]

        return True

    def register_options(self, options: ApplicationOptions) -> None:  # nocoverage
        """
        Add custom options.
        """
        group = "Clingo.COOM"
        options.add(
            group,
            "log",
            textwrap.dedent("""\
                Provide logging level.
                                            <level> ={debug|info|error|warning}
                                            (default: warning)"""),
            self.parse_log_level,
            argument="<level>",
        )
        # options.add_flag(
        #     group, "view", "Visualize the first solution using clinguin", self._view
        # )

    def on_model(self, model: Model) -> None:  # nocoverage
        """
        Handle each model after it is found.

        Args:
            model (Model): clingo Model
        """
        if self._options["solver"] in ["flingo", "clingcon", "clingolpx"]:
            self._propagator.on_model(model)

            if self._istest:
                # this slows down solving considerably but makes tests for clingo and hybrid solvers uniform
                # better way?
                model.extend(_get_valuation(model, self._options["solver"]))
        # log.debug("------- Full model -----") # disabled because makes solving much slower
        # log.debug("\n".join([str(s) for s in model.symbols(atoms=True, shown=True, theory=True)]))

    def print_model(self, model: Model, printer: Callable[[], None]) -> None:  # noqa: ARG002  # nocoverage
        """
        Print a model on the console.
        """
        output_symbols = list(model.symbols(shown=True))
        if self._options["solver"] in ["flingo", "clingcon", "clingolpx"]:
            output_symbols.extend(_get_valuation(model, self._options["solver"]))
        print(_sym_to_prg(output_symbols, self._options["output_format"]))

    def main(self, control: Control, files: Sequence[str]) -> None:
        """
        Run the main function.
        """
        enable_python()
        add_facts_backend(control, self._facts)
        encoding = get_encoding(f"encoding-base-{self._options['solver']}.lp")
        show = get_encoding(f"show-{self._options['solver']}.lp")
        for f in files:
            control.load(f)

        if self._options["solver"] == "clingo":
            control.load(encoding)
            control.load(show)
            control.ground()
            control.solve()
        elif self._options["solver"] == "constraint-handler":
            constraint_handler.add_to_control(control)
            control.load(encoding)
            control.load(show)
            control.ground()
            control.solve()
        elif self._options["solver"] in ["flingo", "clingcon", "clingolpx"]:
            if self._options["solver"] == "clingolpx":
                self._propagator.configure("strict", "1")

            self._propagator.register(control)
            if self._options["solver"] in ["flingo", "clingcon"]:
                self._propagator.configure("max-int", str(self.config.max_int))
                self._propagator.configure("min-int", str(self.config.min_int))

            if self._options["solver"] == "flingo":
                control.add("base", [], THEORY)

                with ProgramBuilder(control) as bld:
                    hbt = HeadBodyTransformer()

                    parse_files([encoding, show], lambda ast: bld.add(hbt.visit(ast)))
                    pos = Position("<string>", 1, 1)
                    loc = Location(pos, pos)
                    for rule in hbt.rules_to_add:
                        bld.add(Rule(loc, rule[0], rule[1]))  # nocoverage # Not sure when this is needed
            else:
                with ProgramBuilder(control) as bld:
                    parse_files([encoding, show], lambda stm: self._propagator.rewrite_ast(stm, bld.add))

            control.ground([("base", [])])

            if self._options["solver"] == "flingo":
                translator = Translator(control, self.config, Statistic())
                translator.translate(control.theory_atoms)

            self._propagator.prepare(control)
            control.solve(on_model=self.on_model, on_statistics=self._propagator.on_statistics)
