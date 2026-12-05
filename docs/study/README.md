# Ahmed Holiel’s learning record

FHNW BIT · Programming Foundations · Time Tracker, Team B · 5 December 2026

The [work trail](US6-Work-Trail.pdf) records the practice session for all three stories, including the inputs that exposed bugs and the checks that followed. The study guides contain code walkthroughs, revision questions, and answer keys. The results below come from rerunning the practice scripts and checking the team application through the manager menu.

| User story | What I practised | Verified example | Study materials |
| --- | --- | --- | --- |
| **US3 · Team overview** | Filter entries by worker, month, and approval status. Add each worker’s approved hours to the team total. | For October 2026, Anna had 15.50 h and Ben had 8.00 h, giving 23.50 h for the team. Ben’s 4.00 pending hours were excluded. `abcd-ef` produced `use YYYY-MM`. | [US3 study guide](US3-Team-Overview-Study-Guide.pdf) |
| **US6 · Monthly overtime summary** | Read the shared balance calculation, trace how absences affect required hours, and reuse the month prompt from US2. | At 176.00 required and 210.00 approved hours, the balance was +34.00 h and the surplus warning appeared. In the team app, Enter selected the current month and invalid input prompted again. | [US6 study guide](US6-Monthly-Overtime-Study-Guide.pdf), [train study sheet](US6_train_study_sheet.pdf) |
| **US11 · Approve or reject** | Validate the list number before indexing, retry blank rejection reasons, and trace how the manager menu saves entry changes. | `abc` printed `no such entry` and prompted again. An empty rejection reason prompted again. Approval made the entry’s hours eligible for US3. | [US11 study guide](US11-Approve-Reject-Study-Guide.pdf) |

The work trail and study guides capture earlier versions. In the [current reports code](../../reports.py), US3 calls `approved_hours()` and US6 calls `calculate_balance()`. US6 also reuses [Robert Nemcsok’s `ask_month()`](../../overview.py). [US10 and US11](../../review.py) share the function that lists pending entries by date.

## Fix-list follow-up

- **US3:** The report now shows the selected month and labels both columns. The manager-menu check used a long worker name to verify that the headings and totals stayed aligned.
- **US6:** The manager-menu check covered Enter for the current month, a different valid month, and a retry after `2026-13`. The existing shared prompt passed all three checks.
- **US11:** The manager-menu check covered cancel with `0`, invalid entry numbers, uppercase `A` and `R`, and a blank rejection reason. The check also reopened a temporary CSV to verify that approval and rejection were saved with the expected status and reason.

## Contributions

US3 and US6 are part of my reports work. Leroy Omokhuale implemented the original US11, which I practised and contributed to. Robert restored the US2 month default and suggested using it for US6. Claude assisted with earlier input validation, and Codex assisted with the later refactor and verification.
