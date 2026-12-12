"""Catálogo de complementos. Exporta arquivos sem configurar clientes ou executar os plugins."""
import os
from pathlib import Path
import re
import shutil
import tempfile

import install


ROOT = Path(__file__).resolve().parent / "complementos"
NAME = re.compile(r"""(?m)^name:[ \t]*["']?([a-z0-9-]+)["']?[ \t]*$""")


def catalog():
    groups, ids = {}, {}
    for source in sorted(ROOT.glob("*/origem.json")):
        folder = source.parent
        key = folder.name
        install.check(install.KEY.fullmatch(key) and folder.resolve() == folder, f"Grupo inválido em {folder}")
        entries = {}
        for path in sorted(folder.rglob("SKILL.md")):
            parts = path.read_text(encoding="utf-8").split("---", 2)
            name = NAME.search(parts[1]) if len(parts) == 3 and not parts[0].strip() else None
            install.check(name, f"Cabeçalho inválido em {path}")
            skill = name[1]
            install.check(skill not in ids, f"ID de complemento repetido em {path}")
            entries[skill] = path.relative_to(folder)
            ids[skill] = key
        install.check(entries, f"Fonte vazia em {folder}")
        groups[key] = (install.read(source), entries)
    install.check(groups, "Nenhuma fonte de complementos disponível.")
    return groups, ids


def copy_group(key, entries, selected, out):
    src = ROOT / key
    install.check(not any(p.is_symlink() for p in src.rglob("*")), f"Link inesperado em {key}")
    shutil.copytree(src, out, ignore=shutil.ignore_patterns(".DS_Store", "__pycache__", "*.pyc"))
    # Preserve a árvore de recursos e as licenças sem ativar as skills não selecionadas.
    guides = set()
    for name in entries.keys() - selected:
        path = out / entries[name]
        guide = path.with_name("GUIDE.md")
        install.check(not guide.exists(), f"Já existe {guide}")
        path.rename(guide)
        guides.add(path)
    if guides:
        for page in out.rglob("*.md"):
            text = page.read_text(encoding="utf-8")
            def fix(match):
                location = Path(os.path.normpath(page.parent / match[1]))
                if location in guides:
                    return "](" + match[1][:-len("SKILL.md")] + "GUIDE.md"
                return match[0]
            updated = re.sub(r"\]\(([^\s():#]*SKILL[.]md)(?=[)#])", fix, text)
            if updated != text:
                page.write_text(updated, encoding="utf-8")
    active = {p.relative_to(out) for p in out.rglob("SKILL.md")}
    install.check(active == {entries[s] for s in selected}, f"Seleção divergente em {key}")


def export(args):
    install.check(not (args.target or args.area or args.update),
                  "Use --extras com --list, --all, --package ou --skill. A exportação não altera perfis.")
    groups, ids = catalog()
    if args.list:
        for key, (meta, entries) in groups.items():
            print(f"{meta['name']} [{key}] · {len(entries)}")
            for skill in sorted(entries):
                print(f"  {skill}")
        return
    wanted = {}
    for key in (groups if args.all else args.package):
        install.check(key in groups, f"Grupo desconhecido: {key}")
        wanted[key] = set(groups[key][1])
    for name in args.skill:
        install.check(name in ids, f"Skill complementar desconhecida: {name}")
        wanted.setdefault(ids[name], set()).add(name)
    install.check(wanted, "Selecione --all, --package ou --skill.")
    for key, selected in wanted.items():
        print(f"{key} · {len(selected)} skill(s)")
    if args.dry_run:
        return
    install.check(args.dest, "Indique uma pasta nova com --dest.")
    dest = args.dest.expanduser().absolute()
    install.check(not dest.exists() and not dest.is_symlink(), f"Destino ocupado: {dest}")
    install.check(not any(dest.resolve().is_relative_to(p) for p in (ROOT, install.ROOT)),
                  "Escolha uma pasta fora das árvores de origem.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        stage = Path(tmp) / "export"
        for key, selected in wanted.items():
            copy_group(key, groups[key][1], selected, stage / key)
        install.check(not dest.exists() and not dest.is_symlink(), f"Destino ocupado: {dest}")
        stage.rename(dest)
    print(f"Arquivos exportados em {dest}. Os perfis dos aplicativos foram preservados.")
