import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / '.agents/skills'
sys.path[:0] = [str(SKILLS / ('linkforge-' + name)) for name in ('metrics', 'review')]
from metrics import summarize
from review import review

HEADER = 'post,impressions,reactions,comments,reposts\n'


class Tests(unittest.TestCase):
    def test_layout(self):
        files = list(SKILLS.glob('*/SKILL.md'))
        self.assertEqual(len(files), 15)
        for f in files:
            s = f.read_text(encoding='utf-8')
            self.assertTrue(s.startswith(f'---\nname: {f.parent.name}\ndescription: '))
            self.assertNotIn('.claude', s)
        for f in SKILLS.glob('*/*.json'):
            json.loads(f.read_text(encoding='utf-8'))

    def test_weighted(self):
        with (ROOT / 'templates/posts.csv').open() as stream:
            self.assertEqual(summarize(stream)['weighted_percent'], 3.33)

    def test_zero(self):
        self.assertIsNone(summarize(io.StringIO(HEADER+'a,0,0,0,0'))['weighted_percent'])

    def test_invalid(self):
        for body in ['', 'a,0,1,0,0', 'a,-1,0,0,0', 'a,1,,0,0', 'a,1,1,0,0\na,2,0,0,0']:
            with self.assertRaises(ValueError):
                summarize(io.StringIO(HEADER+body))

    def test_review(self):
        self.assertEqual(review('हैलो दुनिया')['flags'], [])
        self.assertEqual(review('Kal demo hai')['flags'], [])
        result = review('test@example.org {{name}} +91 12345 67890')
        self.assertEqual(set(result['flags']), {'email','placeholder','possible_phone','verify_number'})
        self.assertNotIn('example', str(result))
        self.assertIn('over_3000', review('a'*3001)['flags'])

    def test_install(self):
        for option, folder in [([], '.agents'), (['--legacy'], '.agent')]:
            with tempfile.TemporaryDirectory() as tmp:
                cmd = [sys.executable, str(ROOT/'install.py'), tmp, *option]
                subprocess.run(cmd, check=True, capture_output=True)
                files = list((Path(tmp)/folder).glob('skills/*/SKILL.md'))
                self.assertEqual(len(files), 15)
                files[0].write_text('custom')
                self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
                self.assertEqual(files[0].read_text(), 'custom')

    def test_editors(self):
        def run_tool(name, *args):
            return subprocess.run([sys.executable, str(SKILLS/'linkforge-human'/name), '-', *args],
                                  input='We leverage new tools.', text=True,
                                  capture_output=True, check=True).stdout
        self.assertIn('use', run_tool('humanize.py'))
        self.assertEqual(json.loads(run_tool('detect.py', '--json'))['verdict'], 'FLAGGED')

    def test_check_missing_asset(self):
        with tempfile.TemporaryDirectory() as tmp:
            cmd = [sys.executable, str(ROOT/'install.py'), tmp]
            check = cmd + ['--check']
            self.assertNotEqual(subprocess.run(check, capture_output=True).returncode, 0)
            self.assertFalse(list(Path(tmp).iterdir()))
            subprocess.run(cmd, check=True, capture_output=True)
            subprocess.run(check, check=True, capture_output=True)
            (Path(tmp)/'.agents/skills/linkforge-post/hooks.json').unlink()
            self.assertNotEqual(subprocess.run(check, capture_output=True).returncode, 0)

    def test_conflict_prevents_partial_install(self):
        with tempfile.TemporaryDirectory() as tmp:
            dest = Path(tmp)/'.agents/skills'
            conflict = dest/'linkforge-review'
            conflict.mkdir(parents=True)
            result = subprocess.run([sys.executable, str(ROOT/'install.py'), tmp], capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(list(dest.iterdir()), [conflict])
