import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import run

class Tests(unittest.TestCase):
    def test_valid_0(self):
        self.assertEqual(run({'columns': 2, 'rows': [['a', 'b'], ['c', ' '], ['d']]}), {'rows': 3, 'ragged_rows': [3], 'blank_cells': 1, 'rectangular': False})
    def test_valid_1(self):
        self.assertEqual(run({'columns': 1, 'rows': []}), {'rows': 0, 'ragged_rows': [], 'blank_cells': 0, 'rectangular': True})
    def test_valid_2(self):
        self.assertEqual(run({'columns': 2, 'rows': [['', ' ']]}), {'rows': 1, 'ragged_rows': [], 'blank_cells': 2, 'rectangular': True})
    def test_invalid_0(self):
        with self.assertRaises(ValueError): run({'columns': 0, 'rows': []})
    def test_invalid_1(self):
        with self.assertRaises(ValueError): run({'columns': True, 'rows': []})
    def test_invalid_2(self):
        with self.assertRaises(ValueError): run({'columns': 1, 'rows': [[1]]})
    def test_bad_schema(self):
        with self.assertRaises(ValueError): run({})
    def test_cli(self):
        p=subprocess.run([sys.executable,'-B','main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(p.returncode,0,p.stderr)
        self.assertEqual(json.loads(p.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_invalid(self):
        with tempfile.TemporaryDirectory() as t:
            path=Path(t)/'bad.json'; path.write_text('{bad')
            p=subprocess.run([sys.executable,'-B','main.py',str(path)],capture_output=True,text=True)
            self.assertEqual(p.returncode,2)
