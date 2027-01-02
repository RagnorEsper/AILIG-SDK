"""Edge-case tests that do not require a built AILIG core binary."""
import os
import unittest

from ailig_ai_sdk.execution import Budget, Executor


class BudgetBoundsTest(unittest.TestCase):
    def test_default_budget_is_valid(self):
        Budget()  # must not raise

    def test_rejects_out_of_range(self):
        with self.assertRaises(ValueError):
            Budget(wall_ms=50)
        with self.assertRaises(ValueError):
            Budget(cpu_seconds=10)
        with self.assertRaises(ValueError):
            Budget(memory_bytes=32 * 1024**2)
        with self.assertRaises(ValueError):
            Budget(max_operations=0)


class ExecutorAuthorizationTest(unittest.TestCase):
    def test_denied_without_authorization(self):
        exe = Executor("/bin/true", authorized=False)
        result = exe.execute("ailig 0.1\nmodule t\nprofile pure\nlet x:i32 = 1\nreturn x\n")
        self.assertEqual(result["status"], "denied")
        self.assertIn("authorization", result["diagnostic"])

    def test_missing_runner_binary_when_authorized(self):
        exe = Executor("/nonexistent/runner", authorized=True)
        # Will fail later when trying to start; we only check it does not immediately deny
        result = exe.execute("ailig 0.1\nmodule t\nprofile pure\nlet x:i32 = 1\nreturn x\n")
        self.assertNotEqual(result["status"], "denied")


if __name__ == "__main__":
    unittest.main()
