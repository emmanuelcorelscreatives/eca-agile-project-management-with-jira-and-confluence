# Worked answers — library capstone (paper only)

These answers explain expected fixture behavior; they are not a learner or peer execution log.

## 44 Audit

| Check and scope | Observation / consequence | Owner, repair and repeat |
|---|---|---|
| Board: five proposed status mappings | [Bad fixture](audit-bad.json) puts `In review` in `Done`, making review look completed. It does not change any item's history. | Delivery lead corrects the paper map and reruns the exact inspection; compare [good map](audit-good.json). The exercise does not establish a saved Jira change. |
| Completion: both Done stories in SIM-S1 | LIB-1 has E1/E2 and LIB-2 has E3/E4, separate from their Done events. LIB-3 stays Blocked; no LIB-3 observation. | Service manager checks both Done items and review, retains incomplete follow-up. Do not invent a BKG-12 finding for the library. |
| Backlog: LIB-1 through LIB-4, full four-story paper set only | Ranks/criteria exist; individual assignment is not asserted. LIB-4 is not selected; clarify readiness/ownership before selection rather than silently assigning a person. | Service manager confirms owner and readiness in future practice; no readiness claim based on rank alone. |
| Effective access: no app state | Not tested, neither a pass nor a detected grant. Role labels and local read access cannot prove group grants, target access or denied actions. | Delivery lead would refer actual access checks to an authorized administrator in separately authorized training; keep open. |

## 45 Traceability

The exact project-record outcome in both traces is **Reduce pickup-status phone inquiries at one branch**. LIB-1 contributes a request signal; E1 supports **Eligible synthetic ready event produces one service request** in the supplied fiction. The day-3 event and review respectively say Done and accepted; neither proves delivery, reading or reduced calls. LIB-3 contributes the staff exception route; its first criterion is **Staff role follows the exception route using synthetic data**. `No acceptance observation linked.` is truthful. Day 8 is Blocked, review incomplete, return to backlog with delivery-lead follow-up. `Sprint placement not confirmed.` applies to both Jira report placements; SIM-S1 membership and local last events are nevertheless known. Return via the [backlinks](backlinks.json) keyed by item ID and check the same charter text, not a second outcome invented for packaging.

## 46 Handover

Start at the guide; open [backlog](../backlog.json), LIB-3, and its two criteria. Service manager clarifies order/acceptance, and delivery lead arranges the next synthetic handoff. [Events](../events.json) retain day-8 Blocked; [review](../review.json) records no completed handoff. No silent Done move. Record missing condition, observation, repeat steps and investigation owner; review after a repeat, not because the guide was edited. If a link or move is unavailable, preserve the last accurate record and ask its authorized owner; do not bypass access or substitute a status. Restore guide text separately from any approved correction to an item. For daily/refinement/planning/review/retro, bring respectively blocker/next step, unclear work, goal/capacity, evidence/incomplete work, and one process observation.

## 47 Decision defense

| Proposed library choice | Rationale and evidence | Alternative, cost, trigger and owner |
|---|---|---|
| Company-managed Scrum | Keep the prior paper design; centrally administered configuration **could** fit if shared standards are required, but no such requirement or saved configuration is proved. | Team-managed can fit one team's local ownership; central administration adds dependency. Delivery lead checks governance and reconsiders if autonomy suffices. |
| Two-week goal-based cycle | Draft charter proposes two-week demonstrations; SIM-S1 plan/review shows intended paper use, not that a setting is enabled. | Continuous flow for persistent interruptions; fixed-cycle planning costs effort. Service manager reassesses if urgent work displaces sprint goals. |
| Explicit In review and Blocked | Separate meaningful review and impediment states. Compare the paper map, events and observations, not column labels alone. | Fewer states plus explicit review record could work, with greater process reliance. Delivery lead reconsiders if state maintenance hides waits or blockers. |
| Contributors update; service manager reviews; least necessary access | Distinct responsibilities, no verified role grants or sponsor visibility. | Read-only summary for sponsor rather than administrator access; verify target sharing separately. Delivery lead coordinates with authorized owners if role/audience needs change. |

## 48 Packaging and 49 rehearsal

The [eight-stage index](../README.md#working-route-and-artifact-map) points to existing library work. The [decision log](../decisions.json) keeps D1 scope and D2 privacy pending; the [operating guide](../operating-guide.md#handover-correction-and-recovery) is the recovery route. A link to LIB-2 opens the same backlog file but is wrong for LIB-1: fix the reference, not the evidence. Local link/content validation does not verify viewer audiences.

First paper rehearsal stops at the proposed implementation→Done move, before acceptance. Keep the bad guide copy and output. The correction adds evidence, named Service manager review, recorded decision and conditional Done, plus exception contacts; no change to board, roles or work history. The fresh LIB-3 copy is not accepted and stays out of Done; `In review` is the proposed practice route here, **not a change** to the original LIB-3 Blocked status. LIB-1 reaches the paper Done branch only with both criteria and the supplied accepted decision. Early Done already recorded? Preserve history and seek the authorized correction route; guide text is not a platform gate. Independent participant, effective access and actual reviewer action remain not tested.
