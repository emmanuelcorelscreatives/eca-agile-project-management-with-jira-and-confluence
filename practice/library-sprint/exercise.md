# Independent practice and evidence ledger

Use a local scratch copy; never edit the original evidence to conceal a failed check. No live accounts required. Start with the [README](README.md) and postpone reading the worked guide until your first attempt.

## Part A — build and reconcile (25 minutes)

1. Trace the project scope to one story, every criterion, its supplied observations, transition and review decision. Identify which records are newly authored fictional inputs rather than source-lesson facts.
2. Calculate available hours, selected hours, spare hours and the independent point allowance. Explain why adding LIB-4 needs a readiness/goal review even if its four hours fit.
3. By hand list remaining item count and points for days0,3,5,10. Compute completed-item cycle time. Explain what is excluded and why the result cannot establish call reduction or email receipt.
4. Write a short end-of-sprint update with a linked unresolved decision, a disposition for LIB-3 and no release claim. Draft knowledge-space sections for Start here, Charter, Work inventory, Sprint, Decisions and Review; use relative paths for the paper version.

## Part B — bounded failure and repair (15 minutes)

In a scratch copy remove one LIB-1 criterion observation from `evidence.json`; leave the Done event intact. Run `python3 -B check.py` inside that copy. Expected: nonzero exit with **Done without criterion evidence**. Do not delete the criterion or change `expected.json` to force a pass. Restore the removed fictional observation from the retained baseline, run again and record the actual outcome. This demonstrates missing-record detection, **not performing the acceptance check**.

Then change `review.json` goal_achieved to true. Expected failure: **false goal claim**. Repair the report to false rather than manufacturing LIB-3 evidence. Run the complete unittest command from the README. Existing negative tests cover overcapacity, mixed units, illegal transitions, missing follow-up, unsupported live provenance, orphan evidence and zero throughput.

## Part C — new teammate route (10 minutes)

Ask a peer to follow Start here→story→criterion→observation→review→pending decision. If unavailable, label your own pass **self-check only**. Record unresolved Jira/Confluence permission and configuration checks as not tested, never passed.

| Record | Your actual entry |
|---|---|
| Date, checker identity (training alias only), self-check or peer | |
| Scratch path and case label | |
| Original command, exit code and observed output | |
| Capacity arithmetic and measurement units | |
| Day0/3/5/10 count and point calculation | |
| One full trace and paths personally opened | |
| Deliberate failure, retained output, smallest repair | |
| Repeat command, actual exit code and output | |
| Decision owner role, question and next action | |
| Remaining evidence/access gaps | |

## Answer checks (compare after attempting)

32 available hours;26 selected;6 spare.8 selected points out of10; no hour-to-point conversion. Remaining counts3/2/1/1; points8/5/3/3. Mean cycle time2 workday intervals, completed items only. LIB-3 returns to backlog incomplete; the full goal fails. Call reduction unknown. The guide/update remain fictional, and real configuration, sharing, approvals and email behavior are not tested. A passing fixture checker is one local consistency result, not full course or application readiness.
