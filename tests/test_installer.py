"""Tests with temporary homes. Integration uses the real Codex executable."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))
import install


class CatalogTest(unittest.TestCase):
    def test_packages(self):
        markets, packs, skills = install.catalog()
        self.assertEqual((len(markets),len(packs),len(skills)), (6,31,202))
        icons = set()
        for k,(_,folder,names) in packs.items():
            a = install.read(folder / "plugin.json")
            b = install.read(folder / ".codex-plugin/plugin.json")
            self.assertEqual(a["version"],b["version"])
            self.assertEqual(a["extensions"]["com.openai"]["interface"],b["interface"])
            for field in ["composerIcon","logo","logoDark"]:
                self.assertTrue((folder / b["interface"][field]).read_bytes().startswith(b"\x89PNG"))
            for name in names:
                d = folder / "skills" / name
                self.assertRegex((d / "SKILL.md").read_text().split("---",2)[1], rf'(?m)^name: "?{name}"?$')
                self.assertIn("icon-local.png",(d / "agents/openai.yaml").read_text())
                icons.add((d / "assets/icon-local.png").read_bytes())
        self.assertEqual(len(icons),len(skills))

    def test_individual(self):
        markets,packs,skills = install.catalog()
        with tempfile.TemporaryDirectory() as tmp:
            for n,k in skills.items():
                dest = Path(tmp) / n
                install.compose(dest, markets[packs[k][0]], {k:{n}}, packs)
                self.assertEqual([p.parent.name for p in dest.rglob("SKILL.md")], [n])
                shutil.rmtree(dest)


@unittest.skipUnless(shutil.which("codex"),"Codex CLI not installed")
class InstallTest(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.home = Path(root.name).resolve()
        self.codex = self.home / ".codex"
        self.env = dict(os.environ,HOME=str(self.home),CODEX_HOME=str(self.codex),CODEX_SQLITE_HOME=str(self.codex))

    def run_cli(self,*args,ok=True):
        p = subprocess.run([sys.executable,str(REPO/"install.py"),*args],env=self.env,cwd=self.home,
                           stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,timeout=180)
        self.assertEqual(p.returncode==0,ok,p.stdout)
        return p.stdout

    def test_conflicts(self):
        self.run_cli("--skill","unknown",ok=False)
        self.run_cli("--all","--dry-run")
        self.assertFalse(self.codex.exists())
        f = self.codex / "skills/fastapi/SKILL.md"
        f.parent.mkdir(parents=True)
        f.write_text("personal")
        self.run_cli("--package","backend",ok=False)
        self.assertEqual(f.read_text(),"personal")

    def test_incremental(self):
        self.run_cli("--skill","postgres-migrations")
        self.run_cli("--skill","postgresql-code-review")
        self.assertIn("já está instalada",self.run_cli("--skill","postgresql-code-review"))
        self.run_cli("--package","sql","--package","backend")
        self.run_cli("--area","dados","--update")
        self.run_cli("--all")
        self.assertIn("já está instalada",self.run_cli("--all"))
        files = list((self.codex / "plugins/cache").glob("*/*/*/skills/*/SKILL.md"))
        self.assertEqual(len(files),202)
        self.assertEqual({p.parent.name for p in files},set(install.catalog()[2]))
        self.assertEqual(len(list((self.codex/"marketplaces").glob("*/plugins/*/plugin.json"))),31)
        f = self.codex/"marketplaces/dados/plugins/sql/skills/postgres-migrations/SKILL.md"
        f.write_text("local")
        self.run_cli("--package","sql","--update",ok=False)
        self.assertEqual(f.read_text(),"local")

if __name__=="__main__":
    unittest.main()
