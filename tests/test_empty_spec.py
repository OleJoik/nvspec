import unittest

from tests import run_nvspec, tempfiles


FILES = {"empty_spec.lua": ""}


class CliTests(unittest.TestCase):
    def test_spec_without_tests_reports_empty_run(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 2, output)
        self.assertIn("Warning: no tests registered in", result.stderr)
        self.assertNotIn("PASS ", result.stdout)
        self.assertNotIn("FAIL ", result.stdout)
