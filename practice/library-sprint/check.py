#!/usr/bin/env python3
"""Offline consistency checks, not a Jira configuration or acceptance test."""
import argparse
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def load(folder):
    return {n: json.loads((folder / (n + '.json')).read_text()) for n in
            ('project', 'backlog', 'sprint', 'events', 'evidence', 'review', 'decisions')}


def evaluate(d):
    project, backlog, sprint = d['project'], d['backlog'], d['sprint']
    require(project['mode'] == 'fictional-paper-simulation', 'not an offline simulation')
    require(project['charter_status'] == 'Draft for review', 'unconfirmed charter')
    ids = [i['id'] for i in backlog]
    require(len(ids) == len(set(ids)), 'duplicate item ID')
    items = {i['id']: i for i in backlog}
    require(sorted(i['rank'] for i in backlog) == list(range(1, len(backlog)+1)), 'priority ranks')
    criteria = {}
    for i in backlog:
        require(i['parent'] == project['epic'], 'wrong epic')
        for field in ('points', 'planned_hours'):
            require(type(i[field]) is int and i[field] > 0, 'invalid estimate')
        require(bool(i['criteria']), 'missing acceptance criteria')
        for c in i['criteria']:
            require(c['id'] not in criteria, 'duplicate criterion')
            criteria[c['id']] = i['id']
    selected = sprint['selected']
    require(len(selected) == len(set(selected)) and set(selected) <= items.keys(), 'invalid selection')
    require(bool(sprint['goal_requires']) and set(sprint['goal_requires']) <= set(selected), 'goal outside sprint')
    require(sprint['closed'] is True, 'closeout requires a closed sprint')
    require(type(sprint['duration_workdays']) is int and sprint['duration_workdays'] > 0, 'invalid sprint duration')
    require(type(sprint['point_allowance']) is int and sprint['point_allowance'] >= 0, 'invalid point allowance')
    require(sprint['unit'] == 'story_points', 'mixed estimation units')
    cap = sprint['capacity_hours']
    require(all(type(v) is int and v >= 0 for v in cap.values()), 'capacity must be nonnegative hours')
    require(cap['available'] == cap['gross']-cap['support']-cap['coordination'], 'capacity arithmetic')
    points = sum(items[k]['points'] for k in selected)
    hours = sum(items[k]['planned_hours'] for k in selected)
    require(points <= sprint['point_allowance'], 'point allowance exceeded')
    require(hours <= cap['available'], 'hour capacity exceeded')
    decisions = d['decisions']
    require(len({x['id'] for x in decisions}) == len(decisions), 'duplicate decision')
    require(set(project['decision_ids']) == {x['id'] for x in decisions}, 'decision trace mismatch')
    require(all(x['owner_role'] and x['next_action'] for x in decisions), 'decision missing owner/action')
    observations = {}
    eids = set()
    for e in d['evidence']:
        require(e['id'] not in eids, 'duplicate evidence ID')
        eids.add(e['id'])
        require(criteria.get(e['criterion']) == e['item'], 'orphan evidence')
        require(e['criterion'] not in observations, 'duplicate criterion observation')
        require(type(e['day']) is int and 1 <= e['day'] <= sprint['duration_workdays'], 'observation day')
        require(bool(e['note'].strip()), 'missing observation note')
        require(e['result'] in ('pass', 'fail', 'not-tested'), 'invalid evidence result')
        require(e['kind'] == 'fictional supplied observation', 'unsupported live provenance')
        observations[e['criterion']] = e
    states = dict.fromkeys(selected, 'To do')
    transitions = {'To do': {'In progress'}, 'In progress': {'In review', 'Blocked'},
                   'Blocked': {'In progress'}, 'In review': {'In progress', 'Done'}, 'Done': set()}
    require(set(project['configuration']['statuses']) == transitions.keys(), 'board status mismatch')
    starts, finishes = {}, {}
    lastday = 0
    snapshots = {0: dict(states)}
    for seq, e in enumerate(d['events'], 1):
        require(e['sequence'] == seq, 'event sequence')
        require(type(e['day']) is int and max(1, lastday) <= e['day'] <= sprint['duration_workdays'], 'event day')
        require(e['item'] in states, 'event outside sprint')
        k, to = e['item'], e['to']
        require(to in transitions[states[k]], 'illegal transition')
        if to == 'In progress':
            starts.setdefault(k, e['day'])
        if to == 'Done':
            for c in items[k]['criteria']:
                obs = observations.get(c['id'])
                require(obs is not None and obs['result'] == 'pass', 'Done without criterion evidence')
                require(starts[k] <= obs['day'] <= e['day'], 'Done before evidence or evidence before work started')
            finishes[k] = e['day']
        states[k] = to
        snapshots[e['day']] = dict(states)
        lastday = e['day']
    done = {k for k, s in states.items() if s == 'Done'}
    review = d['review']
    accepted = set(review['accepted'])
    require(len(accepted) == len(review['accepted']) and accepted <= done, 'acceptance without Done/evidence')
    incomplete = review['incomplete']
    require(len({x['item'] for x in incomplete}) == len(incomplete), 'duplicate disposition')
    require({x['item'] for x in incomplete} == set(selected)-accepted, 'missing incomplete disposition')
    require(all(x['owner_role'] and x['next_action'] and x['reason'] for x in incomplete), 'incomplete follow-up')
    goal = set(sprint['goal_requires']) <= accepted
    require(review['goal_achieved'] == goal, 'false goal claim')
    require(review['release_authorized'] is False, 'offline review cannot authorize release')
    # No business effect can be computed without comparable period counts.
    require(project['baseline_calls'] is None and project['pilot_calls'] is None, 'no measured call counts supplied')
    counts, estimates = [], []
    for day in range(sprint['duration_workdays']+1):
        snapshot = snapshots[max(k for k in snapshots if k <= day)]
        remaining = [k for k, v in snapshot.items() if v != 'Done']
        counts.append(len(remaining))
        estimates.append(sum(items[k]['points'] for k in remaining))
    cycles = [finishes[k]-starts[k] for k in done]
    return {'selected_points': points, 'planned_hours': hours, 'spare_hours': cap['available']-hours,
            'unused_point_allowance': sprint['point_allowance']-points,
            'done_items': len(done), 'accepted_items': len(accepted), 'remaining_items': len(selected)-len(done),
            'remaining_points': estimates[-1], 'throughput_per_sprint': len(done),
            'mean_cycle_workdays': sum(cycles)/len(cycles) if cycles else None,
            'goal_achieved': goal, 'business_reduction_percent': None, 'service_delivery_proven': False,
            'burndown_items': counts, 'burndown_points': estimates}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', nargs='?', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    try:
        result = evaluate(load(args.folder))
        require(result == json.loads((args.folder/'expected.json').read_text()), 'expected metrics differ')
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f'FAIL: {exc}\n')
    print(json.dumps({'status': 'PASS_LOCAL_FIXTURE_ONLY', 'metrics': result}, indent=2))


if __name__ == '__main__':
    main()
