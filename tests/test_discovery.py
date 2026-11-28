import unittest
from textwrap import dedent

from tests import run_nvspec, tempfiles


def passing_spec(name):
    return dedent(
        f"""\
        local nvspec = require("nvspec")
        nvspec.describe("{name}", function()
            nvspec.it("runs", function() assert(true) end)
        end)
        """
    )


FILES = {
    "z_spec.lua": passing_spec("z"),
    "nested/m_spec.lua": passing_spec("m"),
    "a_spec.lua": passing_spec("a"),
    "ignored.lua": 'error("ordinary Lua file was loaded")',
    "almost_spec.lua.bak": 'error("backup file was loaded")',
}


class CliTests(unittest.TestCase):
    def test_specs_are_recursive_sorted_and_suffix_matched(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 0, output)
        a = result.stdout.index("PASS a > runs")
        m = result.stdout.index("PASS m > runs")
        z = result.stdout.index("PASS z > runs")
        self.assertLess(a, m)
        self.assertLess(m, z)
        self.assertIn("3 passed, 0 failed", result.stdout)
        self.assertNotIn("was loaded", output)
