# Ahmed Holiel’s learning record

FHNW BIT · Programming Foundations · Time Tracker, Team B · 5 December 2026

## Step-by-step learning journals

Each journal records the practice steps, bugs reproduced, lecture connections, code changes, and verification for one story.

- [US3 · How I built and tested the team overview](US3-Learning-Journal.md)
- [US6 · How I learned to calculate and test overtime balances](US6-Learning-Journal.md)
- [US11 · How I practised reviewing entries and checking what was saved](US11-Learning-Journal.md)

## Fix-list follow-up

- **US3:** The report now shows the selected month and labels both columns. The manager-menu check used a long worker name to verify that the headings and totals stayed aligned.
- **US6:** The manager-menu check covered Enter for the current month, a different valid month, and a retry after `2026-13`. The existing shared prompt passed all three checks.
- **US11:** The manager-menu check covered cancel with `0`, invalid entry numbers, uppercase `A` and `R`, and a blank rejection reason. The check also reopened a temporary CSV to verify that approval and rejection were saved with the expected status and reason.

## Contributions

US3 and US6 are part of my reports work. Leroy Omokhuale implemented the original US11, which I practised and contributed to. Robert restored the US2 month default and suggested using it for US6. Claude assisted with earlier input validation, and Codex assisted with the later refactor and verification.
