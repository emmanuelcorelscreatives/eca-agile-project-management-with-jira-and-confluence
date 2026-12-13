import copy
import unittest

from check_capstone import HERE, Pack


class InMemoryPack(Pack):
    def __init__(self):
        super().__init__(HERE)
        self.changed = {}

    def read(self, file):
        if file not in self.changed:
            self.changed[file] = super().read(file)
        return copy.deepcopy(self.changed[file])


class CapstoneTests(unittest.TestCase):
    def setUp(self):
        self.p = InMemoryPack()
        self.t = self.p.read('traces.json')
        self.p.changed['traces.json'] = self.t

    def test_trace_both(self):
        result = self.p.traces()
        self.assertEqual([x['review'] for x in result['traces']], ['accepted', 'incomplete'])
        self.assertFalse(result['independent_handover_tested'])

    def test_wrong_but_existing_link_then_restore(self):
        self.t[0]['item']['ref'] = '../backlog.json#/1'
        with self.assertRaisesRegex(ValueError, 'wrong work item'):
            self.p.traces()
        self.t[0]['item']['ref'] = '../backlog.json#/0'
        self.p.traces()

    def test_wrong_case(self):
        self.t[0]['case'] = 'BKG'
        with self.assertRaisesRegex(ValueError, 'wrong trace case'):
            self.p.traces()

    def test_broken_reverse(self):
        self.p.read('backlinks.json')
        self.p.changed['backlinks.json']['LIB-1'] = 'traces.json#/1'
        with self.assertRaisesRegex(ValueError, 'broken reverse trace'):
            self.p.traces()

    def test_quote(self):
        self.t[0]['outcome']['quote'] = 'Achieved 20 percent reduction'
        with self.assertRaisesRegex(ValueError, 'altered charter outcome'):
            self.p.traces()

    def test_wrong_criterion(self):
        self.t[0]['criterion']['ref'] = '../backlog.json#/0/criteria/1'
        with self.assertRaisesRegex(ValueError, 'criterion mismatch'):
            self.p.traces()

    def test_wrong_observation(self):
        self.t[0]['observation']['ref'] = '../evidence.json#/2'
        with self.assertRaisesRegex(ValueError, 'unsupported observation'):
            self.p.traces()

    def test_missing_gap(self):
        self.t[1]['observation_gap'] = None
        with self.assertRaisesRegex(ValueError, 'observation gap'):
            self.p.traces()

    def test_wrong_final_event(self):
        self.t[1]['status_event']['ref'] = '../events.json#/6'
        with self.assertRaisesRegex(ValueError, 'wrong final sprint event'):
            self.p.traces()

    def test_report_not_live(self):
        self.t[0]['live_report_section'] = 'Completed work items'
        with self.assertRaisesRegex(ValueError, 'unsupported live sprint placement'):
            self.p.traces()

    def test_review_not_inferred(self):
        self.t[1]['review']['decision'] = 'accepted'
        with self.assertRaisesRegex(ValueError, 'review decision mismatch'):
            self.p.traces()

    def test_no_arbitrary_file(self):
        with self.assertRaisesRegex(ValueError, 'outside fixture allowlist'):
            self.p.read('../../source.json')

    def test_audit_negative_then_repair(self):
        with self.assertRaisesRegex(ValueError, 'wrong column'):
            self.p.audit('audit-bad')
        self.p.changed['audit-bad.json']['columns']['In review'] = 'In review'
        self.assertEqual(self.p.audit('audit-bad')['roles'], 'NOT TESTED')

    def test_no_permission_pass(self):
        self.p.read('audit-good.json')
        self.p.changed['audit-good.json']['permission_check'] = 'PASS'
        with self.assertRaisesRegex(ValueError, 'unsupported permission check'):
            self.p.audit('audit-good')

    def test_guide_failure_then_two_repeat_branches(self):
        with self.assertRaisesRegex(ValueError, 'skips recorded review'):
            self.p.rehearse('guide-bad', 'run-accepted')
        self.p.changed['guide-bad.json'] = self.p.read('guide-good.json')
        for fixture, state in [('run-accepted', 'Done'), ('run-not-accepted', 'In review')]:
            result = self.p.rehearse('guide-bad', fixture)
            self.assertEqual(result['requested_state'], state)
            self.assertFalse(result['history_changed'])

    def test_no_acceptance_without_complete_evidence(self):
        self.p.read('run-accepted.json')
        self.p.changed['run-accepted.json']['evidence_refs'].pop()
        with self.assertRaisesRegex(ValueError, 'acceptance not supported'):
            self.p.rehearse('guide-good', 'run-accepted')

    def test_unaccepted_stays_open(self):
        self.p.read('run-not-accepted.json')
        self.p.changed['run-not-accepted.json']['requested_state'] = 'Done'
        with self.assertRaisesRegex(ValueError, 'must stay out of Done'):
            self.p.rehearse('guide-good', 'run-not-accepted')

    def test_no_fake_peer(self):
        self.p.read('run-accepted.json')
        self.p.changed['run-accepted.json']['independent_person_executed'] = True
        with self.assertRaisesRegex(ValueError, 'unsupported execution claim'):
            self.p.rehearse('guide-good', 'run-accepted')
