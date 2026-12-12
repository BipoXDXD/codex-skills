#!/usr/bin/env python3
"""Exporta as skills para outros clientes, sem tocar na configuração do Codex."""
import argparse
from contextlib import ExitStack
from pathlib import Path
import re
import shutil
import sys
import tempfile
from zipfile import ZipFile, ZIP_DEFLATED

import install


OWNER = {"name": "BipoXDXD"}
CONTINUATION = "CONTINUATION.md"
READ_MORE = ("\n\nRead the remaining instructions in [CONTINUATION.md](./CONTINUATION.md) "
             "before applying this skill.\n")


def adapt_antigravity(skills):
    """O loader limita o corpo a 24.000 bytes. Separe em uma seção fora de blocos de código."""
    for path in skills.glob("*/SKILL.md"):
        text = path.read_text(encoding="utf-8")
        header = re.match(r"\A---\n.*?\n---\n", text, re.S)
        install.check(header, f"Cabeçalho inválido em {path}")
        body = text[header.end():]
        if len(body.encode()) <= 24000:
            continue
        limit = 24000 - len(READ_MORE.encode())
        fence = None
        pos = cut = 0
        for line in body.splitlines(keepends=True):
            if pos > limit:
                break
            if fence:
                if re.fullmatch(fence, line.strip()):
                    fence = None
            elif match := re.match(r"^ {0,3}(`{3,}|~{3,})", line):
                fence = match[1][0] + "{%d,}" % len(match[1])
            elif line.startswith("## "):
                cut = pos
            pos += len(line.encode())
        install.check(cut, f"Sem divisão segura para {path}")
        data = body.encode()
        with path.with_name(CONTINUATION).open("xb") as rest:
            rest.write(data[cut:])
        path.write_bytes(header[0].encode() + data[:cut] + READ_MORE.encode())


def assemble(args, out):
    markets, packs, skills = install.catalog()
    aliases = install.read(install.ROOT.parent / "docs/legacy.json")
    wanted = install.select_packages(args, markets, packs, skills, aliases)
    install.check(wanted, "Escolha --all, --area, --package ou --skill.")
    entries = []
    with tempfile.TemporaryDirectory() as tmp:
        for area, selection in wanted.items():
            stage = Path(tmp) / area
            install.compose(stage, markets[area], selection, packs)
            for package in sorted(selection):
                src = stage / "plugins" / package
                meta = install.read(src / ".codex-plugin/plugin.json")
                manifest = {k: meta[k] for k in ("name", "version", "description")}
                base = Path(tmp) if args.target == "claude-desktop" else out
                dest = out if args.target == "cursor" else base / "plugins" / package
                shutil.copytree(src / "skills", dest / "skills", dirs_exist_ok=True)
                if (src / "support").is_dir():
                    shutil.copytree(src / "support", dest / "support")
                if (src / "licenses").is_dir():
                    licenses = dest / "licenses"
                    if args.target == "cursor":
                        licenses = licenses / package
                    shutil.copytree(src / "licenses", licenses)
                if args.target == "cursor":
                    continue
                shutil.copytree(src / "assets", dest / "assets")
                if args.target == "antigravity":
                    adapt_antigravity(dest / "skills")
                    ui = meta["interface"]
                    install.save(dest / "plugin.json", {
                        **manifest, "displayName": ui["displayName"],
                        "suggestedPrompts": ui.get("defaultPrompt", []),
                    })
                else:
                    manifest["author"] = OWNER
                    install.save(dest / ".claude-plugin/plugin.json", manifest)
                    if args.target == "claude-code":
                        entries.append({**manifest, "source": "./plugins/" + package})
                    else:
                        with ZipFile(out / (package + ".zip"), "x", ZIP_DEFLATED, strict_timestamps=False) as archive:
                            for file in sorted(dest.rglob("*")):
                                if file.is_file():
                                    archive.write(file, file.relative_to(dest).as_posix())
    if args.target == "claude-code":
        install.save(out / ".claude-plugin/marketplace.json", {
            "name": "bipo-skills", "owner": OWNER, "plugins": entries,
            "metadata": {"description": "Skills de desenvolvimento, SQL, design, jogos, vídeo e produtividade."},
        })
    return sum(len(ids) for group in wanted.values() for ids in group.values())


def export(args):
    dest = args.dest.expanduser().absolute()
    install.check(not dest.is_symlink(), f"Destino é um link simbólico {dest}")
    install.check(not dest.resolve().is_relative_to(install.ROOT), "Escolha uma pasta fora de marketplaces.")
    if args.target != "cursor":
        install.check(not dest.exists(), f"Escolha uma pasta nova. Já existe {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
        start = Path(tmp) / "export"
        start.mkdir()
        count = assemble(args, start)
        if args.target != "cursor" or not dest.exists():
            install.check(not dest.exists() and not dest.is_symlink(), f"Destino ocupado {dest}")
            start.rename(dest)
        else:
            # O Cursor pode já ter configurações e outras skills. Confira todos os
            # destinos antes de mover qualquer item. Nunca siga links existentes.
            moves = []
            for folder in ("skills", "licenses", "support"):
                if not (start / folder).exists():
                    continue
                parent = dest / folder
                install.check(not parent.is_symlink() and (not parent.exists() or parent.is_dir()),
                              f"Diretório incompatível {parent}")
                for item in sorted((start / folder).iterdir()):
                    new = parent / item.name
                    install.check(not new.exists() and not new.is_symlink(), f"Já existe {new}")
                    moves.append((item, new))
            with ExitStack() as rollback:
                for item, new in moves:
                    if not new.parent.exists():
                        new.parent.mkdir()
                        rollback.callback(new.parent.rmdir)
                    install.check(not new.parent.is_symlink() and not new.exists() and not new.is_symlink(),
                                  f"Destino alterado durante a exportação {new}")
                    item.rename(new)
                    rollback.callback(new.rename, item)
                rollback.pop_all()
    print(f"{args.target} · {count} skills · {dest}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--target", required=True, choices=["claude-desktop", "claude-code", "antigravity", "cursor"])
    p.add_argument("--dest", required=True, type=Path, help="Pasta de saída ou diretório .cursor")
    p.add_argument("--all", action="store_true", help="Todos os pacotes")
    p.add_argument("--area", action="append", default=[])
    p.add_argument("--package", action="append", default=[])
    p.add_argument("--skill", action="append", default=[])
    try:
        export(p.parse_args())
    except (ValueError, OSError, KeyError) as err:
        sys.exit(f"Erro ao exportar. {err}")


if __name__ == "__main__":
    main()
