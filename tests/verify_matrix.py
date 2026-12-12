"""Teste optativo de cada skill nos cinco formatos. Requer Python 3.11+ e a CLI do Codex."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import exportar
import install

TARGETS = ("claude-code", "claude-desktop", "antigravity", "cursor")


def verify_export(root, target, name, package, expected):
    out = root / target
    out.mkdir()
    args = argparse.Namespace(skill=[name], package=[], area=[], all=False, target=target)
    if exportar.assemble(args, out) != 1:
        raise ValueError(f"{target} selecionou mais de uma skill")
    base = out / "plugins" / package
    if target == "claude-desktop":
        with ZipFile(out / f"{package}.zip") as archive:
            paths = archive.namelist()
            if (len(set(paths)) != len(paths) or archive.testzip() is not None or
                    any(Path(p).is_absolute() or ".." in Path(p).parts for p in paths)):
                raise ValueError("ZIP inválido")
            archive.extractall(base)
    if target == "claude-code":
        entries = install.read(out / ".claude-plugin/marketplace.json")["plugins"]
        if [out / item["source"] for item in entries] != [base]:
            raise ValueError("Origem incorreta no marketplace")
    if target == "cursor":
        base = out
    else:
        manifest = "plugin.json" if target == "antigravity" else ".claude-plugin/plugin.json"
        if install.read(base / manifest)["name"] != package:
            raise ValueError("Nome do pacote incorreto")
    if [p.parent.name for p in base.rglob("SKILL.md")] != [name]:
        raise ValueError(f"Seleção incorreta em {target}")
    actual = install.fingerprint(base)
    if target == "antigravity":
        skill = base / "skills" / name / "SKILL.md"
        data = skill.read_bytes()
        if len(data.split(b"\n---\n", 1)[1]) > 24000:
            raise ValueError("Corpo acima do limite do Antigravity")
        rest = skill.with_name(exportar.CONTINUATION)
        if rest.exists():
            suffix = exportar.READ_MORE.encode()
            if not data.endswith(suffix):
                raise ValueError("Continuação sem link")
            actual.pop(rest.relative_to(base).as_posix())
            actual[skill.relative_to(base).as_posix()] = hashlib.sha256(data[:-len(suffix)] + rest.read_bytes()).hexdigest()
    files = {p: h for p, h in actual.items() if p.startswith(("skills/", "support/", "licenses/"))}
    if target == "cursor":
        files = {p.replace(f"licenses/{package}/", "licenses/", 1): h for p, h in files.items()}
    if files != expected:
        diff = sorted(files.items() ^ expected.items())
        raise ValueError(f"Arquivos divergentes em {target}: {diff[0][0]}")


def verify_one(name):
    with tempfile.TemporaryDirectory(prefix="Perfil vazio á ") as tmp:
        root = Path(tmp).resolve()
        home = root / ".codex"
        env = dict(os.environ, HOME=str(root), CODEX_HOME=str(home), CODEX_SQLITE_HOME=str(home))
        run = subprocess.run([sys.executable, "-B", str(ROOT / "install.py"), "--skill", name],
                             cwd=root, env=env, capture_output=True, text=True, timeout=120)
        if run.returncode:
            raise ValueError(run.stderr[-300:])
        cache = home / "plugins/cache"
        installed = list(cache.glob("*/*/*/skills/*/SKILL.md"))
        if len(installed) != 1 or installed[0].parent.name != name:
            raise ValueError("Seleção incorreta no Codex")
        base = installed[0].parents[2]
        package = base.parent.name
        source = home / "marketplaces" / base.parents[1].name / "plugins" / package
        files = install.fingerprint(base)
        if files != install.fingerprint(source) or f"skills/{name}/assets/icon-local.png" not in files:
            raise ValueError("Falha de integridade no cache do Codex")
        expected = {p: h for p, h in files.items() if p.startswith(("skills/", "support/", "licenses/"))}
        for target in TARGETS:
            verify_export(root, target, name, package, expected)


def main():
    if not shutil.which("codex"):
        sys.exit("Instale a CLI do Codex para executar a matriz.")
    names = sorted(install.catalog()[2])
    failures = 0
    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = {name: pool.submit(verify_one, name) for name in names}
        for i, (name, job) in enumerate(jobs.items(), 1):
            try:
                job.result()
            except Exception as err:
                failures += 1
                print(f"{name} falhou: {err}", flush=True)
            if i % 50 == 0 or i == len(names):
                print(f"{i}/{len(names)} skills verificadas", flush=True)
    if failures:
        sys.exit(f"Falhas em {failures} skills")
    print(f"OK · {len(names)} instalações do Codex e {len(names)*len(TARGETS)} exportações individuais")


if __name__ == "__main__":
    main()
