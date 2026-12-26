"""Offline regression tests for the weekly draft handoff."""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import daily
import reserve


class WeeklyRecovery(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.output = self.root / "output"
        for hook in (patch.object(daily, "ROOT", self.root),
                     patch.object(reserve, "ROOT", self.root),
                     patch.dict(os.environ, GITHUB_OUTPUT=str(self.output)),
                     patch.object(daily, "research", return_value=[])):
            hook.start()
            self.addCleanup(hook.stop)

    def test_short_code_retries_then_uses_reserve(self):
        with patch.object(daily, "ai", return_value=({"code":"pass"}, "mock")) as ai:
            daily.generate()
            self.assertEqual([c.kwargs["retry"] for c in ai.call_args_list], [False, True])
        meta = json.loads((self.root / "draft/meta.json").read_text())
        self.assertEqual(meta["repo"], "reserve")
        self.assertEqual(self.output.read_text(), "ready=true\n")

    def test_existing_lab_is_skipped(self):
        (self.root / "labs" / daily.DAY).mkdir(parents=True)
        daily.generate()
        self.assertFalse(self.output.exists())

    def test_exhausted_reserve_stops(self):
        with patch.object(daily, "ai", side_effect=TimeoutError), patch.object(reserve, "LABS", []):
            with self.assertRaisesRegex(RuntimeError, "Reserve exhausted"):
                daily.generate()
        self.assertFalse(self.output.exists())

    def test_invalid_code_stays_rejected(self):
        with self.assertRaises(ValueError):
            daily.check_code("pass")
