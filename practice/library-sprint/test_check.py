import copy
import unittest
from pathlib import Path
from check import evaluate, load


class ConsistencyChecks(unittest.TestCase):
    def setUp(self):
        self.data = load(Path(__file__).resolve().parent)

    def reject(self, mutate, message):
        altered = copy.deepcopy(self.data)
        mutate(altered)
        with self.assertRaisesRegex(ValueError, message):
            evaluate(altered)

    def test_exact_metrics(self):
        import json
        expected = json.loads((Path(__file__).resolve().parent/'expected.json').read_text())
        self.assertEqual(evaluate(self.data), expected)

    def test_duplicate_item(self):
        self.reject(lambda d: d['backlog'].append(d['backlog'][0]), 'duplicate item')

    def test_wrong_parent(self):
        self.reject(lambda d: d['backlog'][0].update(parent='ARP-0'), 'wrong epic')

    def test_unit_mixing(self):
        self.reject(lambda d: d['sprint'].update(unit='hours'), 'mixed estimation')

    def test_capacity_math(self):
        self.reject(lambda d: d['sprint']['capacity_hours'].update(available=40), 'capacity arithmetic')

    def test_overbooked_hours(self):
        self.reject(lambda d: d['backlog'][0].update(planned_hours=40), 'hour capacity')

    def test_overbooked_points(self):
        self.reject(lambda d: d['backlog'][0].update(points=20), 'point allowance')

    def test_missing_criterion_evidence(self):
        self.reject(lambda d: d['evidence'].pop(0), 'Done without')

    def test_failed_criterion(self):
        self.reject(lambda d: d['evidence'][0].update(result='fail'), 'Done without')

    def test_late_observation(self):
        self.reject(lambda d: d['evidence'][0].update(day=4), 'Done before evidence')

    def test_mismatched_board(self):
        self.reject(lambda d: d['project']['configuration']['statuses'].remove('In review'), 'board status mismatch')

    def test_unknown_criterion(self):
        self.reject(lambda d: d['evidence'][0].update(criterion='ARP-34'), 'orphan evidence')

    def test_no_live_provenance(self):
        self.reject(lambda d: d['evidence'][0].update(kind='live Jira check'), 'unsupported live')

    def test_illegal_transition(self):
        self.reject(lambda d: d['events'][0].update(to='Done'), 'illegal transition')

    def test_event_sequence(self):
        self.reject(lambda d: d['events'][0].update(sequence=2), 'event sequence')

    def test_out_of_order_day(self):
        self.reject(lambda d: d['events'][-1].update(day=1), 'event day')

    def test_false_acceptance(self):
        self.reject(lambda d: d['review']['accepted'].append('LIB-3'), 'acceptance without')

    def test_false_goal(self):
        self.reject(lambda d: d['review'].update(goal_achieved=True), 'false goal')

    def test_no_release(self):
        self.reject(lambda d: d['review'].update(release_authorized=True), 'cannot authorize')

    def test_missing_followup(self):
        self.reject(lambda d: d['review']['incomplete'].clear(), 'missing incomplete')

    def test_decision_link(self):
        self.reject(lambda d: d['decisions'].pop(), 'decision trace')

    def test_no_invented_business_measurement(self):
        self.reject(lambda d: d['project'].update(pilot_calls=80), 'no measured')

    def test_zero_throughput_is_not_zero_cycle_time(self):
        d = self.data
        d['events'] = d['events'][:2]
        d['evidence'] = []
        d['review']['accepted'] = []
        d['review']['incomplete'] = [dict(item=k, owner_role='Delivery lead', next_action='Review', reason='Not done') for k in d['sprint']['selected']]
        result = evaluate(d)
        self.assertEqual(result['throughput_per_sprint'], 0)
        self.assertIsNone(result['mean_cycle_workdays'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
