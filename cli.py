"""Instale um pacote, uma skill ou o catálogo completo. O cliente padrão é o Codex."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import exportar
import extras
import install


def plugin(client, *args, listing=False):
    command = [client, "plugin", *map(str, args)]
    if listing:
        output = subprocess.check_output([*command, "--json"], text=True)
        result = json.loads(output)
        install.check(isinstance(result, list), f"Resposta inesperada de {client} plugin list.")
        return result
    subprocess.run(command, check=True)


def antigravity(root):
    plugins = sorted((root / "plugins").iterdir())
    existing = plugin("agy", "list", listing=True)
    pending = []
    for path in plugins:
        plugin("agy", "validate", path, "--strict")
        names = {p.parent.name for p in path.glob("skills/*/SKILL.md")}
        for item in existing:
            overlap = names.intersection(item.get("skills") or [])
            if item["name"] == path.name:
                current = Path(item["path"])
                install.check(item.get("enabled") and current.is_dir() and
                              install.fingerprint(current) == install.fingerprint(path),
                              f"{path.name} já existe no Antigravity. Use --dest para comparar as versões.")
                print(f"{path.name} já instalado.")
                break
            install.check(not overlap, f"Skills já presentes em {item['name']}: {', '.join(sorted(overlap))}")
        else:
            pending.append(path)
    for path in pending:
        plugin("agy", "install", path)


def claude_code(root):
    # A CLI do Claude mantém a origem registrada. Ela precisa sobreviver ao cache do npx.
    home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude").expanduser().absolute()
    dest = home / "bipo-skills"
    plugin("claude", "validate", root, "--strict")
    markets = plugin("claude", "marketplace", "list", listing=True)
    registered = next((m for m in markets if m["name"] == "bipo-skills"), None)
    if registered:
        install.check(registered.get("path") == str(dest) and dest.is_dir(),
                      "O marketplace bipo-skills já tem outra origem. Use --dest para exportar.")
    install.check(not dest.is_symlink(), f"Destino inesperado em {dest}")
    if dest.exists():
        install.check(install.fingerprint(dest) == install.fingerprint(root),
                      f"Já há outra seleção em {dest}. Use --dest para exportar e comparar.")
    else:
        dest.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=dest.parent) as tmp:
            staged = Path(tmp) / "marketplace"
            shutil.copytree(root, staged)
            staged.rename(dest)
    if not registered:
        plugin("claude", "marketplace", "add", dest)
    existing = {item["id"]: item for item in plugin("claude", "list", listing=True)}
    for package in sorted((dest / "plugins").iterdir()):
        pid = package.name + "@bipo-skills"
        if pid in existing:
            install.check(existing[pid]["enabled"], f"{pid} está desativado no Claude Code.")
            print(f"{pid} já instalado.")
        else:
            plugin("claude", "install", pid)


def main():
    parser = install.parser()
    parser.prog = "npx github:BipoXDXD/codex-skills#main"
    parser.description = __doc__
    parser.add_argument("--extras", action="store_true",
                        help="Consultar ou exportar os complementos para uma pasta nova com --dest")
    parser.add_argument("--target",
                        choices=["codex", "antigravity", "claude-code", "claude-desktop", "cursor"],
                        help="O Claude Desktop recebe ZIPs para importação manual.")
    parser.add_argument("--dest", type=Path,
                        help="Exportar em vez de instalar. No Cursor, indica a pasta .cursor.")
    if len(sys.argv) == 1:
        parser.print_help()
        return
    args = install.parse_selection(parser)
    if args.extras:
        return extras.export(args)
    args.target = args.target or "codex"
    if args.target == "codex" or args.list:
        install.check(not args.dest, "--dest requer um cliente de exportação, sem --list.")
        return install.install(args)
    install.check(not args.update, "--update é exclusivo do Codex. Use --dest para gerar outra versão.")
    if args.dry_run:
        wanted = install.select_packages(args, *install.catalog(), install.read(install.ROOT.parent / "docs/legacy.json"))
        for group in wanted.values():
            for package, names in group.items():
                print(f"{args.target} · {package} · {len(names)} skill(s)")
        return
    if args.target == "cursor" and not args.dest:
        args.dest = Path.home() / ".cursor"
    if args.target == "claude-desktop" and not args.dest:
        args.dest = Path("dist/desktop")
    if args.dest:
        exportar.export(args)
        if args.target == "claude-desktop":
            print("Importe os ZIPs em Plugins no Claude Desktop.")
        return
    client = "agy" if args.target == "antigravity" else "claude"
    install.check(shutil.which(client), f"Instale a CLI {client} ou use --dest para apenas exportar.")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / args.target
        root.mkdir()
        exportar.assemble(args, root)
        if args.target == "antigravity":
            antigravity(root)
        else:
            claude_code(root)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as err:
        sys.exit(f"Erro ao instalar. {err}")
