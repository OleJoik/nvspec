import unittest
from textwrap import dedent

from tests import run_nvspec, tempfiles


FILES = {
    "mixed_spec.lua": dedent(
        """\
        local nvspec = require("nvspec")

        nvspec.describe("mixed", function()
            nvspec.it("passes first", function() assert(true) end)
            nvspec.it("fails", function() error("mixed failure") end)
            nvspec.it("passes last", function() assert(true) end)
        end)
        """
    ),
}


class CliTests(unittest.TestCase):
    def test_failure_does_not_stop_remaining_tests(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 1, output)
        self.assertIn("PASS mixed > passes first", result.stdout)
        self.assertIn("FAIL mixed > fails", result.stdout)
        self.assertIn("PASS mixed > passes last", result.stdout)
        self.assertIn("2 passed, 1 failed", result.stdout)
        self.assertIn("Failed tests:\n  mixed > fails", result.stdout)
