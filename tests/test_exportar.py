"""Verifica os quatro destinos adicionais sem instalar nada no perfil real."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from argparse import Namespace
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install
import exportar


class ExportTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)
        _, self.packs, self.skills = install.catalog()

    def generate(self, target, *args, success=True):
        dest = self.tmp / target
        p = subprocess.run([sys.executable, str(ROOT / 'exportar.py'), '--target',
                            target, '--dest', str(dest), *args], cwd=self.tmp,
                           capture_output=True, text=True, timeout=120)
        self.assertEqual(p.returncode == 0, success, p.stderr)
        return dest

    def test_desktop_archives(self):
        root = self.generate('claude-desktop', '--all')
        self.assertEqual({p.name for p in root.iterdir()}, {k+'.zip' for k in self.packs})
        for key, (_, _, names) in self.packs.items():
            with zipfile.ZipFile(root / (key+'.zip')) as z:
                self.assertIsNone(z.testzip())
                self.assertEqual(json.loads(z.read('.claude-plugin/plugin.json'))['name'], key)
                self.assertEqual({n for n in z.namelist() if n.endswith('/SKILL.md')},
                                 {f'skills/{name}/SKILL.md' for name in names})
                self.assertFalse(any(p.startswith('/') or '..' in Path(p).parts for p in z.namelist()))
                if key == 'video':
                    self.assertIn('support/codex_vertex.py', z.namelist())
                    self.assertIn('licenses/Remotion.txt', z.namelist())
                    self.assertIn('support/standalone/hyperframes/references/plugin-installation.md', z.namelist())

    def test_claude_code_partial(self):
        root = self.generate('claude-code', '--skill', 'remotion-best-practices',
                             '--area', 'dados', '--skill', 'postgres-migrations')
        market = install.read(root / '.claude-plugin/marketplace.json')
        self.assertEqual({p['name'] for p in market['plugins']}, {'sql','video'})
        for p in market['plugins']:
            self.assertEqual(install.read(root/p['source']/'.claude-plugin/plugin.json')['name'], p['name'])
        video = root / 'plugins/video/skills'
        self.assertEqual([p.parent.name for p in video.glob('*/SKILL.md')], ['remotion-best-practices'])
        self.assertTrue((video / 'remotion-create/GUIDE.md').is_file())
        self.generate('claude-code', '--all', success=False)
        self.assertEqual(market, install.read(root / '.claude-plugin/marketplace.json'))

    def test_antigravity(self):
        root = self.generate('antigravity', '--package', 'hyperframes', '--package', 'remotion')
        video = root / 'plugins/video'
        self.assertEqual(install.read(video / 'plugin.json')['name'], 'video')
        groups = install.read(ROOT / 'docs/legacy.json')
        self.assertEqual({p.parent.name for p in video.glob('skills/*/SKILL.md')},
                         set(groups['hyperframes'] + groups['remotion']))
        self.assertTrue((video / 'support/standalone/hyperframes').is_dir())

    def test_cursor(self):
        root = self.generate('cursor', '--all')
        self.assertEqual({p.parent.name for p in root.glob('skills/*/SKILL.md')}, set(self.skills))
        self.assertTrue((root / 'support/codex_vertex.py').is_file())
        self.assertTrue((root / 'skills/gemini-omni-flash-api/scripts/video/generate_video.py').is_file())

    def test_antigravity_preserves_long_bodies(self):
        root = self.generate('antigravity', '--all')
        for name, package in self.skills.items():
            rel = Path('skills') / name / 'SKILL.md'
            data = (self.packs[package][1] / rel).read_bytes()
            f = root / 'plugins' / package / rel
            body = f.read_bytes()
            self.assertLessEqual(len(body.split(b'\n---\n', 1)[1]), 24000, name)
            more = f.with_name(exportar.CONTINUATION)
            if more.exists():
                self.assertTrue(body.endswith(exportar.READ_MORE.encode()))
                self.assertTrue(more.read_bytes().startswith(b'## '))
                body = body.removesuffix(exportar.READ_MORE.encode()) + more.read_bytes()
            self.assertEqual(body, data, name)

    def test_cursor_rolls_back_partial_move(self):
        dest = self.tmp / 'cursor'
        dest.mkdir()
        config = dest / 'settings.json'
        config.write_text('{}')
        args = Namespace(dest=dest, target='cursor', all=False, area=[], package=[],
                         skill=['architecture-patterns', 'fastapi'])
        rename = Path.rename
        def interrupt(path, target):
            if target == dest / 'skills/fastapi':
                self.assertTrue((dest / 'skills/architecture-patterns').exists())
                raise OSError('falha simulada')
            return rename(path, target)
        with patch.object(Path, 'rename', interrupt):
            with self.assertRaisesRegex(OSError, 'falha simulada'):
                exportar.export(args)
        self.assertEqual(list(dest.iterdir()), [config])
        self.assertEqual(config.read_text(), '{}')

    def test_cursor_refuses_symlinks(self):
        elsewhere = self.tmp / 'other'
        elsewhere.mkdir()
        dest = self.tmp / 'cursor'
        dest.mkdir()
        (dest / 'skills').symlink_to(elsewhere, target_is_directory=True)
        self.generate('cursor', '--skill', 'fastapi', success=False)
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_cursor_refuses_conflicts_before_copying(self):
        root = self.tmp/'cursor'
        f = root / 'skills/fastapi/SKILL.md'
        f.parent.mkdir(parents=True)
        f.write_text('Personalizada')
        self.generate('cursor', '--skill', 'architecture-patterns', '--skill', 'fastapi', success=False)
        self.assertEqual(f.read_text(), 'Personalizada')
        self.assertFalse((root / 'skills/architecture-patterns').exists())
        self.generate('cursor', '--skill', 'postgres-migrations')
        self.assertTrue((root / 'skills/postgres-migrations/SKILL.md').exists())

    def test_unknown_id(self):
        dest = self.generate('antigravity', '--skill', 'unknown-skill-id', success=False)
        self.assertFalse(dest.exists())
