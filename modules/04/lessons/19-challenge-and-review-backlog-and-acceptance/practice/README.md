# Review the reminder boundaries before accepting the story

New synthetic acceptance-review exercise for the [original three-story repair](../resources/01-Appointment-reminder-change-and-review-exercise.txt). The original wording defines **more than 24h** and **less than 24h**, but not **exactly 24h**. Record that gap and ask the scenario decision owner to choose a rule. Do not describe the written acceptance as fully testable until the boundary is settled.

## Set up and run

Python 3.10+, standard library only. Run in this folder:

```sh
python3 reminder_review.py reschedule.json
```

Expected: `decision_required`; the old scheduled reminder should be cancelled under the supplied reschedule rule, but what to do about a new reminder at the exact boundary is **not determined**. The tool reviews a card; it neither sends emails nor creates scheduled work.

## Acceptance matrix to fill before using the answer

| Input | Expected new-reminder rule | Old reminder on reschedule |
|---|---|---|
| Start in 24h and 1 second | Schedule one at start minus 24 elapsed hours | Cancel if still scheduled |
| Start in exactly 24h | Unresolved: decision required | Cancel if still scheduled |
| Start in 23h59m59s | Schedule none | Cancel if still scheduled |
| Old message already queued | Use the new-time rule independently | Do not claim to cancel an unsent scheduled job; queued is a different state |

Create copies of the JSON, vary one input at a time and compare output. Supported `trigger` values are `booking`/`reschedule`; `old_message_state` is `none`/`scheduled`/`queued`. A booking uses `none`. Times require explicit offsets. Missing fields, unsupported states and past appointments are rejected, not silently assigned a policy.

## Decisions still needed

- **Exactly 24h:** Should the reminder be queued immediately, omitted, or handled under another explicit rule? Record the actual decision and update all related conditions. This exercise does not pick a winner.
- **Timezone meaning:** The original says “24 hours before … in the appointment’s local time.” Fixed 24 elapsed hours can differ from the previous local calendar day at the same clock time over daylight-saving transitions. The script explicitly models **24 elapsed hours**, not an adopted clarification of the ambiguous original. A real acceptance specification needs an IANA appointment zone and a policy for offset changes and ambiguous/nonexistent local times. No live tzdata or scheduling implementation is tested here.
- **Queued messages:** Cancellation of a scheduled reminder cannot recall an email already queued. State a separate correction/idempotency policy if needed. Do not promise exactly-once delivery from the phrase “one reminder.”

Keep booking confirmations separate from reminder scheduling. A queued confirmation does not prove receipt, and a written-review result is not a passing software test or a release approval.
