"""Valida os índices, a estrutura dos complementos e a seleção individual."""
from argparse import Namespace
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import extras
import install


class ExtrasTest(unittest.TestCase):
    def test_index(self):
        groups, ids = extras.catalog()
        self.assertEqual((len(groups), len(ids)), (32, 274))
        self.assertFalse(set(ids).intersection(install.catalog()[2]))
        text = (ROOT / "COMPLEMENTOS.md").read_text(encoding="utf-8")
        self.assertCountEqual(re.findall(r"\[\x60([a-z0-9-]+)\x60\]\(complementos/", text), ids.keys())
        for group, (source, entries) in groups.items():
            self.assertTrue(source["url"].startswith("https://github.com/"))
            self.assertTrue(source["license"])
            for name, path in entries.items():
                self.assertIn(f"(complementos/{group}/{path.as_posix()})", text)
                self.assertIn(f"--extras --skill {name} --dest ./{name}`", text)
        self.assertFalse(any(p.is_symlink() for p in extras.ROOT.rglob("*")))

    def test_export(self):
        with tempfile.TemporaryDirectory() as tmp, redirect_stdout(StringIO()):
            dest = Path(tmp) / "skills extras"
            args = Namespace(target=None, area=[], update=False, list=False, all=False,
                             skill=["migration-safety", "code-review"], package=["dbhub"],
                             dry_run=True, dest=dest)
            extras.export(args)
            self.assertFalse(dest.exists())
            args.dry_run = False
            extras.export(args)
            self.assertCountEqual([p.parent.name for p in dest.rglob("SKILL.md")],
                                  ["migration-safety", "code-review", "explore", "setup"])
            self.assertTrue((dest / "backend-design/LICENSE").is_file())
            before = install.fingerprint(dest)
            with self.assertRaises(ValueError):
                extras.export(args)
            self.assertEqual(before, install.fingerprint(dest))
            args.dest = dest.parent / "outra"
            args.skill = ["../private"]
            with self.assertRaises(ValueError):
                extras.export(args)
            self.assertFalse(args.dest.exists())
