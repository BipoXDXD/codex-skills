"""Confere os comandos publicados e executa o arquivo real do npm sem rede."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install

NPX = "npx github:BipoXDXD/codex-skills#main"


class NpxTest(unittest.TestCase):
    def test_catalog_commands(self):
        _, packs, skills = install.catalog()
        catalog = (ROOT / "CATALOGO.md").read_text(encoding="utf-8")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        rows = re.compile(r"\| \[(.+?)\]\((.+?)\) \| `" + re.escape(NPX) + r" --skill ([a-z0-9-]+)` \|")
        self.assertCountEqual([row[2] for row in rows.findall(catalog)], skills.keys())
        for key, (_, folder, names) in packs.items():
            local = (folder / "README.md").read_text(encoding="utf-8")
            for doc in (catalog, readme, local):
                self.assertIn(f"`{NPX} --package {key}`", doc)
            self.assertCountEqual([row[2] for row in rows.findall(local)], names)
            for title, link, name in rows.findall(local):
                path = folder / "skills" / name
                self.assertEqual(title, install.display_name(path))
                self.assertEqual(folder / link, path / "SKILL.md")
                self.assertIn(f"[{title}]({path.relative_to(ROOT).as_posix()}/SKILL.md) | `{NPX} --skill {name}`", catalog)

    @unittest.skipUnless(shutil.which("npm") and shutil.which("npx"), "Requer npm e npx")
    def test_packed_install(self):
        with tempfile.TemporaryDirectory(prefix="npx perfil á ") as tmp:
            home = Path(tmp).resolve()
            work = home / "vazio"
            work.mkdir()
            env = dict(os.environ, HOME=str(home), CODEX_HOME=str(home / ".codex"),
                       CODEX_SQLITE_HOME=str(home / ".codex"), npm_config_cache=str(home / ".npm"),
                       npm_config_offline="true", npm_config_audit="false", npm_config_update_notifier="false")
            archive = subprocess.check_output(["npm", "pack", "--silent", "--pack-destination", str(home)],
                                              env=env, cwd=ROOT, text=True, timeout=120).strip()
            cmd = ["npx", "--yes", f"--package=file:{home / archive}", "bipo-skills"]
            def run(*args, ok=True):
                p = subprocess.run([*cmd, *args], cwd=work, env=env, text=True,
                                   capture_output=True, timeout=180)
                self.assertEqual(p.returncode == 0, ok, p.stdout + p.stderr)
                return p.stdout

            self.assertIn("sql@dados · 8", run("--package", "sql", "--dry-run"))
            run("--skill", "id-inexistente", ok=False)
            self.assertFalse((home / ".codex").exists())
            run("--target", "cursor", "--all", "--dest", "projeto teste/.cursor")
            dest = work / "projeto teste/.cursor"
            _, packs, skills = install.catalog()
            self.assertCountEqual([p.parent.name for p in dest.rglob("SKILL.md")], skills.keys())
            for _, folder, names in packs.values():
                for name in names:
                    self.assertEqual(install.fingerprint(folder / "skills" / name),
                                     install.fingerprint(dest / "skills" / name), name)
                if (folder / "support").is_dir():
                    self.assertEqual(install.fingerprint(folder / "support"), install.fingerprint(dest / "support"))
            if shutil.which("codex"):
                run("--skill", "postgres-migrations")
                cached = home / ".codex/plugins/cache"
                self.assertEqual([p.parent.name for p in cached.rglob("SKILL.md")], ["postgres-migrations"])
