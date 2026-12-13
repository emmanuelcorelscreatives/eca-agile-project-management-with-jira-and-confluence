# Worked closeout: Notification Preferences Sprint 4

Attempt the [original worksheet](../resources/01-Review-and-retrospective-independent-practice-worksheet.txt) first. This is a written answer for the supplied **fictional** case, not a Jira change log. Its names, dates and acceptances belong only to the exercise.

## Review — November 18, 2026

The sprint goal was **partially met, not fully achieved**. Marketing opt-out and required security notifications were accepted in the case. The third goal condition—an auditable preference-change event—was not validated or accepted. No release decision follows from this record.

| Item | Outcome and basis | Disposition |
|---|---|---|
| ARP-34 | Accepted in the supplied record by Dana Ruiz; five supplied examples passed, including saved opt-out after returning | Keep acceptance reference with the item. Do not extrapolate to all email preferences |
| ARP-35 | Accepted in the supplied record by Noor Patel; four supplied security examples passed, including password-change and new-device alerts | Preserve this condition in future work; not a statement about every notification category |
| ARP-36 | In Review; implemented payload is partial work, not validation. No schema approval, validation result or acceptance recorded | Return to backlog, keep evidence/status truthful, Jordan Lee to obtain schema approval by November 20; refine after approval before another sprint selection |

## Feedback decisions to record

| Card | Proposed disposition | Traceable next action |
|---|---|---|
| A — Support | New candidate improvement, not an accepted feature | Draft a backlog follow-up: add a preference-center link to unsubscribe confirmation; record Support as the source and check that the intended recipient can use it. In authorized training Jira, create and link the actual item. On paper, use the [simulated local follow-up](feedback-A.md) without claiming a Jira-generated key |
| B — Legal | Retain the existing security constraint, not a new completed feature | Link to the ARP-35 evidence and carry the requirement into future preference work. No assumption that Legal approved a release |
| C — Product | Defer SMS for later review; not a current commitment | Keep the original feedback and deferral reason. Revisit only when an owner evaluates scope, consent and need |

## Retrospective

**Observations from the worksheet:** ARP-36 started before its approver was identified and approval was requested only three days before close. ARP-34 and ARP-35 had examples earlier; security pairing helped ARP-35. These observations do not prove that late identification was the only cause.

**Process-cause hypothesis:** Starting gated work before naming the approver and preparing a validation example delays approval and leaves too little time for verification.

**Proposed one-sprint experiment:** Jordan Lee (proposed accountable owner in this worked answer) checks each candidate item with a schema/approval dependency at refinement and before it enters In Progress. Record the named approver, the agreed next check, and a linked validation example. At next review, report `items meeting all three conditions before start / all started approval-dependent items`, target **100%**. List skipped or delayed candidates separately so postponing work is visible. If no applicable item starts, report **not evaluated**, not 100%. Record whether the gate delayed work or revealed missing evidence; the exercise supplies no experiment result.
