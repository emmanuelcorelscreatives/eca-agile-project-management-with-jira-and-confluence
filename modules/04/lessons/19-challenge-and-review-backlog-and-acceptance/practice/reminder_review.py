"""Review fictional lesson19 acceptance boundaries, not schedule actual messages."""
import argparse
from datetime import datetime, timedelta, timezone
import json


def instant(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None or t.utcoffset() is None:
        raise ValueError('Timestamps must include a UTC offset; ambiguous local times are not sufficient')
    return t.astimezone(timezone.utc)


def review(card):
    required = {'trigger', 'action_time', 'appointment_start', 'old_message_state'}
    if not isinstance(card, dict) or set(card) != required:
        raise ValueError('Supply exactly the four documented fields')
    if card['trigger'] not in ('booking', 'reschedule') or card['old_message_state'] not in ('none', 'scheduled', 'queued'):
        raise ValueError('Unknown trigger or old-message state')
    if card['trigger'] == 'booking' and card['old_message_state'] != 'none':
        raise ValueError('A new booking cannot already have an old reminder in this exercise')
    at, start = instant(card['action_time']), instant(card['appointment_start'])
    gap = start - at
    if gap < timedelta(0):
        raise ValueError('The supplied exercise does not define bookings/reschedules into the past')
    old = card['old_message_state']
    cleanup = 'cancel old scheduled reminder' if old == 'scheduled' else ('already queued; no cancellation claim' if old == 'queued' else 'no old reminder')
    if gap == timedelta(hours=24):
        return {'status': 'decision_required', 'old_reminder_action': cleanup,
                'new_reminder': 'not determined', 'reason': 'Original more-than/less-than conditions omit exactly 24 hours'}
    due = start - timedelta(hours=24) if gap > timedelta(hours=24) else None
    return {'status': 'case_rule_reviewed', 'old_reminder_action': cleanup,
            'new_reminder': 'schedule one' if due is not None else 'schedule none',
            'due_utc': due.isoformat().replace('+00:00', 'Z') if due else None,
            'scope': 'Fixed 24 elapsed hours; local-calendar/DST semantics require a separate decision'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('card')
    args = p.parse_args()
    try:
        with open(args.card, encoding='utf-8') as f:
            answer = review(json.load(f))
    except (ValueError, TypeError, OSError) as e:
        p.exit(2, f'Invalid exercise card: {e}\n')
    print(json.dumps(answer, indent=2))


if __name__ == '__main__':
    main()
