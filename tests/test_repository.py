from __future__ import annotations

import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_continue_test import SOURCE, build_bytes  # noqa: E402
from validate_repository import EXPERIMENT, validate_repository  # noqa: E402


class RepositoryTests(unittest.TestCase):
    def test_production_and_experiment_validation(self) -> None:
        result = validate_repository()
        self.assertEqual(result["production_templates"], 23)
        self.assertEqual(result["bulk_bytes"], 94576)
        self.assertEqual(result["experiments"], 1)

    def test_continue_experiment_is_reproducible(self) -> None:
        self.assertEqual(build_bytes(SOURCE.read_bytes()), EXPERIMENT.read_bytes())


if __name__ == "__main__":
    unittest.main()
