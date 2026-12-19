import json
from itertools import product
from pathlib import Path
import subprocess
import sys
import unittest

import lab


ROOT = Path(__file__).resolve().parent


def example(name):
    return (ROOT / 'examples' / (name + '.logic')).read_text(encoding='utf-8')


def rows(text, policy='support'):
    return [m['values'] for m in lab.solve(lab.parse(text), policy)['models']]


class Examples(unittest.TestCase):
    def test_observer(self):
        for policy in lab.POLICIES:
            self.assertEqual(rows(example('observer'), policy), [dict(A='P', B='T', C='T', D='P', E='T', Absent='N', Check='T')])

    def test_multiple_not_null(self):
        self.assertCountEqual(rows(example('multiple')), [dict(A='T', B='T', C='F'), dict(A='F', B='F', C='F')])

    def test_mutual(self):
        self.assertCountEqual(rows(example('mutual')), [dict(A='P', B='F', SeeA='T', SeeB='F'), dict(A='F', B='P', SeeA='F', SeeB='T')])

    def test_symmetric_triangle(self):
        for policy in lab.POLICIES:
            actual = {r['A'] + r['B'] + r['C'] for r in rows(example('triangle'), policy)}
            self.assertEqual(actual, {'PPP'} if policy in ('block', 'context') else {'PFT', 'TPF', 'FTP'})

    def test_context_no_suspension(self):
        program = lab.parse(example('observer'))
        model, = lab.solve(program, 'context')['models']
        self.assertTrue(all(not step['suspended'] for step in model['steps']))
        for step in model['steps']:
            for name in step['group']:
                self.assertEqual(lab.contextual(program[name], model['values'], step['group']), model['values'][name])

    def test_context_excluded_middle(self):
        self.assertEqual(rows(example('mixed'), 'context'), [dict(A='P', B='T')])
        self.assertEqual(rows(example('rewritten'), 'context'), [dict(A='P', B='P')])

    def test_mixed(self):
        self.assertEqual(rows(example('mixed')), [dict(A='P', B='T')])
        self.assertEqual(rows(example('mixed'), 'block'), [dict(A='P', B='P')])
        self.assertEqual(len(rows(example('mixed'), 'local')), 2)

    def test_rewrite(self):
        self.assertNotEqual(rows(example('mixed'), 'prune'), rows(example('rewritten'), 'prune'))
        self.assertEqual(rows(example('mixed')), rows(example('rewritten')))

    def test_local_not_global(self):
        self.assertCountEqual(rows(example('downstream')), [dict(A='T', B='T'), dict(A='F', B='P')])

    def test_precedence(self):
        self.assertEqual(rows('A := NOT FALSE OR TRUE AND FALSE\nB := NOT (TRUE OR FALSE)'), [dict(A='T', B='F')])

    def test_p_sensitive_arguments(self):
        tree = lab.parse_expr('IS_TRUE(A) OR IS_FALSE(A)')
        self.assertEqual(lab.refs(lab.essential(tree, lambda: None)), {'A'})
        self.assertEqual(rows('A := IS_FALSE(A)\nB := IS_TRUE(A) OR IS_FALSE(A)'), [dict(A='P', B='F')])

    def test_self_paradox_probe(self):
        self.assertEqual(rows('A := IS_PARADOX(A)\nB := NOT IS_PARADOX(B)'), [dict(A='F', B='T')])

    def test_invalid(self):
        for text in ['', 'A := IS_TRUE(X)', 'A := TRUE\nA := TRUE', 'A := NULL OR TRUE', 'B := (TRUE', 'A := IS_TRUE(TRUE)', 'A := TRUE xx', 'A := __import__(x)']:
            with self.subTest(text=text), self.assertRaises(lab.LabError):
                lab.parse(text)

    def test_no_silent_truncation(self):
        for kwargs in [dict(budget=2), dict(limit=1)]:
            with self.assertRaises(lab.LabError):
                lab.solve(lab.parse(example('multiple')), **kwargs)

    def test_cli(self):
        cmd = [sys.executable, '-I', str(ROOT / 'lab.py'), '-', '--json', '--policy', 'all']
        result = subprocess.run(cmd, input=example('observer'), text=True, capture_output=True, check=True)
        self.assertEqual(len(json.loads(result.stdout)), len(lab.POLICIES))
        err = subprocess.run(cmd + ['--budget', '1'], input=example('observer'), text=True, capture_output=True)
        self.assertNotEqual(err.returncode, 0)
        self.assertEqual(err.stdout, '')


class Exhaustive(unittest.TestCase):
    def test_two_cards_all_boolean_tables(self):
        # A,B are observed only through IS_TRUE. Encode each truth table as DNF.
        def formula(mask):
            terms = []
            for i in range(4):
                if mask & (1 << i):
                    terms.append('(' + (' ' if i & 2 else 'NOT ') + 'IS_TRUE(A) AND ' + (' ' if i & 1 else 'NOT ') + 'IS_TRUE(B))')
            return ' OR '.join(terms) or 'FALSE'

        for left, right in product(range(16), repeat=2):
            text = f'A := {formula(left)}\nB := {formula(right)}'
            actual = rows(text)
            self.assertTrue(actual)
            bare = {(r['A'], r['B']) for r in actual}
            self.assertEqual(len(bare), len(actual))
            classic = set()
            for i in range(4):
                if bool(left & (1 << i)) == bool(i & 2) and bool(right & (1 << i)) == bool(i & 1):
                    classic.add(('T' if i & 2 else 'F', 'T' if i & 1 else 'F'))
            self.assertEqual({pair for pair in bare if 'P' not in pair}, classic)
            for a, b in bare:
                index = 2 * (a == 'T') + (b == 'T')
                for val, mask in [(a, left), (b, right)]:
                    if val != 'P':
                        self.assertEqual(val == 'T', bool(mask & (1 << index)))
            observed = rows(text + '\nZ := IS_PARADOX(A)')
            self.assertEqual({(r['A'], r['B']) for r in observed}, bare)
            self.assertTrue(all((r['A'] == 'P') == (r['Z'] == 'T') for r in observed))


if __name__ == '__main__':
    unittest.main()
