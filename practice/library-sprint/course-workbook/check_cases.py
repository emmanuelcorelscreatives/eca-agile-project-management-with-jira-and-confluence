"""Pure offline arithmetic/transition teaching model; not Jira or service behavior."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def nonnegative(value):
    if type(value) is not int or value < 0:
        raise ValueError('expected nonnegative integer, not bool or mixed unit')
    return value


def capacity(rows):
    total = 0
    for scheduled, off, support in rows:
        n = nonnegative(scheduled)-nonnegative(off)-nonnegative(support)
        if n < 0:
            raise ValueError('negative member capacity')
        total += n
    return total


def percentage(n, d):
    nonnegative(n)
    nonnegative(d)
    if n > d:
        raise ValueError('numerator exceeds denominator')
    return 100*n/d if d else None


def transition(policy, role, start, end):
    # This model deliberately exposes an overly broad Any status route.
    if role not in policy['ordinary_roles']:
        return False
    if policy['any_status_done'] and end == 'Done':
        return True
    if (start, end) in [('To do', 'In progress'), ('In progress', 'In review')]:
        return True
    return start == 'In review' and end == 'Done' and role in policy['completion_roles']


def evaluate(d):
    for key, unit in [('capacity', 'person_days'), ('badges', 'hours'), ('replan', 'points'), ('burndown', 'item_count')]:
        if d[key]['unit'] != unit:
            raise ValueError('mixed case units')
    rows = d['capacity']['members']
    revised = [r[:] for r in rows]
    revised[3][2] = d['capacity']['diego_support_changed']
    b = d['badges']
    gross = b['people']*b['days']*b['hours_per_day']
    available = gross-b['support']-b['coordination']-b['protected']
    selected = sum(b['item_hours'][i] for i in b['selected'])
    if available < selected or len(b['selected']) != len(set(b['selected'])):
        raise ValueError('invalid badge selection')
    p = d['replan']
    remaining = [v for i, v in enumerate(p['estimates']) if i != p['remove_email_index']]
    swapped = sum(remaining)-p['estimates'][p['blocked_confirmation_index']]+p['replacement_tests']
    if sum(remaining) > p['revised_allowance'] or swapped > p['revised_allowance']:
        raise ValueError('revised allowance exceeded')
    r = d['review']
    if not isinstance(r['goal_requires'], list) or not r['goal_requires']:
        raise ValueError('review goal must name at least one required outcome item')
    ids = [i['id'] for i in r['items']]
    if len(set(ids)) != len(ids) or not set(r['goal_requires']) <= set(ids):
        raise ValueError('review inventory mismatch')
    accepted = {i['id'] for i in r['items'] if i['accepted']}
    c = d['burndown']
    return {'capacity': [capacity(rows), capacity(revised)],
            'capacity_percent': [percentage(capacity(rows), sum(r[0] for r in rows)), percentage(capacity(revised), sum(r[0] for r in revised))],
            'badges': {'available_hours': available, 'selected_hours': selected, 'spare_hours': available-selected, 'access': b['reception_access']},
            'replan_points': [sum(p['estimates']), sum(remaining), swapped],
            'remaining_count': c['start']+c['added']-c['done'],
            'wednesday_count': c['wednesday_start']+c['wednesday_added']-c['wednesday_done'],
            'service_request_goal_achieved': set(r['goal_requires']) <= accepted,
            'done_but_not_accepted': [i['id'] for i in r['items'] if i['state'] == 'Done' and not i['accepted']],
            'zero_case_experiment_percent': percentage(0, 0),
            'bad_member_can_skip_review': transition(d['roles13_bad'], 'Member', 'To do', 'Done'),
            'fixed_member_cannot_complete': not transition(d['roles13'], 'Member', 'In review', 'Done'),
            'fixed_member_can_start': transition(d['roles13'], 'Member', 'To do', 'In progress'),
            'fixed_member_can_submit': transition(d['roles13'], 'Member', 'In progress', 'In review'),
            'fixed_designated_admin_can_complete': transition(d['roles13'], 'Administrator', 'In review', 'Done'),
            'retro_actual_result': d['retro40']['actual_result']}


def main():
    result = evaluate(json.loads((HERE/'case-inputs.json').read_text()))
    expected = json.loads((HERE/'expected.json').read_text())
    if result != expected:
        raise SystemExit('FAIL expected case results differ')
    print(json.dumps({'scope': 'LOCAL_FICTIONAL_CASES_ONLY', 'results': result}, indent=2))


if __name__ == '__main__':
    main()
