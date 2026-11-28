import unittest
from textwrap import dedent

from tests import run_nvspec, tempfiles


FILES = {
    "nested_spec.lua": dedent(
        """\
        local nvspec = require("nvspec")

        nvspec.describe("outer", function()
            nvspec.describe("inner", function()
                nvspec.it("works", function() assert(true) end)
            end)
        end)
        """
    ),
}


class CliTests(unittest.TestCase):
    def test_nested_suite_name_is_reported(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 0, output)
        self.assertIn("PASS outer > inner > works", result.stdout)
