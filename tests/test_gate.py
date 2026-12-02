import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "change-order-math" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "change-order-math" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_change_order_math", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'change': 'Add a second landing page for the launch.',
 'old_total': 1200,
 'delta': 600,
 'new_total': 2000}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("sum" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
