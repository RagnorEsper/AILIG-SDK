"""Unit tests for the client that do not require a built core binary."""
import os
import unittest
from pathlib import Path

from ailig_ai_sdk.client import BackendError, Client


class ClientDiagnosticsTest(unittest.TestCase):
    def test_missing_binary_raises_clear_error(self):
        missing = Path("/nonexistent/ailig-ai-sdk")
        client = Client(missing)
        with self.assertRaises(BackendError) as ctx:
            client.capabilities()
        self.assertIn("not found", str(ctx.exception))
        self.assertIn(str(missing), str(ctx.exception))

    def test_oversized_request_rejected_before_exec(self):
        client = Client("/bin/true")  # any existing file; we never reach it
        huge = "x" * 70_000
        with self.assertRaises(ValueError) as ctx:
            client.check(huge)
        self.assertIn("byte limit", str(ctx.exception))

    def test_source_must_be_string(self):
        client = Client("/bin/true")
        with self.assertRaises(TypeError):
            client.check(123)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
