"""Execute each standalone example and verify its documented output."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


class StandaloneExamplesTests(unittest.TestCase):
    def test_all_twenty_core_examples(self) -> None:
        examples = sorted((ROOT / "examples").glob("*.py"))
        self.assertEqual(len(examples), 20)
        for example in examples:
            with self.subTest(example=example.name):
                result = subprocess.run(
                    [PYTHON, str(example)],
                    cwd=ROOT,
                    check=True,
                    capture_output=True,
                    text=True,
                )
                expected = next(
                    line.removeprefix("Expected output: ").strip()
                    for line in example.read_text(encoding="utf-8").splitlines()
                    if "Expected output:" in line
                )
                self.assertIn(expected, result.stdout)

    def test_sqlite_example(self) -> None:
        result = subprocess.run(
            [PYTHON, str(ROOT / "integrations" / "sqlite_crud.py")],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("updated role: DevOps Engineer", result.stdout)
        self.assertIn("remaining employees: 0", result.stdout)

    def test_boto3_example_uses_offline_stub(self) -> None:
        result = subprocess.run(
            [PYTHON, str(ROOT / "integrations" / "boto3_s3_inventory.py")],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("buckets: ['interview-demo-bucket']", result.stdout)


if __name__ == "__main__":
    unittest.main()
