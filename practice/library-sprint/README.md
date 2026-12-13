# Library pilot: one coherent offline project-to-sprint pack

**Fictional paper simulation; no live accounts, email, Jira or Confluence needed.**
Python 3.10+ standard library only; no installation or network access. Run from the repository root:

```sh
python3 -B practice/library-sprint/check.py
python3 -B -m unittest discover -s practice/library-sprint -p 'test_*.py' -v
```

Expected: `PASS_LOCAL_FIXTURE_ONLY` and 23 passing tests. This verifies record consistency, not software behavior, Jira setup, stakeholder confirmation or actual learner completion. JSON files contain fictional observations supplied to the exercise; the checker does not execute an email service. No secrets or real patron data belong here.

## Why a separate case?

The [lesson6 library charter](../../modules/02/lessons/06-guided-build-project-charter-and-ways-of-working/resources/03-completed-charter.txt) supplies the one-branch aim, exclusions, draft decisions and proposed 20% target. **All LIB identifiers, estimates, workday events, observations and sprint decisions below are newly authored fictional practice inputs**, not missing original history recovered from that lesson. Other lessons' ARP, DEMO, search and visitor-badge cases remain separate. The source charter stays Draft for review. No actual people are assigned.

## Working route and artifact map

| Course stage | Offline artifact | What to inspect |
|---|---|---|
| 1 / lessons2–7 | [project.json](project.json), [decisions.json](decisions.json) | Draft scope, exclusions, confirmation owners; no baseline or pilot calls |
| 2 / lessons8–13 | [operating-guide.md](operating-guide.md) | Proposed board, workflow, role checks and configuration limits |
| 3 / lessons14–19 | [backlog.json](backlog.json) | One epic, four ranked stories, separate criterion IDs; pending privacy work |
| 4 / lessons20–25 | [sprint.json](sprint.json) | Independent point allowance and hour budget, three selected stories |
| 5 / lessons26–31 | [events.json](events.json), [evidence.json](evidence.json) | Ordered transitions versus supplied criterion observations; incomplete handoff |
| 6 / lessons32–37 | [stakeholder-update.md](stakeholder-update.md), [expected.json](expected.json) | Linked decision log and count/point metrics without release claims |
| 7 / lessons38–43 | [review.json](review.json), [operating-guide.md](operating-guide.md) | Accepted work, backlog disposition and next-cycle experiment |
| 8 / lessons44–49 | [exercise.md](exercise.md), [operating-guide.md](operating-guide.md) | Trace, handover, deliberate failure and repeat-check record |

## Worked results and metric definitions

- Gross capacity 40 hours −4 support −4 coordination = **32 available hours**. Selected work costs 8+6+12 = **26 hours**, leaving **6 hours**. These are proposed practice estimates, not actual logged time or the lesson21 person-day example.
- Selected points 3+2+3 = **8**, within a separately supplied **10-point allowance**. Two spare points do not convert to six hours. LIB-4 remains unselected; it is not “remaining sprint work.”
- Day0 starts with three stories/eight points; LIB-1 Done day3 removes one story/three points; LIB-2 Done day5 removes one/two. At day10 one story/three points remains. No additions, removals or re-estimates occur in this fixture. This is not lesson35's 6+2−7 example.
- Throughput: **2 stories per this sprint**, not points per day. Mean completed-item cycle time: ((3−1)+(5−3))/2 = **2 workday intervals**. Measure first In progress through Done, exclude incomplete LIB-3, and use numbered workdays, not real dates. No completed items means undefined mean (`null`), not zero. Small selected samples do not forecast a later sprint reliably.
- Two stories are accepted *in the fictional review*, but the goal requires three. Goal **not achieved**. Incomplete LIB-3 returns to backlog; preserve its Blocked history and action. Service acceptance does not prove delivery or reading. No baseline/pilot counts means business reduction **unknown**, not 0% or the proposed 20%.

## Lessons 44–49 capstone practice

Use the [capstone companion](capstone/README.md) to audit this same project, test two traces in both directions, repair a wrong destination and rehearse a missing review step. The [worked solution](capstone/worked.md) preserves the original sprint and the untested live and peer checks.

## Reuse safely

Copy this folder to your own local scratch directory before changing it. Retain the case label and provenance. Adapt the draft charter, criteria and estimates coherently, then recompute `expected.json` only after independently reviewing why the result changed. The checker intentionally rejects measured business counts or live provenance: extending it for actual authorized practice needs a distinct reviewed evidence contract, not changing a label to claim live verification. See the [blank exercise](exercise.md) before the [worked guide](operating-guide.md).
