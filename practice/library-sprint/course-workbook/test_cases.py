import copy
import importlib.util
import json
import unittest

from check_cases import HERE, capacity, evaluate, percentage, transition


def load_script(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class Cases(unittest.TestCase):
    def setUp(self):
        self.d = json.loads((HERE/'case-inputs.json').read_text())

    def test_exact_results(self):
        self.assertEqual(evaluate(self.d), json.loads((HERE/'expected.json').read_text()))

    def test_mixed_unit(self):
        self.d['replan']['unit'] = 'hours'
        with self.assertRaisesRegex(ValueError, 'mixed case units'):
            evaluate(self.d)

    def test_negative_member_capacity(self):
        with self.assertRaisesRegex(ValueError, 'negative member'):
            capacity([[10, 7, 4]])

    def test_badge_overbooking_and_duplicates(self):
        for selection in ([0, 1, 2, 3], [0, 0]):
            d = copy.deepcopy(self.d)
            d['badges']['selected'] = selection
            with self.assertRaisesRegex(ValueError, 'invalid badge selection'):
                evaluate(d)

    def test_replan_over_allowance(self):
        self.d['replan']['revised_allowance'] = 10
        with self.assertRaisesRegex(ValueError, 'allowance exceeded'):
            evaluate(self.d)

    def test_no_applicable_items(self):
        self.assertIsNone(percentage(0, 0))
        self.assertEqual(percentage(2, 3), 200/3)
        with self.assertRaises(ValueError):
            percentage(4, 3)

    def test_lesson38_empty_goal_is_not_achieved(self):
        self.d['review']['goal_requires'] = []
        with self.assertRaisesRegex(ValueError, 'review goal must name at least one required outcome item'):
            evaluate(self.d)

    def test_done_not_accepted_or_goal(self):
        self.d['review']['goal_requires'].append('SR-22')
        result = evaluate(self.d)
        self.assertFalse(result['service_request_goal_achieved'])
        self.assertEqual(result['done_but_not_accepted'], ['SR-22'])

    def test_narrow_restriction(self):
        fixed = self.d['roles13']
        self.assertFalse(transition(fixed, 'Administrator', 'To do', 'Done'))
        self.assertFalse(transition(fixed, 'Viewer', 'To do', 'In progress'))
        self.assertFalse(transition(fixed, 'Member', 'In review', 'Done'))
        self.assertTrue(transition(fixed, 'Administrator', 'In review', 'Done'))

    def test_existing_exact_replay_and_negative(self):
        root = HERE.parents[1]/'help-search-replay'
        replay = load_script(root/'replay.py').replay
        cards = json.loads((root/'events.json').read_text())
        for i in range(1, 7):
            self.assertEqual(replay(cards[:i])['cards_consumed'], i)
        answer = replay(cards)
        self.assertEqual((answer['search'], answer['feedback_location'], answer['sprint'], answer['goal']),
                         ('Done', 'backlog', 'open', 'at risk; not achieved'))
        self.assertIn('blocked', answer['access'])
        with self.assertRaises(ValueError):
            replay(list(reversed(cards)))

    def test_existing_reminder_boundaries(self):
        root = HERE.parents[2]
        p = next(root.glob('modules/04/lessons/19-*/practice/reminder_review.py'))
        review = load_script(p).review
        card = {'trigger':'reschedule', 'action_time':'2026-12-12T10:00:00+01:00',
                'appointment_start':'2026-12-13T09:00:00Z', 'old_message_state':'queued'}
        self.assertEqual(review(card)['status'], 'decision_required')
        self.assertIn('no cancellation claim', review(card)['old_reminder_action'])
        self.assertEqual(review(dict(card, appointment_start='2026-12-13T10:00:00Z'))['due_utc'],
                         '2026-12-12T10:00:00Z')
        self.assertEqual(review(dict(card, appointment_start='2026-12-13T08:59:00Z'))['new_reminder'], 'schedule none')
        with self.assertRaises(ValueError):
            review(dict(card, action_time='2026-12-12T10:00:00'))
