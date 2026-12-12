#!/usr/bin/env node
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const entry = fileURLToPath(new URL('../cli.py', import.meta.url));
const interpreters = process.platform === 'win32'
  ? [['py', '-3'], ['python3'], ['python']]
  : [['python3'], ['python']];

for (const [python, ...flags] of interpreters) {
  const probe = spawnSync(python, [...flags, '-I', '-B', '-c',
    'import sys; sys.exit(sys.version_info < (3, 11))'], { stdio: 'ignore' });
  if (probe.status !== 0) continue;
  const run = spawnSync(python, [...flags, '-E', '-s', '-B', entry, ...process.argv.slice(2)],
    { stdio: 'inherit' });
  if (run.error) console.error(run.error.message);
  process.exit(run.status ?? 1);
}

console.error('Instale Python 3.11 ou superior e deixe o executável no PATH.');
process.exitCode = 1;
