"""
Contains custom clintest Tests.
"""

from clingo import Symbol
from clintest.assertion import Assertion, Equals, False_, Implies, Optimal, SubsetOf, SupersetOf, True_
from clintest.protocol import Model
from clintest.quantifier import All, Any, Exact, Last, LessEqual
from clintest.test import And, Assert, Test

TEST_EMPTY = Assert(All(), SubsetOf(set()))
TEST_UNSAT = Assert(Exact(0), False_())


def NumModels(n: int, mode: str = "exact") -> Test:
    """
    clintest.Test for checking an exact or maximum number of models.

    Args:
        n: The number of models
        mode: Whether to check for an exact number or at most that number
    """
    if mode == "exact":
        return Assert(Exact(n), True_())
    if mode == "atmost":
        return Assert(LessEqual(n), True_())
    raise ValueError(f"Unknown model count mode: {mode}")


def StableModels(*models: set[Symbol | str], solver: str = "clingo", numeric: bool = False) -> Test:
    """
    clintest.Test for checking that a program has a certain set of stable models.

    Works with clingo, flingo, and clingcon.
    For clingo-lpx with numeric attributes, only a subset of the expected models may be enumerated.

    Args:
        models: The set of stable models as a set of sets of strings or clingo symbols
        solver: The solver with which the test is run
        numeric: Whether a test contains a numeric attribute
    """
    if numeric and solver == "clingolpx":
        tests = [Assert(All(), IsExpectedModel(models, solver))]
        return And(NumModels(len(models), "atmost"), *tests)
    tests = [Assert(Exact(1), EqualsTheory(model, solver=solver)) for model in models]
    tests = [Assert(Exact(1), EqualsTheory(model, solver=solver)) for model in models]
    return And(NumModels(len(models)), *tests)


def OptimalModel(model: set[Symbol | str], solver: str = "clingo") -> Test:
    """
    clintest.Test for checking that a program has a certain optimal stable model.

    Args:
        model: The optimal stable model as a set of sets of strings or clingo symbols
        solver: The solver with which the test is run
    """
    if solver in ["flingo", "clingcon", "clingolpx"]:
        return Assert(
            Last(), EqualsTheory(model, solver=solver)
        )  # hybrid solver does not return when a model is optimal
    exists_test = Assert(Any(), assertion=Optimal())
    optimal_equals_test = Assert(All(), Implies(Optimal(), EqualsTheory(model, solver=solver)))
    return And(exists_test, optimal_equals_test)


def Supersets(*args: set[Symbol | str]) -> Test:
    """
    clintest.Test for checking models of a program against a set of models using superset relation.
    """
    return And(NumModels(len(args)), *(Assert(Exact(1), SupersetOf(a)) for a in args))


class EqualsTheory(Equals):
    """
    A clintest Equals assertion that can also check theory atoms and removes auxiliary atoms from flingo, clingcon, and clingo-lpx.

    Args:
        symbol (Symbol): A clingo symbol.
    """  # noqa: E501

    def __init__(self, symbols: set[Symbol | str], solver: str = "clingo") -> None:  # noqa: D107
        super().__init__(symbols)
        self.__symbols = self._Equals__symbols  # type: ignore
        self.solver = solver

    def holds_for(self, model: Model) -> bool:
        """
        Return whether this assertions holds for `model`.
        """
        if self.solver == "clingo":
            return super().holds_for(model)
        else:
            return self.__symbols == {
                s for s in model.symbols(shown=True, theory=True) if s.name in ["include", "value"]
            }


class IsExpectedModel(Assertion):
    """Check whether a model matches any of the expected models."""

    def __init__(self, expected_models: tuple[set[Symbol | str], ...], solver: str) -> None:
        """Create symbol-aware comparisons for the expected models."""
        self.expected_models = tuple(EqualsTheory(expected, solver=solver) for expected in expected_models)

    def holds_for(self, model: Model) -> bool:
        """Return whether the model is one of the expected models."""
        return any(expected.holds_for(model) for expected in self.expected_models)
