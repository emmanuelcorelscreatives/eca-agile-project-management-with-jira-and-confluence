#!/usr/bin/env python3
"""Local library capstone validator; never contacts Jira or Confluence."""
import argparse
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
BASE_FILES = {'project', 'backlog', 'sprint', 'events', 'evidence', 'review', 'decisions'}
LOCAL_FILES = {'traces', 'backlinks', 'expected', 'guide-good', 'guide-bad',
               'run-accepted', 'run-not-accepted', 'audit-good', 'audit-bad'}
CASE = 'LIBRARY-OFFLINE-1'
GAP = 'No acceptance observation linked.'
UNCONFIRMED = 'Sprint placement not confirmed.'
STEPS = ['record-intake', 'record-progress', 'link-criterion-evidence', 'request-review',
         'record-review-decision', 'move-done-only-if-accepted']


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


class Pack:
    def __init__(self, folder):
        self.folder = folder.resolve()

    def read(self, file):
        paths = {f'../{n}.json': self.folder.parent / f'{n}.json' for n in BASE_FILES}
        paths.update({f'{n}.json': self.folder / f'{n}.json' for n in LOCAL_FILES})
        need(file in paths, 'reference outside fixture allowlist')
        path = paths[file]
        need(path.resolve() == path, 'symlink fixture not allowed')
        return json.loads(path.read_text(encoding='utf-8'))

    def get(self, ref, expected_file):
        file, sep, pointer = ref.partition('#')
        need(file == expected_file and sep and pointer.startswith('/'), 'wrong reference source or missing pointer')
        value = self.read(file)
        for key in pointer[1:].split('/'):
            if isinstance(value, list):
                need(key.isascii() and key.isdecimal(), 'invalid list index')
                value = value[int(key)]
            else:
                value = value[key]
        return value

    def traces(self):
        project = self.read('../project.json')
        raw = self.read('traces.json')
        links = self.read('backlinks.json')
        need(project['case'] == CASE and len(raw) == 2, 'wrong project or trace count')
        output = []
        for t in raw:
            need(t['case'] == CASE, 'wrong trace case')
            key = t['item']['id']
            item = self.get(t['item']['ref'], '../backlog.json')
            need(item['id'] == key and item['parent'] == project['epic'], 'trace opens the wrong work item')
            need(links.get(key) == t['return_ref'] and self.get(links[key], 'traces.json') == t, 'broken reverse trace')
            need(self.get(t['outcome']['ref'], '../project.json') == t['outcome']['quote'] == project['outcome'], 'altered charter outcome')
            c = self.get(t['criterion']['ref'], '../backlog.json')
            need(c in item['criteria'] and c == {'id': t['criterion']['id'], 'text': t['criterion']['quote']}, 'criterion mismatch')
            obs = t['observation']
            matching = [e for e in self.read('../evidence.json') if e['item'] == key and e['criterion'] == c['id']]
            if obs is None:
                need(not matching and t['observation_gap'] == GAP, 'unacknowledged or false observation gap')
                observation = GAP
            else:
                e = self.get(obs['ref'], '../evidence.json')
                need(e in matching and e['id'] == obs['id'] and e['result'] == 'pass'
                     and e['kind'] == 'fictional supplied observation' and t['observation_gap'] is None,
                     'wrong or unsupported observation')
                observation = 'supplied-fictional-pass'
            sprint = self.read('../sprint.json')
            need(self.get(t['sprint']['ref'], '../sprint.json') == t['sprint']['id'] == sprint['id']
                 and key in sprint['selected'], 'wrong sprint or membership')
            last = [e1 for e1 in self.read('../events.json') if e1['item'] == key][-1]
            event = self.get(t['status_event']['ref'], '../events.json')
            need(event == last and last['to'] == t['status_event']['state'], 'wrong final sprint event')
            decision = t['review']['decision']
            record = self.get(t['review']['ref'], '../review.json')
            review = self.read('../review.json')
            need((decision == 'accepted' and record == key and key in review['accepted'])
                 or (decision == 'incomplete' and isinstance(record, dict) and record['item'] == key
                     and record in review['incomplete']), 'review decision mismatch')
            need(t['live_report_section'] == UNCONFIRMED, 'unsupported live sprint placement')
            d = self.get(t['decision_ref'], '../decisions.json')
            need(d['id'] == 'D1' and d['state'] == 'pending' and d['owner_role'] and d['next_action'], 'missing or closed scope decision')
            output.append({'id': t['id'], 'item': key, 'observation': observation, 'state': last['to'],
                           'review': decision, 'live_report_section': UNCONFIRMED})
        result = {'scope': 'LOCAL_PAPER_CAPSTONE_ONLY', 'traces': output,
                  'live_permissions_tested': False, 'independent_handover_tested': False}
        need(result == self.read('expected.json'), 'trace results differ from the worked answer')
        return result

    def audit(self, name):
        a = self.read(name + '.json')
        backlog, project = self.read('../backlog.json'), self.read('../project.json')
        need(a['case'] == CASE and a['permission_check'] == 'NOT TESTED', 'unsupported permission check')
        need(set(a['columns']) == set(project['configuration']['statuses']), 'missing or unmapped board status')
        need(all(k == v for k, v in a['columns'].items()), 'review mapped to the wrong column')
        need(a['inspected_ids'] == [i['id'] for i in backlog], 'changed audit population')
        return {'scope': 'PAPER_COLUMN_MAP_AND_FOUR_STORY_POPULATION', 'roles': 'NOT TESTED'}

    def rehearse(self, guide_name, run_name):
        g, r = self.read(guide_name + '.json'), self.read(run_name + '.json')
        need(g['case'] == r['case'] == CASE, 'wrong rehearsal case')
        need(g['steps'] == STEPS, 'stop at acceptance: guide skips recorded review before Done')
        need(g['reviewer_role'] == r['reviewer_role'] == 'Service manager', 'wrong review role')
        need(g['failed_check_route'] and g['premature_done_route'] and g['access_denied_route'], 'missing exception route')
        need(r['kind'] == 'supplied-fictional-clean-copy-not-an-event' and r['jira_key_generated'] is False
             and r['independent_person_executed'] is False, 'unsupported execution claim')
        item = self.get(r['item_ref'], '../backlog.json')
        review = self.read('../review.json')
        observations = [self.get(ref, '../evidence.json') for ref in r['evidence_refs']]
        need(all(e['item'] == item['id'] and e['kind'] == 'fictional supplied observation' for e in observations),
             'wrong rehearsal evidence')
        if r['decision'] == 'accepted':
            need(item['id'] in review['accepted'] and {e['criterion'] for e in observations if e['result'] == 'pass'}
                 == {c['id'] for c in item['criteria']}, 'acceptance not supported by evidence and review')
            need(r['requested_state'] == 'Done', 'state inconsistent with accepted rehearsal')
        else:
            need(r['decision'] == 'not accepted' and item['id'] in {x['item'] for x in review['incomplete']}
                 and r['requested_state'] in ('In review', 'Blocked'), 'unaccepted work must stay out of Done')
        return {'scope': 'PAPER_REHEARSAL_ONLY', 'item': item['id'], 'decision': r['decision'],
                'requested_state': r['requested_state'], 'history_changed': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--folder', type=Path, default=HERE, help='capstone directory inside an intact library-sprint folder')
    parser.add_argument('mode', choices=('trace', 'audit-good', 'audit-bad', 'rehearse'))
    parser.add_argument('--guide', choices=('guide-good', 'guide-bad'), default='guide-good')
    parser.add_argument('--run', choices=('run-accepted', 'run-not-accepted'), default='run-accepted')
    args = parser.parse_args()
    p = Pack(args.folder)
    try:
        if args.mode == 'trace':
            result = p.traces()
        elif args.mode.startswith('audit-'):
            result = p.audit(args.mode)
        else:
            result = p.rehearse(args.guide, args.run)
    except (ValueError, KeyError, IndexError, TypeError, OSError) as exc:
        parser.exit(1, f'FAIL: {exc}\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
