import unittest

from tests import run_nvspec, tempfiles


FILES = {}


class CliTests(unittest.TestCase):
    def test_no_spec_files_reports_empty_run(self):
        with tempfiles(FILES) as directory:
            result = run_nvspec(directory)
        output = result.stdout + result.stderr

        self.assertEqual(result.returncode, 2, output)
        self.assertIn("Warning: no spec files found in", result.stderr)
        self.assertNotIn("PASS ", result.stdout)
        self.assertNotIn("FAIL ", result.stdout)
