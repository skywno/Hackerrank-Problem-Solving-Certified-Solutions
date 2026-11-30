"""Feed parent.txt and file_size.txt to solution.py and compare OUTPUT_PATH with expected.txt.

parent.txt is the parent array. file_size.txt is the files_size array.
Each file starts with its length, then one integer per line.

From this directory:

    OUTPUT_PATH=output.txt python3 solution.py < <(cat parent.txt file_size.txt)
"""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent


class TestSolutionIO(unittest.TestCase):
    def test_long_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            output_path = Path(tmp) / "output.txt"
            env = os.environ.copy()
            env["OUTPUT_PATH"] = str(output_path)
            try:
                completed = subprocess.run(
                    [sys.executable, str(HERE / "solution.py")],
                    input=(HERE / "parent.txt").read_text()
                    + (HERE / "file_size.txt").read_text(),
                    text=True,
                    capture_output=True,
                    env=env,
                    timeout=60,
                )
            except subprocess.TimeoutExpired:
                self.fail("solution.py did not finish within 60 seconds")
            self.assertEqual(
                completed.returncode,
                0,
                completed.stderr,
            )
            self.assertEqual(
                output_path.read_text(),
                (HERE / "expected.txt").read_text(),
            )


if __name__ == "__main__":
    unittest.main()
