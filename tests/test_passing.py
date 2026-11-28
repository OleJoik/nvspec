import unittest
from textwrap import dedent

from tests import run_nvspec, tempfiles


FILES = {
    "fixture_spec.lua": dedent(
        """\
        local nvspec = require("nvspec")

        nvspec.describe("passing spec", function()
            nvspec.it("succeeds", function()
                assert(true)
            end)
        end)
        """
    ),
}


class CliTests(unittest.TestCase):
    def test_passing_spec_is_reported(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 0, output)
        self.assertIn("PASS passing spec > succeeds", result.stdout)
        self.assertIn("1 passed, 0 failed", result.stdout)
        self.assertNotIn("FAIL ", result.stdout)
