"""Replay six fictional lesson30 cards offline. No Jira/API operations."""
import argparse
import json

ACTIONS = ['start_search', 'published_sample', 'draft_access_denied', 'reject_draft_visibility', 'report_draft_leak', 'published_checks_pass']


def replay(cards):
    expected = [{'card': i+1, 'action': a} for i, a in enumerate(ACTIONS)]
    if not isinstance(cards, list) or not 1 <= len(cards) <= 6 or cards != expected[:len(cards)] or any(type(c['card']) is not int for c in cards):
        raise ValueError('Use an exact ordered prefix of the six supplied cards; changes need new evidence, not invented success')
    state = {'simulation': True, 'search': 'To Do', 'draft_exclusion': 'To Do', 'feedback_location': 'sprint', 'bug': None, 'access': 'unknown', 'draft_visibility': 'excluded', 'sprint': 'open', 'goal': 'not established', 'evidence': [], 'decisions': [], 'actions': []}
    for event in cards:
        card = event['card']
        if card == 1:
            state['search'] = 'In Progress'
        elif card == 2:
            state['evidence'].append('card2: one published sample only, no draft-exclusion evidence')
        elif card == 3:
            state['access'] = 'blocked; not resolved'
            state['actions'].append({'owner_role': 'assigned draft-exclusion implementer', 'next_check': 'request and verify approved test-set access; date not supplied'})
        elif card == 4:
            state['decisions'].append('card4: simulated product owner rejects draft visibility; rule unchanged')
        elif card == 5:
            state['bug'] = {'state': 'unfinished', 'location': 'sprint', 'assignee': 'learner must select a permitted training assignee; no person supplied', 'observation': 'reported draft in sample results', 'expected': 'drafts absent', 'severity': 'needs reasoned assessment, distinct from Priority'}
            state['feedback_location'] = 'backlog'
            state['decisions'].append('card5: simulated product owner prioritizes investigation and defers feedback')
            state['goal'] = 'at risk; not achieved'
        elif card == 6:
            state['search'] = 'Done'
            state['evidence'].append('card6: listed published queries satisfy search-item rehearsal checks only')
        state['cards_consumed'] = card
    return state


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('events')
    args = p.parse_args()
    try:
        with open(args.events, encoding='utf-8') as f:
            cards = json.load(f)
        result = replay(cards)
    except (OSError, ValueError) as e:
        p.exit(2, str(e) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
