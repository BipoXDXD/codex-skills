#!/usr/bin/env python3
"""Instala o catálogo local usando o cliente oficial do Codex. Python 3.11+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib

ROOT = Path(__file__).resolve().parent / "marketplaces"
HOME = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser().resolve()
INDEX = Path(".agents/plugins/marketplace.json")
MARKER = ".codex-skills-managed.json"
KEY = re.compile(r"[a-z0-9][a-z0-9-]*")

# npm omite arquivos .gitignore até dentro dos modelos. Restaure só os
# ausentes na cópia de instalação, sem alterar o checkout ou o cache do npx.
TEMPLATE_IGNORES = {
    "threejs-gameplay-systems": ("assets/threejs-vite-game",
        "node_modules/\ndist/\ntest-results/\nartifacts/\n*.log\n.DS_Store\n"),
    "media-use": (".", "eval-report.html\n"),
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def check(condition, message):
    if not condition:
        raise ValueError(message)


def catalog():
    markets, packs, skills = {}, {}, {}
    for area in sorted(ROOT.iterdir()):
        if not area.is_dir() or area.name.startswith("."):
            continue
        meta = read(area / INDEX)
        check(meta["name"] == area.name and KEY.fullmatch(area.name), f"Área inválida em {area}")
        markets[area.name] = meta
        for entry in meta["plugins"]:
            k = entry["name"]
            check(KEY.fullmatch(k) and k not in packs, f"Pacote repetido ou inválido: {k}")
            check(entry["source"] == {"source":"local","path":"./plugins/"+k}, f"Fonte inválida: {k}")
            folder = area / "plugins" / k
            check(not folder.is_symlink() and folder.resolve().is_relative_to(ROOT), str(folder))
            manifest = read(folder / ".codex-plugin/plugin.json")
            check(manifest["name"] == k, f"Manifesto incorreto: {k}")
            members = {f.parent.name for f in (folder / "skills").glob("*/SKILL.md")}
            check(members, f"Pacote vazio: {k}")
            packs[k] = (area.name, folder, members)
            for name in sorted(members):
                check(KEY.fullmatch(name) and name not in skills, f"Skill repetida ou inválida: {name}")
                skills[name] = k
    check(packs, "Catálogo vazio.")
    return markets, packs, skills


def display_name(folder):
    text = (folder / "agents/openai.yaml").read_text(encoding="utf-8")
    return json.loads(re.search(r"(?m)^  display_name: (.+)$", text)[1])


def command(*args):
    p = subprocess.run(["codex","plugin",*args,"--json"], capture_output=True, text=True,
                       env={**os.environ,"CODEX_HOME":str(HOME)})
    check(p.returncode == 0, p.stderr.strip() or p.stdout.strip() or "Falha na CLI do Codex.")
    return json.loads(p.stdout)


def fingerprint(folder):
    result = {}
    for f in sorted(folder.rglob("*")):
        check(not f.is_symlink(), f"Link inesperado: {f}")
        if f.is_file() and f != folder / MARKER and f.name != ".DS_Store":
            result[f.relative_to(folder).as_posix()] = hashlib.sha256(f.read_bytes()).hexdigest()
    return result


def compose(dest, meta, selection, packs):
    save(dest / INDEX, {**meta, "plugins":[i for i in meta["plugins"] if i["name"] in selection]})
    for name, selected in selection.items():
        _, src, members = packs[name]
        where = dest / "plugins" / name
        check(selected and selected <= members, f"Seleção inválida em {name}")
        check(not any(f.is_symlink() for f in src.rglob("*")), f"Link não permitido em {src}")
        shutil.copytree(src, where, ignore=shutil.ignore_patterns("skills", ".DS_Store", "__pycache__", "*.pyc"))
        # Preserve recursos compartilhados sem registrar outras skills.
        helpers = set()
        if name == "video":
            groups = read(ROOT.parent / "docs/legacy.json")
            if not selected.intersection(groups["hyperframes"]):
                shutil.rmtree(where / "support/standalone")
            elif selected.intersection({"website-to-hyperframes","hyperframes"}):
                helpers.update({"hyperframes","gsap"})
            if "remotion-best-practices" in selected:
                helpers.update(groups["remotion"])
            elif "remotion-markup" in selected:
                helpers.add("remotion-maps")
            if not selected.intersection({"gemini-api-cli", "gemini-omni-flash-api"}):
                (where / "support/codex_vertex.py").unlink()
        if "gemini-api-cli" in selected:
            helpers.add("gemini-omni-flash-api")
        if any(n.startswith("godot-") for n in selected):
            helpers.add("godot-nodes-scenes")
        if "python-design-patterns" in selected:
            helpers.add("python-testing-patterns")
        if any(n.startswith("threejs-") for n in selected):
            helpers.update({"threejs-game-director","threejs-aaa-graphics-builder",
                            "threejs-gameplay-systems","threejs-qa-release"})
        for skill in sorted(selected | helpers):
            d = where / "skills" / skill
            shutil.copytree(src / "skills" / skill, d, ignore=shutil.ignore_patterns(".DS_Store","__pycache__","*.pyc"))
            if skill in TEMPLATE_IGNORES:
                subdir, rules = TEMPLATE_IGNORES[skill]
                ignore = d / subdir / ".gitignore"
                if not ignore.exists():
                    ignore.write_bytes(rules.encode())
            if skill not in selected:
                (d / "SKILL.md").rename(d / "GUIDE.md")
        for skill in selected | helpers:
            f = where / "skills" / skill / ("SKILL.md" if skill in selected else "GUIDE.md")
            text = f.read_text(encoding="utf-8")
            for helper in helpers - selected:
                text = text.replace(f"../{helper}/SKILL.md", f"../{helper}/GUIDE.md")
            f.write_text(text, encoding="utf-8")
    save(dest / MARKER, {"selected":{k:sorted(v) for k,v in selection.items()}, "files":fingerprint(dest)})


def video_overlaps(selected, cfg):
    """Only replace complete, known, skill-only plugins in the local profile."""
    names = []
    for name, version in (("hyperframes", "0.1.2"), ("remotion", "4.0.544")):
        pid = name + "@openai-curated-remote"
        root = HOME / "plugins/cache/openai-curated-remote" / name
        entry = cfg.get("plugins", {}).get(pid)
        if (entry or {}).get("enabled") is False or not (root / ".codex-remote-plugin-install.json").is_file():
            continue
        manifests = list(root.glob("*/.codex-plugin/plugin.json"))
        originals = {p.parent.name for p in root.glob("*/skills/*/SKILL.md")}
        if selected.isdisjoint(originals):
            continue
        check(originals <= selected and manifests == [root / version / ".codex-plugin/plugin.json"]
              and read(manifests[0]).get("version") == version and entry is None,
              f"Conflito com {pid}. Instale o grupo completo ou desative o plugin avulso no Codex.")
        names.append(pid)
    return names


def disable_replaced_video_plugins(selected):
    config = HOME / "config.toml"
    original = config.read_text(encoding="utf-8")
    cfg = tomllib.loads(original)
    replaced = video_overlaps(selected, cfg)
    if not replaced:
        return
    updated = original
    for pid in replaced:
        updated += f'\n[plugins."{pid}"]\nenabled = false\n'
        cfg.setdefault("plugins", {})[pid] = {"enabled": False}
    check(tomllib.loads(updated) == cfg, "Configuração inesperada ao consolidar Vídeo.")
    with tempfile.NamedTemporaryFile(dir=HOME, mode="w", encoding="utf-8", delete=False) as f:
        pending = Path(f.name)
        f.write(updated)
    try:
        check(config.read_text(encoding="utf-8") == original and not config.is_symlink(),
              "A configuração mudou. Reaplique a atualização.")
        pending.replace(config)
    finally:
        pending.unlink(missing_ok=True)
    print("Plugins avulsos desativados localmente após a validação de Vídeo:", ", ".join(replaced))


def select_packages(args, markets, packs, skills, aliases):
    """Resolve IDs e grupos compartilhados pelo instalador e pelo exportador."""
    wanted = {}
    selected_ids = set(args.skill)
    for m in args.area:
        check(m in markets, f"Área desconhecida: {m}")
    for k in args.package:
        check(k in packs or k in aliases, f"Pacote desconhecido: {k}")
        if k in aliases:
            selected_ids.update(aliases[k])
    for k, (m, _, members) in packs.items():
        if args.all or m in args.area or k in args.package:
            wanted.setdefault(m, {})[k] = set(members)
    for skill in sorted(selected_ids):
        check(skill in skills, f"Skill desconhecida: {skill}")
        k = skills[skill]
        wanted.setdefault(packs[k][0], {}).setdefault(k,set()).add(skill)
    return wanted


def cache_complete(area, package, source):
    """Repare perdas no cache gerenciado sem sobrescrever edições em silêncio."""
    version = read(source / ".codex-plugin/plugin.json")["version"]
    check(re.fullmatch(r"[0-9A-Za-z][0-9A-Za-z.+-]*", version), "Versão local inválida.")
    cache = HOME / "plugins/cache" / area / package / version
    check(cache.resolve() == cache, f"Link inesperado em {cache}")
    if not cache.exists():
        return False
    original = fingerprint(source)
    actual = fingerprint(cache)
    check(all(actual[k] == original[k] for k in actual.keys() & original.keys()),
          f"Arquivos alterados em {cache}. Revise antes de usar --update.")
    missing = original.keys() - actual.keys()
    extra = actual.keys() - original.keys()
    check(not any(Path(p).name == "SKILL.md" for p in extra) and not (missing and extra),
          f"Arquivos extras em {cache}. Revise antes de usar --update.")
    return not missing


def plan(args, markets, packs, skills):
    config = HOME / "config.toml"
    cfg = tomllib.loads(config.read_text(encoding="utf-8")) if config.exists() else {}
    aliases = read(ROOT.parent / "docs/legacy.json")
    wanted = select_packages(args, markets, packs, skills, aliases)
    # Uma atualização parcial não deve duplicar nem perder a CLI movida para Vídeo.
    old = HOME / "marketplaces/desenvolvimento" / MARKER
    if old.is_file() and ("desenvolvimento" in wanted or
                          "gemini-api-cli" in wanted.get("video", {}).get("video", set())):
        previous = set(read(old)["selected"].get("development", []))
        if "gemini-api-cli" in previous:
            check(args.update, "Para mover Gemini API CLI para Vídeo, use --update.")
            current = previous & packs["development"][2]
            if "desenvolvimento" not in wanted:
                check(current, "Atualize com --package development --package video --update.")
                wanted["desenvolvimento"] = {"development": current}
            wanted.setdefault("video", {}).setdefault("video", set()).add("gemini-api-cli")
    off = {str(Path(s["path"]).expanduser().resolve()) for s in cfg.get("skills",{}).get("config",[])
           if s.get("path") and s.get("enabled") is False}
    plugins = cfg.get("plugins", {})
    jobs = []
    for m, request in wanted.items():
        dest = HOME / "marketplaces" / m
        check(not dest.is_symlink() and dest.resolve().is_relative_to(HOME), f"Destino inesperado: {dest}")
        reg = cfg.get("marketplaces",{}).get(m)
        if reg:
            check(reg.get("source_type") == "local" and Path(reg["source"]).resolve() == dest,
                  f"{m} já aponta para outra fonte. Nenhum cadastro foi substituído.")
        if dest.exists() and not (dest / MARKER).is_file():
            existing = all(plugins.get(f"{k}@{m}",{}).get("enabled") and
                           all((dest / "plugins" / k / "skills" / n / "SKILL.md").is_file() for n in ns)
                           for k, ns in request.items())
            check(reg and existing, f"{dest} já existe e não é gerenciado por este instalador.")
            print(f"{m} já instalado por outra fonte local. Mantido sem alterações.")
            continue
        state = read(dest / MARKER) if dest.exists() else {"selected":{}, "files":{}}
        if dest.exists():
            check(state["files"] == fingerprint(dest), f"Há edições locais em {dest}. Instalação interrompida.")
        selected = {k:set(ns) for k,ns in state["selected"].items()}
        # O antigo pacote Android foi descontinuado por completo.
        discontinued = {"android"} if m == "desenvolvimento" else set()
        retired = sorted(set(selected) & (aliases.keys() | discontinued))
        if retired:
            check(args.all and args.update, "Para migrar os pacotes anteriores, use --all --update.")
            for k in retired:
                if k not in discontinued:
                    check(selected[k] <= set(aliases[k]), f"Seleção desconhecida em {k}.")
                check(plugins.get(f"{k}@{m}",{}).get("enabled") is not False,
                      f"O pacote desativado {k} exige revisão antes de migrar.")
                del selected[k]
        for k in selected:
            check(k in packs and packs[k][0] == m, f"Registro local inconsistente: {k}")
            if selected[k] - packs[k][2]:
                check(args.update and k in request,
                      f"Há skills retiradas de {k}. Atualize a seleção com --update.")
                selected[k].intersection_update(packs[k][2])
        rerun = set()
        for k,ns in request.items():
            pid = f"{k}@{m}"
            check(not any(i.split("@")[0] == k and i != pid and p.get("enabled",True)
                          for i,p in plugins.items()), f"{k} já está ativo em outro marketplace.")
            check(plugins.get(pid,{}).get("enabled") is not False, f"{pid} foi desativado manualmente.")
            for n in ns:
                for base in (HOME / "skills", Path.home() / ".agents/skills"):
                    f = base / n / "SKILL.md"
                    check(not f.exists() or str(f.resolve()) in off,
                          f"Skill pessoal já existente: {n}. Desative a original no Codex para evitar duplicação.")
            if (not reg or not ns <= selected.get(k,set()) or not plugins.get(pid,{}).get("enabled")
                    or args.update or not cache_complete(m, k, dest / "plugins" / k)):
                rerun.add(k)
            selected.setdefault(k,set()).update(ns)
            if k == "video" and video_overlaps(selected[k], cfg):
                rerun.add(k)
        if rerun:
            jobs.append((m,dest,selected,rerun,bool(reg),state))
    return jobs


def install(args):
    markets, packs, skills = catalog()
    if args.list:
        for k,(m,_,ns) in packs.items():
            print(f"{m} / {k} ({len(ns)})")
            for n in sorted(ns):
                title = display_name(packs[k][1] / "skills" / n)
                print(f"  {title}  [{n}]")
        return
    jobs = plan(args, markets, packs, skills)
    if not jobs:
        print("A seleção já está instalada.")
        return
    for m,_,selected,rerun,_,_ in jobs:
        for k in sorted(rerun):
            print(f"{k}@{m} · {len(selected[k])} skill(s)")
    if args.dry_run:
        return
    check(shutil.which("codex"), "A CLI do Codex precisa estar no PATH.")
    for m,dest,selected,rerun,registered,state in jobs:
        dest.parent.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dest.parent,prefix=".codex-skills-") as tmp:
            stage = Path(tmp) / m
            compose(stage, markets[m], selected, packs)
            if dest.exists():
                check(fingerprint(dest)==state["files"], f"{dest} mudou durante a instalação.")
                for k in state["selected"]:
                    if k not in selected:
                        command("remove", f"{k}@{m}")
                for existing in set(selected) - rerun:
                    current = dest / "plugins" / existing
                    generated = stage / "plugins" / existing
                    if fingerprint(current) != fingerprint(generated):
                        shutil.rmtree(generated)
                        shutil.copytree(current, generated)
                save(stage / MARKER, {"selected":{k:sorted(v) for k,v in selected.items()}, "files":fingerprint(stage)})
                # Troca apenas diretórios criados pelo instalador e conferidos acima.
                old = Path(tmp) / "previous"
                dest.rename(old)
                try:
                    stage.rename(dest)
                except BaseException:
                    old.rename(dest)
                    raise
            else:
                stage.rename(dest)
        if not registered:
            command("marketplace","add",str(dest))
        for k in sorted(rerun):
            pid = f"{k}@{m}"
            result = command("add",pid)
            check(result.get("pluginId")==pid, f"Resposta inesperada para {pid}.")
            folder = HOME / "plugins/cache" / m / k / result["version"] / "skills"
            actual = {i.parent.name for i in folder.glob("*/SKILL.md")}
            check(actual == selected[k], f"Cache divergente em {pid}. Tente novamente com --update.")
            check(cache_complete(m, k, dest / "plugins" / k), f"Arquivos ausentes no cache de {pid}.")
            if k == "video":
                disable_replaced_video_plugins(actual)
            print(f"OK {pid} · {len(actual)}")
    print("Concluído. Abra uma nova conversa para carregar as skills.")


def parser():
    p = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    p.add_argument("--all", action="store_true", help="Todos os pacotes e skills")
    p.add_argument("--area", action="append", default=[], help="Área completa")
    p.add_argument("--package", action="append", default=[], help="Pacote inteiro")
    p.add_argument("--skill", action="append", default=[], help="Skill individual no pacote original")
    p.add_argument("--list", action="store_true", help="Listar IDs disponíveis")
    p.add_argument("--dry-run", action="store_true", help="Ver o plano sem gravar")
    p.add_argument("--update", action="store_true", help="Reaplicar a seleção no Codex")
    return p


def parse_selection(p):
    args = p.parse_args()
    if not (args.list or args.all or args.area or args.package or args.skill):
        p.error("Selecione --list, --all, --area, --package ou --skill.")
    return args


def main():
    args = parse_selection(parser())
    try:
        install(args)
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        sys.exit(f"Erro: {error}")


if __name__ == "__main__":
    main()
