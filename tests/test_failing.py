import unittest
from textwrap import dedent

from tests import run_nvspec, tempfiles


FILES = {
    "fixture_spec.lua": dedent(
        """\
        local nvspec = require("nvspec")

        nvspec.describe("failing spec", function()
            nvspec.it("reports failure", function()
                error("intentional failure")
            end)
        end)
        """
    ),
}


class CliTests(unittest.TestCase):
    def test_failing_spec_is_reported(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 1, output)
        self.assertIn("FAIL failing spec > reports failure", result.stdout)
        self.assertIn("intentional failure", result.stdout)
