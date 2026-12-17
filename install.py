"""Install or verify LinkForge without overwriting existing skills."""
import argparse
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
SKILLS = 'audit carousel comment dm human inbox launch localize metrics plan post profile reply repurpose review'.split()
ASSETS = ('human/detect.py', 'human/humanize.py', 'human/slop.json',
          'metrics/metrics.py', 'review/review.py', 'post/hooks.json', 'profile/rubric.json')


def validate(root):
    for name in SKILLS:
        folder = root / ('linkforge-' + name)
        skill = folder / 'SKILL.md'
        if folder.is_symlink() or skill.is_symlink() or not skill.is_file():
            raise ValueError(f'Missing or linked skill: {skill}')
        header = skill.read_text(encoding='utf-8').split('---', 2)
        if len(header) != 3 or not header[1].startswith(f'\nname: {folder.name}\ndescription: '):
            raise ValueError(f'Invalid skill header: {skill}')
    for asset in ASSETS:
        path = root / ('linkforge-' + asset)
        if path.is_symlink() or not path.is_file():
            raise ValueError(f'Missing or linked resource: {path}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--legacy', action='store_true', help='use .agent/skills')
    parser.add_argument('--check', action='store_true', help='verify skill layout without writing')
    args = parser.parse_args()
    project = args.project.resolve()
    if not project.is_dir():
        parser.error('Select an existing project directory')
    dest = project / ('.agent' if args.legacy else '.agents') / 'skills'
    if dest.parent.is_symlink() or dest.is_symlink():
        parser.error('Choose a project with a local skills directory')
    try:
        if args.check:
            validate(dest)
            print(f'Checked {len(SKILLS)} skills in {dest}.')
            return
        source = ROOT / '.agents/skills'
        validate(source)
        folders = ['linkforge-' + name for name in SKILLS]
        for name in folders:
            target = dest / name
            if target.exists() or target.is_symlink():
                parser.error(f'Already installed or conflicting path: {target}')
        for name in folders:
            shutil.copytree(source / name, dest / name,
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        validate(dest)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f'Installed {len(SKILLS)} skills in {dest}. Add /.linkforge/ to your project .gitignore before saving personal files.')


if __name__ == '__main__':
    main()
