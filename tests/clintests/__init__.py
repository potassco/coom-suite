"""
Contains custom clintest Tests.
"""

from clingo import Symbol
from clintest.assertion import Equals, False_, Implies, Optimal, SubsetOf, SupersetOf, True_
from clintest.protocol import Model
from clintest.quantifier import All, Exact, Last
from clintest.test import And, Assert, Test

TEST_EMPTY = Assert(All(), SubsetOf(set()))
TEST_UNSAT = Assert(Exact(0), False_())


def NumModels(n: int) -> Test:
    """
    clintest.Test for checking that a program has a certain number of models.
    """
    return Assert(Exact(n), True_())


def StableModels(*args: set[Symbol | str], solver: str = "clingo") -> Test:
    """
    clintest.Test for checking that a program has a certain set of stable models.

    Works with clingo, flingo, and clingcon.
    For clingo-lpx only works if no numeric, non-discrete attributes are present as not all values are enumerated.

    Args:
        args: The set of stable models as a set of sets of strings or clingo symbols
        solver: The solver with which the test is run
    """
    return And(NumModels(len(args)), *(Assert(Exact(1), EqualsTheory(a, solver=solver)) for a in args))


def OptimalModel(model: set[Symbol | str], solver: str = "clingo") -> Test:
    """
    clintest.Test for checking that a program has a certain optimal stable model.

    Args:
        model: The optimal stable model as a set of sets of strings or clingo symbols
        solver: The solver with which the test is run
    """
    if solver in ["flingo", "clingcon"]:
        return Assert(Last(), EqualsTheory(model, solver=solver))  # flingo does not return when a model is optimal
        # same for clingcon?
    return Assert(All(), Implies(Optimal(), EqualsTheory(model, solver=solver)))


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
                s
                for s in model.symbols(shown=True, theory=True)
                if s.name not in ["__csp", "__def", "__csp_cost", "__lpx"]
            }
