# Offline sprint replay — lesson 30

These are the original **fictional help-article search** cards encoded as a local exercise, not actual Jira execution or an application that searches articles. Python 3.10+ standard library only; no credentials, services, network or package installation required.

1. Read the [original ordered event pack](../../modules/06/lessons/30-guided-build-execution-and-issue-handling/resources/01-Simulated-sprint-event-pack.txt).
2. Before reading an answer, copy the [blank evidence ledger](ledger.md). Record the three starting items, goal and draft-exclusion condition.
3. Work through one card at a time. State the board change, supplied evidence, decision owner and unresolved follow-up. Do not invent resolving events.
4. From this directory, run `python3 replay.py events.json` and compare your final ledger with its generated result. To examine an intermediate point, copy the JSON and retain only its first N complete cards (1–6).
5. If using Jira, use an authorized isolated training project only. Enter actual permitted assignees, severity rationale, issue relationships and next-check dates yourself. The cards do not supply those details; the script deliberately does not manufacture them. Record original simulated card order separately from your actual activity timestamps. Do not start, close or modify a shared sprint to run this exercise.

## Worked final interpretation

Search published articles can be Done on card6's supplied rehearsal checks. Draft exclusion has **not begun**, remains access-blocked, and must not be called Done or “in progress” merely because its access request was recorded. The reported bug is unfinished in the sprint; feedback is in the backlog with the simulated product owner's deferral. The sprint is open, goal at risk, **not achieved**. One successful published query does not show that drafts are excluded. No card grants real-data use, deployment or release permission.

The JSON output is a computed answer about the case cards, not evidence that a test query or a Jira transition was really executed. Unknown assignee identity, severity choice, follow-up date and access remain learner tasks. If a new card eventually resolves access, preserve the original record and add reviewed evidence; this drill accepts only the supplied six-card sequence.
