# Ahmed Holiel’s learning record

FHNW BIT · Programming Foundations · Time Tracker, Team B · 5 December 2026

## Step-by-step learning journals

- [US3 · How I built and tested the team overview](US3-Learning-Journal.md)
- [US6 · How I learned to calculate and test overtime balances](US6-Learning-Journal.md)
- [US11 · How I practised reviewing entries and checking what was saved](US11-Learning-Journal.md)

## Lecture guides and original work trail

The latest lecture guides each include a **Work trail** page with the practice steps, bugs reproduced, code changes, test results, and links to the relevant commits. The [original joint work trail](US6-Work-Trail.pdf) records the earlier practice session. The results below come from rerunning the practice scripts and checking the team application through the manager menu.

- [US3 · Team overview lecture guide and work trail](US3-Team-Overview-Lecture-Guide.pdf)
- [US6 · Monthly overtime lecture guide and work trail](US6-Monthly-Overtime-Lecture-Guide.pdf)
- [US11 · Approve or reject lecture guide and work trail](US11-Approve-or-Reject-Lecture-Guide.pdf)

| User story | What I practised | Verified example | Study materials |
| --- | --- | --- | --- |
| **US3 · Team overview** | Filter entries by worker, month, and approval status. Add each worker’s approved hours to the team total. | For October 2026, Anna had 15.50 h and Ben had 8.00 h, giving 23.50 h for the team. Ben’s 4.00 pending hours were excluded. `abcd-ef` produced `use YYYY-MM`. | [US3 study guide](US3-Team-Overview-Study-Guide.pdf) |
| **US6 · Monthly overtime summary** | Read the shared balance calculation, trace how absences affect required hours, and reuse the month prompt from US2. | At 176.00 required and 210.00 approved hours, the balance was +34.00 h and the surplus warning appeared. In the team app, Enter selected the current month and invalid input prompted again. | [US6 study guide](US6-Monthly-Overtime-Study-Guide.pdf), [train study sheet](US6_train_study_sheet.pdf) |
| **US11 · Approve or reject** | Validate the list number before indexing, retry blank rejection reasons, and trace how the manager menu saves entry changes. | `abc` printed `no such entry` and prompted again. An empty rejection reason prompted again. Approval made the entry’s hours eligible for US3. | [US11 study guide](US11-Approve-Reject-Study-Guide.pdf) |

The original work trail and study guides capture earlier versions. The new lecture guides follow commit `bfa7a26`. In the [current reports code](../../reports.py), US3 calls `approved_hours()` and US6 calls `calculate_balance()`. US6 also reuses [Robert Nemcsok’s `ask_month()`](../../overview.py). [US10 and US11](../../review.py) share the function that lists pending entries by date.

## Fix-list follow-up

- **US3:** The report now shows the selected month and labels both columns. The manager-menu check used a long worker name to verify that the headings and totals stayed aligned.
- **US6:** The manager-menu check covered Enter for the current month, a different valid month, and a retry after `2026-13`. The existing shared prompt passed all three checks.
- **US11:** The manager-menu check covered cancel with `0`, invalid entry numbers, uppercase `A` and `R`, and a blank rejection reason. The check also reopened a temporary CSV to verify that approval and rejection were saved with the expected status and reason.

## Contributions

US3 and US6 are part of my reports work. Leroy Omokhuale implemented the original US11, which I practised and contributed to. Robert restored the US2 month default and suggested using it for US6. Claude assisted with earlier input validation, and Codex assisted with the later refactor and verification.
