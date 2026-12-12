"""Tests with temporary homes. Integration uses the real Codex executable."""
import re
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
        self.assertEqual((len(markets),len(packs),len(skills)), (6,6,236))
        icons = set()
        titles = {}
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
                titles[name] = install.display_name(d)
                icons.add((d / "assets/icon-local.png").read_bytes())
        self.assertEqual(len(icons),len(skills))
        self.assertEqual(len(set(titles.values())), 236)
        for n, expected in {"pytest-coverage":"Pytest Coverage", "fastapi":"FastAPI", "java-springboot":"Spring Boot",
                            "ui-ux-pro-max":"UI UX Pro Max", "e2e-testing-patterns":"E2E Testing Patterns",
                            "csharp-lsp":"C# LSP (Roslyn)", "ffmpeg":"FFmpeg", "sql-code-review":"SQL Code Review",
                            "github-actions-advanced":"Advanced GitHub Actions", "threejs-gltf-loading":"Three.js glTF Loading"}.items():
            self.assertEqual(titles[n], expected)
        for k, expected_count in {"games":113, "design":16, "video":34, "development":42,
                                  "sql":8, "productivity":23}.items():
            self.assertEqual(len(packs[k][2]), expected_count)
        self.assertEqual({n: skills[n] for n in install.read(REPO/"docs/legacy.json")["gemini"]},
                         {"gemini-api-dev":"development", "gemini-live-api-dev":"development",
                          "gemini-api-cli":"video", "gemini-omni-flash-api":"video",
                          "genie-4-live-world":"games"})
        for alias, members in install.read(REPO/"docs/legacy.json").items():
            self.assertNotIn(alias, packs)
            self.assertTrue(set(members) <= set(skills))

    def test_individual(self):
        markets,packs,skills = install.catalog()
        with tempfile.TemporaryDirectory() as tmp:
            for n,k in skills.items():
                dest = Path(tmp) / n
                install.compose(dest, markets[packs[k][0]], {k:{n}}, packs)
                self.assertEqual([p.parent.name for p in dest.rglob("SKILL.md")], [n])
                folder = dest / "plugins" / k / "skills" / n
                text = (folder / "SKILL.md").read_text()
                for ref in re.findall(r"\]\(([^# )\n]+)", text):
                    if ":" not in ref and ref.endswith((".md", ".py", ".sh", ".mjs", ".js", ".yaml")):
                        self.assertTrue((folder / ref).is_file(), (n, ref))
                if n in install.read(REPO/"docs/legacy.json")["hyperframes"]:
                    launch = folder / "../../support/standalone/hyperframes/scripts/plugin-cli.mjs"
                    self.assertTrue(launch.is_file())
                if n in {"gemini-api-cli","gemini-omni-flash-api"}:
                    self.assertTrue((folder / "../../support/codex_vertex.py").is_file())
                    self.assertTrue((folder / "../gemini-omni-flash-api/scripts/video/generate_video.py").is_file())
                if n in ("remotion-best-practices", "remotion-markup"):
                    self.assertTrue((folder / "../remotion-maps/GUIDE.md").is_file())
                    for guide in (folder.parent).glob("*/GUIDE.md"):
                        for ref in re.findall(r"\]\((\.\./remotion-[a-z-]+/[^)]+)\)",guide.read_text()):
                            self.assertTrue((guide.parent / ref).is_file(), (guide, ref))
                if n == "website-to-hyperframes":
                    self.assertTrue((folder / "../hyperframes/scripts/animation-map.mjs").is_file())
                    self.assertTrue((folder / "../gsap/scripts/extract-audio-data.py").is_file())
                if n.startswith("godot-"):
                    self.assertTrue((folder / "../godot-nodes-scenes/scripts/check_godot_project.py").is_file())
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

    def test_repair_missing_cache_and_respect_changes(self):
        self.run_cli("--skill", "fastapi", "--skill", "pytest-coverage")
        cache = self.codex / "plugins/cache/desenvolvimento/development"
        path = next(cache.glob("*/skills/fastapi/SKILL.md"))
        original = path.read_bytes()
        path.unlink()
        self.run_cli("--skill", "fastapi", "--dry-run")
        self.assertFalse(path.exists())
        self.run_cli("--skill", "fastapi")
        self.assertEqual(path.read_bytes(), original)
        other = path.parent.parent / "pytest-coverage/assets/icon-local.png"
        icon = other.read_bytes()
        other.unlink()
        self.run_cli("--skill", "fastapi")
        self.assertEqual(other.read_bytes(), icon)
        path.write_text("local")
        self.run_cli("--skill", "fastapi", ok=False)
        self.assertEqual(path.read_text(), "local")
        self.run_cli("--skill", "fastapi", "--update")
        self.assertEqual(path.read_bytes(), original)
        shutil.rmtree(cache)
        self.run_cli("--skill", "fastapi")
        self.assertEqual(other.read_bytes(), icon)
        self.assertEqual(path.read_bytes(), original)

    def test_update_removes_retired_skills(self):
        self.run_cli("--skill","fastapi")
        area = self.codex / "marketplaces/desenvolvimento"
        folder = area / "plugins/development/skills"
        old = folder / "retired-example"
        old.mkdir()
        (old / "SKILL.md").write_text("retired")
        state = install.read(area / install.MARKER)
        state["selected"]["development"].append(old.name)
        state["files"] = install.fingerprint(area)
        install.save(area / install.MARKER, state)
        self.run_cli("--skill","pytest-coverage","--update")
        self.assertEqual({p.name for p in folder.iterdir()}, {"fastapi","pytest-coverage"})
        self.assertEqual(install.display_name(folder / "pytest-coverage"), "Pytest Coverage")

    def test_move_gemini_cli(self):
        self.run_cli("--skill","fastapi")
        area = self.codex / "marketplaces/desenvolvimento"
        folder = area / "plugins/development/skills"
        cli = "gemini-api-cli"
        shutil.copytree(install.catalog()[1]["video"][1]/"skills"/cli, folder/cli)
        state = install.read(area / install.MARKER)
        state["selected"]["development"].append(cli)
        state["files"] = install.fingerprint(area)
        install.save(area / install.MARKER, state)
        self.run_cli("--skill",cli,"--update")
        self.assertEqual({p.name for p in folder.iterdir()}, {"fastapi"})
        self.assertEqual(len(list((self.codex/"plugins/cache").glob("*/*/*/skills/*/SKILL.md"))), 2)
        self.assertTrue((self.codex/"marketplaces/video/plugins/video/skills"/cli/"SKILL.md").is_file())

    def test_video_consolidation(self):
        import tomllib
        old = self.codex / "plugins/cache/openai-curated-remote"
        groups = install.read(REPO/"docs/legacy.json")
        for name, version in (("hyperframes","0.1.2"),("remotion","4.0.544")):
            install.save(old/name/".codex-remote-plugin-install.json", {})
            install.save(old/name/version/".codex-plugin/plugin.json", {"name":name,"version":version,"skills":"./skills/"})
            for n in groups[name]:
                f = old/name/version/"skills"/n/"SKILL.md"
                f.parent.mkdir(parents=True)
                f.write_text(n)
        self.run_cli("--skill","remotion-create",ok=False)
        self.run_cli("--package","remotion","--package","hyperframes","--dry-run")
        self.assertFalse((self.codex/"config.toml").exists())
        self.run_cli("--package","video")
        cfg = tomllib.loads((self.codex/"config.toml").read_text())
        for name in ("hyperframes", "remotion"):
            self.assertFalse(cfg["plugins"][name+"@openai-curated-remote"]["enabled"])
        self.assertTrue(cfg["plugins"]["video@video"]["enabled"])
        self.assertIn("já está instalada",self.run_cli("--package","video"))

    def test_incremental(self):
        self.run_cli("--skill","postgres-migrations")
        self.run_cli("--skill","postgresql-code-review")
        self.assertIn("já está instalada",self.run_cli("--skill","postgresql-code-review"))
        self.run_cli("--package","sql","--package","backend")
        self.run_cli("--area","dados","--update")
        self.assertEqual(len(list((self.codex/"plugins/cache").glob("*/*/*/skills/*/SKILL.md"))), 16)
        self.run_cli("--package","design","--skill","gemini-omni-flash-api")
        self.assertEqual(len(list((self.codex/"plugins/cache").glob("*/*/*/skills/*/SKILL.md"))), 33)
        self.run_cli("--skill","obsidian-cli","--skill","notion-database-designer")
        self.assertEqual(len(list((self.codex/"plugins/cache").glob("*/*/*/skills/*/SKILL.md"))), 35)
        self.run_cli("--all")
        self.assertIn("já está instalada",self.run_cli("--all"))
        files = list((self.codex / "plugins/cache").glob("*/*/*/skills/*/SKILL.md"))
        self.assertEqual(len(files),236)
        self.assertEqual({p.parent.name for p in files},set(install.catalog()[2]))
        self.assertEqual(len(list((self.codex/"marketplaces").glob("*/plugins/*/plugin.json"))),6)
        f = self.codex/"marketplaces/dados/plugins/sql/skills/postgres-migrations/SKILL.md"
        f.write_text("local")
        self.run_cli("--package","sql","--update",ok=False)
        self.assertEqual(f.read_text(),"local")

if __name__=="__main__":
    unittest.main()
