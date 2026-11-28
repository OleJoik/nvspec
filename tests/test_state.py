import unittest
from textwrap import dedent

from tests import ROOT, run_command, tempfiles


FILES = {
    "state_spec.lua": dedent(
        """\
        local nvspec = require("nvspec")
        nvspec.describe("state", function()
            nvspec.it("runs once", function()
                _G.nvspec_runs = (_G.nvspec_runs or 0) + 1
            end)
        end)
        """
    ),
    "driver.lua": dedent(
        """\
        vim.opt.runtimepath:prepend(arg[1])
        local nvspec = require("nvspec")
        local directory = arg[2]

        local files, tests = nvspec.discover(directory)
        assert(files == 1 and tests == 1)

        -- Discovery replaces the registry instead of appending duplicate tests.
        files, tests = nvspec.discover(directory)
        assert(files == 1 and tests == 1)

        -- A run consumes its registry, so a second run must not rerun stale tests.
        assert(nvspec.run())
        assert(_G.nvspec_runs == 1)
        assert(nvspec.run())
        assert(_G.nvspec_runs == 1)
        """
    ),
}


class ApiTests(unittest.TestCase):
    def test_discovery_and_run_state_is_not_reused(self):
        with tempfiles(FILES) as directory:
            result = run_command(
                [
                    "nvim",
                    "--headless",
                    "-u",
                    "NONE",
                    "-i",
                    "NONE",
                    "--noplugin",
                    "-l",
                    directory / "driver.lua",
                    ROOT,
                    directory,
                ]
            )
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 0, output)
        self.assertEqual(result.stdout.count("PASS state > runs once"), 1)
        self.assertIn("1 passed, 0 failed", result.stdout)
        self.assertIn("0 passed, 0 failed", result.stdout)

