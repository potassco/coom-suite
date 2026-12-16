"""
Test cases for solving.
"""

from unittest import TestCase

from . import run_test, unpack_test
from .clintests.tests_solve import TESTS_SOLVE


class TestSolver(TestCase):
    """
    Test cases for the clingo encoding.
    """

    def run_test(
        self, test_name: str, solver: list[str] | None = None, extra_ctl_args: list[str] | None = None
    ) -> None:
        """
        Run a clintest test with the clingo encoding.
        """
        if solver is None:
            solver = ["clingo", "flingo", "clingcon", "clingolpx", "constraint-handler"]
        ctl_args = ["0"]
        if extra_ctl_args:
            ctl_args += extra_ctl_args
        for s in solver:
            test, facts, file = unpack_test(test_name, TESTS_SOLVE, solver=s)
            run_test(test, file=file, facts=facts, ctl_args=ctl_args, solver=s)

    def test_structure(self) -> None:
        """
        Test structure generation.
        """
        self.run_test("empty")
        self.run_test("optional_part")
        self.run_test("mandatory_part")
        self.run_test("part_with_cardinality")
        self.run_test("optional_part_with_subpart")

    def test_attributes(self) -> None:
        """
        Test attribute generation.
        """
        self.run_test("simple_discrete_str")
        self.run_test("optional_discrete_str")
        self.run_test("multiple_discrete_str")

        self.run_test("simple_discrete_int")
        self.run_test("optional_discrete_int")
        self.run_test("multiple_discrete_int")

        self.run_test("simple_discrete_float", solver=["clingolpx", "constraint-handler"])
        self.run_test("optional_discrete_float", solver=["clingolpx", "constraint-handler"])
        self.run_test("multiple_discrete_float", solver=["clingolpx", "constraint-handler"])

        self.run_test("simple_numeric_int")
        self.run_test("optional_numeric_int")
        self.run_test("multiple_numeric_int")

        self.run_test("simple_numeric_float", solver=["clingolpx", "constraint-handler"])
        self.run_test("optional_numeric_float", solver=["clingolpx", "constraint-handler"])
        # Is this test really needed?
        # self.run_test("multiple_numeric_float", solver=["clingolpx", "constraint-handler"])

        # Unbounded ranges not supported in clingo, clingo-lpx, and constraint-handler
        self.run_test("unbounded_numeric_int", solver=["flingo", "clingcon"])
        self.run_test("unbounded_numeric_int_below", solver=["flingo", "clingcon"])
        self.run_test("unbounded_numeric_int_above", solver=["flingo", "clingcon"])

    def test_boolean_constraints(self) -> None:
        """
        Test Boolean constraints.
        """
        self.run_test("eq_sat")
        self.run_test("neq_sat")
        self.run_test("le_sat")
        self.run_test("leq_sat")
        self.run_test("ge_sat")
        self.run_test("geq_sat")

        self.run_test("eq_unsat")
        self.run_test("neq_unsat")
        self.run_test("le_unsat")
        self.run_test("leq_unsat")
        self.run_test("ge_unsat")
        self.run_test("geq_unsat")

        self.run_test("par_sat")
        self.run_test("neg_sat")
        self.run_test("or_sat")
        self.run_test("and_sat")

        self.run_test("par_unsat")
        self.run_test("neg_unsat")
        self.run_test("or_unsat")
        self.run_test("and_unsat")

        self.run_test("binary_undef")
        self.run_test("unary_undef")
        self.run_test("condition_path")

    def test_table_constraints(self) -> None:
        """
        Test table constraints.
        """
        self.run_test("table_discrete_str")
        self.run_test("table_discrete_int")
        self.run_test("table_discrete_float", ["clingolpx", "constraint-handler"])
        self.run_test("table_wildcard")
        self.run_test("table_numeric_int")
        self.run_test("table_numeric_float", ["clingolpx", "constraint-handler"])
        self.run_test("table_mixed")
        self.run_test("table_undef")
        self.run_test("table_undef2")
        self.run_test("empty_table")

    def test_arithmetics(self) -> None:
        """
        Test arithmetic formulas.
        """
        self.run_test("plus_sat")
        self.run_test("minus_sat")
        self.run_test("mult_sat")
        self.run_test("unary_plus_sat")
        self.run_test("unary_minus_sat")

        self.run_test("plus_unsat")
        self.run_test("minus_unsat")
        self.run_test("mult_unsat")
        self.run_test("unary_minus_unsat")

        self.run_test("plus_undef_sat")
        self.run_test("minus_undef_sat")
        self.run_test("plus_undef_unsat")
        self.run_test("minus_undef_unsat")

        self.run_test("optional_operand")

        self.run_test("precedence_sat")
        self.run_test("precedence_par_sat")
        self.run_test("precedence_unsat")
        self.run_test("precedence_par_unsat")

    def test_aggregates(self) -> None:
        """
        Test aggregation functions.
        """
        self.run_test("count")
        self.run_test("sum")
        self.run_test("min", ["clingo", "flingo", "constraint-handler"])
        self.run_test("max", ["clingo", "flingo", "constraint-handler"])

    def test_defaults(self) -> None:
        """
        Test solving defaults.
        """
        # self.run_test("default_simple_discrete_str")
        # self.run_test("default_simple_discrete_int")
        # self.run_test("default_simple_numeric_int")
        # self.run_test("default_simple_numeric_float", solver=["clingolpx", "constraint-handler"])

        # self.run_test("default_optional_discrete_str")
        # self.run_test("default_optional_discrete_int")
        # self.run_test("default_optional_numeric_int")
        # self.run_test("default_optional_numeric_float", solver=["clingolpx", "constraint-handler"])

        # self.run_test("default_simple_user")
        # self.run_test("default_simple_include")

        self.run_test("default_expressions")
        self.run_test("default_undefined")

    def test_optimization(self) -> None:
        """
        Test solving optimization statements.
        """
        self.run_test("minimize", extra_ctl_args=["--opt-mode=optN"], solver=["constraint-handler"])
        self.run_test("maximize", extra_ctl_args=["--opt-mode=optN"], solver=["constraint-handler"])
        # self.run_test("minimize_priority", solver=["clingo"], extra_ctl_args=["--opt-mode=optN"])
        # self.run_test("maximize_priority", solver=["clingo"], extra_ctl_args=["--opt-mode=optN"])
        # self.run_test("minimize_maximize_function", solver=["clingo"], extra_ctl_args=["--opt-mode=optN"])
        # self.run_test("maximize_minimize_function", solver=["clingo"], extra_ctl_args=["--opt-mode=optN"])

    def test_user_input(self) -> None:
        """
        Test solving user input.
        """
        self.run_test("add_part")
        self.run_test("add_attribute")
        self.run_test("set_value_discrete_str")
        self.run_test("set_value_discrete_int")
        self.run_test("set_value_discrete_float", solver=["clingolpx", "constraint-handler"])
        self.run_test("set_value_numeric_int")
        self.run_test("set_value_numeric_float", solver=["clingolpx", "constraint-handler"])

        self.run_test("set_invalid_variable")
        self.run_test("add_invalid_variable")
        self.run_test("set_invalid_type")
        self.run_test("set_invalid_value_discrete_str")
        self.run_test("set_invalid_value_discrete_int")

        self.run_test("set_invalid_value_numeric_int")
        self.run_test("set_invalid_value_numeric_float", solver=["clingolpx", "constraint-handler"])
