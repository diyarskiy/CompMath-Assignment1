import math
import unittest
from unittest.mock import patch

from problems import PROBLEMS
from bisection_falsePosition import bisection, false_position

METHODS = [("Bisection", bisection), ("False Position", false_position)]


def print_results():
    for name, f, g, df, a, b, x0 in PROBLEMS:
        for method_name, method in METHODS:
            root, steps, status = method(f, a, b)
            final_step = steps[-1] if steps and steps[-1] is not None else "-"
            print(name, method_name)
            print("Root:", root)
            print("Iterations:", len(steps))
            print("Final step:", final_step)
            print("Residual:", abs(f(root)))
            print("Status:", status)
            print()


class TestBracketingMethods(unittest.TestCase):
    def test_endpoint_roots(self):
        for _, method in METHODS:
            self.assertEqual(method(lambda x: x, 0, 2), (0, [], "converged"))
            self.assertEqual(method(lambda x: x - 2, 0, 2), (2, [], "converged"))
            # Endpoint roots must be accepted even without a sign change.
            self.assertEqual(method(lambda x: (x - 2)**2, 0, 2),
                             (2, [], "converged"))

    def test_first_trial_root(self):
        for _, method in METHODS:
            self.assertEqual(method(lambda x: x - 1, 0, 2),
                             (1, [None], "converged"))

    def test_no_bracket(self):
        for _, method in METHODS:
            for f, a, b in [(lambda x: x*x + 1, -1, 1),
                            (lambda x: -x*x - 1, -1, 1),
                            (lambda x: x + 1, 0, 0)]:
                root, steps, status = method(f, a, b)
                self.assertEqual(status, "no_bracket")
                self.assertEqual(steps, [])

    def test_iteration_count_and_steps(self):
        for _, method in METHODS:
            trials = []

            def f(x):
                trials.append(x)
                return x**2 - 2

            root, steps, status = method(f, 1, 2)
            self.assertEqual(status, "converged")
            self.assertEqual(len(steps), len(trials) - 2)
            self.assertIsNone(steps[0])
            self.assertEqual(steps[1:],
                             [abs(y - x) for x, y in zip(trials[2:], trials[3:])])
            self.assertEqual(root, trials[-1])

    def test_strict_stopping_rule(self):
        # Both methods halve this interval because the magnitudes are equal.
        def f(x):
            return -1 if x < 1e-10 else 1

        for _, method in METHODS:
            root, steps, status = method(f, 0, 4e-9)
            self.assertEqual(status, "converged")
            self.assertEqual(len(steps), 3)
            self.assertEqual(steps[1], 1e-9)
            self.assertLess(steps[2], 1e-9)

            # A small interval does not make the first trial converged.
            root, steps, status = method(f, 0, 4e-10)
            self.assertEqual(status, "converged")
            self.assertEqual(len(steps), 2)

    def test_problem_set_c(self):
        known_roots = {"P1": 3, "P2": 0.2576276530497367, "P3": 3, "P4": 3}

        for name, f, g, df, a, b, x0 in PROBLEMS:
            for method_name, method in METHODS:
                with self.subTest(problem=name, method=method_name):
                    root, steps, status = method(f, a, b)
                    self.assertIsNone(steps[0])
                    self.assertLessEqual(len(steps), 200)
                    self.assertTrue(a <= root <= b)

                    if name == "P3" and method == false_position:
                        # The triple root makes standard regula falsi very slow.
                        self.assertEqual(status, "max_iter")
                        self.assertEqual(len(steps), 200)
                        self.assertGreater(abs(root - 3), 1e-3)
                        self.assertGreaterEqual(steps[-1], 1e-9)
                    else:
                        self.assertEqual(status, "converged")
                        self.assertLess(abs(root - known_roots[name]), 1e-8)
                        self.assertLess(abs(f(root)), 1e-7)
                        self.assertTrue(f(root) == 0 or steps[-1] < 1e-9)

    def test_max_iterations(self):
        # Force a short limit to test both methods independently.
        with patch("bisection_falsePosition.MAX_ITER", 2):
            for _, method in METHODS:
                root, steps, status = method(lambda x: x*x - 2, 1, 2)
                self.assertEqual(status, "max_iter")
                self.assertEqual(len(steps), 2)

    def test_division_by_zero(self):
        for _, method in METHODS:
            def f(x):
                if x == 1:
                    return 1 / 0
                return x - 1

            root, steps, status = method(f, 0, 2)
            self.assertEqual(status, "failed")
            self.assertEqual(steps, [None])

            root, steps, status = method(lambda x: 1 / x, 0, 2)
            self.assertEqual(status, "failed")
            self.assertEqual(steps, [])

        # Equal finite endpoint values must be rejected before division.
        self.assertEqual(false_position(lambda x: 1, 0, 2)[2], "no_bracket")

    def test_numerical_edge_cases(self):
        for _, method in METHODS:
            self.assertEqual(method(lambda x: math.nan, 0, 2)[2], "diverged")
            self.assertEqual(method(lambda x: x, math.inf, 2)[2], "diverged")

            def f(x):
                return math.inf if x == 1 else x - 1

            root, steps, status = method(f, 0, 2)
            self.assertEqual(status, "diverged")
            self.assertEqual(steps, [None])

            root, steps, status = method(lambda x: x - 2e12, -2e12, 6e12)
            self.assertEqual(status, "diverged")
            self.assertEqual(len(steps), 1)

            # Tiny endpoint magnitudes must not underflow the sign check.
            root, steps, status = method(lambda x: (x - 1) * 1e-200, 0, 2)
            self.assertEqual((root, steps, status), (1, [None], "converged"))

        root, steps, status = false_position(
            lambda x: -1e308 if x < 1 else 1e308, 0, 2)
        self.assertEqual(status, "diverged")
        self.assertEqual(len(steps), 1)


if __name__ == "__main__":
    print_results()
    unittest.main(verbosity=2)
