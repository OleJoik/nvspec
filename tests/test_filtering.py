import unittest
from textwrap import dedent

from tests import run_nvspec, tempfiles


FILES = {
    "filter_spec.lua": dedent(
        """\
        local nvspec = require("nvspec")

        nvspec.describe("filtering", function()
            nvspec.it("first test", function() assert(true) end)
            nvspec.it("second test", function() assert(true) end)
        end)
        """
    ),
}


class CliTests(unittest.TestCase):
    def test_filter_runs_only_matching_test(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory, "second test")
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 0, output)
        self.assertIn("PASS filtering > second test", result.stdout)
        self.assertNotIn("filtering > first test", result.stdout)
        self.assertIn("1 passed, 0 failed", result.stdout)

    def test_unmatched_filter_reports_empty_run(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory, "missing test")
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 2, output)
        self.assertIn('Warning: no tests match "missing test"', result.stderr)
        self.assertNotIn("PASS ", result.stdout)
        self.assertNotIn("FAIL ", result.stdout)
