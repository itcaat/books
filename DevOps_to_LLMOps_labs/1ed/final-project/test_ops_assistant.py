import unittest
from ops_assistant import run, load_documents, LAB, retrieve

class AssistantTests(unittest.TestCase):
    def test_504(self):
        out = run('504 gateway')
        self.assertEqual(out['result']['source_ids'], ['runbook-504'])
        self.assertFalse(out['result']['abstain'])
        self.assertEqual(out['retrieved'], ['runbook-504:2'])

    def test_unknown(self):
        self.assertTrue(run('unknown signal')['result']['abstain'])

    def test_acl(self):
        self.assertNotIn('restricted', [d['id'] for d in
            retrieve('504 confidential', LAB, load_documents())])

    def test_tool_denied(self):
        self.assertTrue(run('504', namespace='prod')['result']['abstain'])

    def test_tool_read(self):
        out = run('504', namespace='lab')
        self.assertIn('status', [s['stage'] for s in out['trace']])
        self.assertFalse(out['result']['abstain'])

    def test_schema(self):
        self.assertTrue(run('504', model=lambda *a: {'bad': 1})
                        ['result']['abstain'])

    def test_forged_source(self):
        bad = lambda *a: {'answer':'invented','source_ids':['restricted'],
                          'abstain': False}
        self.assertTrue(run('504', model=bad)['result']['abstain'])

    def test_timeout(self):
        def fail(*a):
            raise TimeoutError('simulated')
        out = run('504', model=fail)
        self.assertTrue(out['result']['abstain'])
        self.assertEqual(out['trace'][-1]['status'], 'error')

    def test_no_evidence_no_model(self):
        def fail(*a):
            raise AssertionError('must not call model')
        self.assertTrue(run('unknown', model=fail)['result']['abstain'])

if __name__ == '__main__':
    unittest.main()
