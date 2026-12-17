"""Copy LinkForge skills into an existing project without replacing files."""
import argparse
from pathlib import Path
import shutil

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('project', type=Path)
parser.add_argument('--legacy', action='store_true', help='use .agent/skills')
args = parser.parse_args()
project = args.project.resolve()
if not project.is_dir():
    parser.error('Select an existing project directory')
dest = project / ('.agent' if args.legacy else '.agents') / 'skills'
if dest.parent.is_symlink() or dest.is_symlink():
    parser.error('Choose a project with a local skills directory')
sources = sorted((Path(__file__).resolve().parent / '.agents/skills').glob('linkforge-*'))
if not sources:
    parser.error('Missing bundled skills')
for source in sources:
    target = dest / source.name
    if target.exists() or target.is_symlink():
        parser.error(f'Already installed or conflicting path: {target}')
for source in sources:
    shutil.copytree(source, dest / source.name, ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
print(f'Installed {len(sources)} skills in {dest}. Add /.linkforge/ to your project .gitignore before saving personal files.')
