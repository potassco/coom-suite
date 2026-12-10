"""
Test cases for bound functionalities.
"""

from contextlib import redirect_stdout
from unittest import TestCase
from unittest.mock import call, patch

from coomsuite.bounds import get_bound_iter, next_bound_converge
from coomsuite.bounds.multi_application import COOMMultiSolverApp
from coomsuite.bounds.multi_jump import COOMMultiSolverAppJump
from coomsuite.bounds.solver import BoundSolver


class TestBound(TestCase):
    """
    Test cases for bound iterator and convergence functions.
    """

    def test_bound_iter_linear(self) -> None:
        """
        Test the linear bound iterator.
        """
        bound_iter = get_bound_iter(algorithm="linear", start=0, step=1)
        self.assertEqual(next(bound_iter), 0)
        self.assertEqual(next(bound_iter), 1)
        self.assertEqual(next(bound_iter), 2)
        self.assertEqual(next(bound_iter), 3)

        bound_iter = get_bound_iter(algorithm="linear", start=5, step=2)
        self.assertEqual(next(bound_iter), 5)
        self.assertEqual(next(bound_iter), 7)
        self.assertEqual(next(bound_iter), 9)

    def test_bound_iter_exponential(self) -> None:
        """
        Test the exponential bound iterator.
        """
        bound_iter = get_bound_iter(algorithm="exponential", start=0, base=2.0)
        self.assertEqual(next(bound_iter), 0)
        self.assertEqual(next(bound_iter), 1)
        self.assertEqual(next(bound_iter), 2)
        self.assertEqual(next(bound_iter), 4)
        self.assertEqual(next(bound_iter), 8)

        bound_iter = get_bound_iter(algorithm="exponential", start=3, base=2.0)
        self.assertEqual(next(bound_iter), 3)
        self.assertEqual(next(bound_iter), 4)
        self.assertEqual(next(bound_iter), 8)

        bound_iter = get_bound_iter(algorithm="exponential", start=4, base=3.0)
        self.assertEqual(next(bound_iter), 4)
        self.assertEqual(next(bound_iter), 9)
        self.assertEqual(next(bound_iter), 27)

    def test_bound_iter_unknown(self) -> None:
        """
        Test invalid input for algorithm of bound iterator.
        """
        self.assertRaises(ValueError, get_bound_iter, "test", start=0)

    def test_converge(self) -> None:
        """
        Test computation of bound for convergence step.
        """
        self.assertEqual(next_bound_converge(3, 4), None)
        self.assertEqual(next_bound_converge(8, 16), 12)
        self.assertEqual(next_bound_converge(-1, 4), 1)
        self.assertEqual(next_bound_converge(3, 8), 5)

    def test_singleshot_converge(self) -> None:
        """
        Test converge function used in single shot solving.
        """
        solver = BoundSolver([""], solver="clingo", clingo_args=[], output_format="asp")

        with redirect_stdout(None):
            for init_unsat, init_sat, solve_returns, max_bound in [
                (4, 8, [10, 10], 5),
                (4, 8, [10, 20], 6),
                (4, 8, [20, 10], 7),
                (4, 8, [20, 20], 8),
                (4, 8, [65], None),
            ]:
                # returns = [10 if x else 20 for x in solve_returns]
                with (
                    patch.object(solver, "_solve", autospec=True, side_effect=solve_returns),
                    redirect_stdout(None),
                ):
                    ret = solver._converge(init_unsat, init_sat)
                    self.assertEqual(
                        ret,
                        max_bound,
                        (
                            f"failed with init_unsat={init_unsat}, init_sat={init_sat}, "
                            f"solve_returns={solve_returns}, max_bound={max_bound}"
                        ),
                    )
        # Test exception for invalid error code
        with (
            self.assertRaises(KeyError, msg="failed with exit code=99"),
            patch.object(solver, "_solve", autospec=True, side_effect=[99]),
            redirect_stdout(None),
        ):
            ret = solver._converge(4, 8)

    def test_get_bounds_singleshot(self) -> None:
        """
        Test get bounds function for singleshot solving.
        """
        solver = BoundSolver([""], solver="clingo", clingo_args=[], output_format="asp")

        for algorithm, initial_bound, step, base, solve_returns, converge_return, expected_converge_call in [
            ("linear", 0, None, None, [10], 0, call(-1, 0)),
            ("linear", 2, 2, None, [20, 10], 3, call(2, 4)),
            ("linear", 1, 1, None, [65], None, None),
            ("exponential", 3, None, 2.0, [10], 1, call(-1, 3)),
            ("exponential", 3, None, 2.0, [20, 10], 4, call(3, 4)),
            ("exponential", 1, None, 2.0, [65], None, None),
        ]:
            with (
                patch.object(solver, "_solve", autospec=True, side_effect=solve_returns) as mock_solve,
                patch.object(solver, "_converge", autospec=True, side_effect=[converge_return]) as mock_converge,
            ):
                # mock_solve.side_effect = solve_returns  # [10 if x else 20 for x in solve_returns]
                # mock_converge.side_effect = [converge_return]

                with redirect_stdout(None):
                    minimal_bound = solver.get_bounds(algorithm, initial_bound, step, base, use_multishot=False)

                fail_msg = (
                    f"failed with algorithm={algorithm}, initial_bound={initial_bound}, solve_returns={solve_returns}, "
                    f"converge_return={converge_return}, expected_converge_call={expected_converge_call}"
                )

                self.assertEqual(minimal_bound, converge_return, fail_msg)
                self.assertEqual(mock_converge.call_args, expected_converge_call, fail_msg)

        # Test exception for invalid exit code
        for algorithm in ["linear", "exponential"]:
            with (
                self.assertRaises(KeyError, msg=f"failed with algorithm={algorithm} and exit code=99"),
                patch.object(solver, "_solve", autospec=True) as mock_solve,
                patch.object(solver, "_converge", autospec=True) as mock_converge,
            ):
                mock_solve.side_effect = [99]

                with redirect_stdout(None):
                    solver.get_bounds(algorithm, 0, use_multishot=False)

    def test_get_bounds_multishot(self) -> None:
        """
        Test get bounds function for multishot solving.
        """
        solver = BoundSolver([""], solver="clingo", clingo_args=[], output_format="asp")

        for grounding, app_class in [("stepwise", COOMMultiSolverApp), ("jump-full", COOMMultiSolverAppJump)]:
            for exit_code, expected in [
                (10, 2),
                (20, 2),
                (30, 2),
                (0, None),
                (1, None),
                (33, None),
                (65, None),
                (85, None),
                (128, None),
            ]:
                with (
                    patch("coomsuite.bounds.solver.clingo_main", autospec=True, return_value=exit_code) as mock_main,
                    redirect_stdout(None),
                ):
                    minimal_bound = solver.get_bounds(
                        "linear", initial_bound=2, use_multishot=True, grounding=grounding
                    )

                fail_msg = f"failed with grounding={grounding}, exit_code={exit_code}"
                # clingo_main is mocked, so the bound of the application stays at the initial bound
                self.assertEqual(minimal_bound, expected, fail_msg)
                self.assertIsInstance(mock_main.call_args.args[0], app_class, fail_msg)
