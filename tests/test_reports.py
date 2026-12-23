import unittest
import json
from grain import ROOT,WEB
from grain.audit import audit
from grain.paired import paired


class Reports(unittest.TestCase):
    def test_audit(self):
        report=json.loads((ROOT/'docs/review.json').read_text())
        rows=json.loads((WEB/'samples.json').read_text())
        self.assertEqual(audit(rows),report)
        self.assertEqual(len({r['id'] for r in rows}),2709)
        self.assertEqual(len({tuple(r['raw']) for r in rows}),2709)

    def test_paired(self):
        reference=json.loads((ROOT/'tests/reference.json').read_text())
        result=paired(reference)
        self.assertEqual(result,json.loads((ROOT/'docs/paired.json').read_text()))
        self.assertEqual(sum(result[k] for k in ('shape_only','size_only','tied')),len(reference))
