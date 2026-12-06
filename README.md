# Time Tracker

A console application in Python for small companies: workers record their working days, every entry is checked against simple working-time rules, a manager approves or rejects the entries, and both sides see hour balances and reports. Data is stored in CSV files.

Programming Foundations (BIT), FHNW, autumn semester 2026 – Basel PT, Team B.

Ahmed Holiel’s [learning record for US3, US6, and US11](docs/study/README.md) includes practice exercises, test results, and links to the implementation.

## Team

| Name | GitHub | Feature area | Files | User stories |
|---|---|---|---|---|
| Matteo Trifone | MatteoTrifone | Time recording | `timesheet.py` | US1, US5, US9 |
| Robert Nemcsok | robertnemcsok | Worker overview | `overview.py` | US2, US4, US8 |
| Leroy Omokhuale | n9dept | Login, pending entries, absences | `review.py`, `reports.py` (US12) | US7, US10, US12 |
| Ahmed Holiel | ahmedholiel-rgb | Reports, approve or reject | `reports.py`, `review.py` (US11) | US3, US6, US11 |

The code has one file per feature area, and every user story has one owner. Leroy and Ahmed swapped US11 and US12 during the project, so Ahmed's US11 lives in `review.py` and Leroy's US12 in `reports.py`; the files kept their purpose. The shared files (`main.py`, `time_logic.py`, `storage.py`) hold the menu, the common calculations and the CSV access; see [Responsibilities](#responsibilities).

## Revision after the review of 13 October

| Feedback | Where it is answered |
|---|---|
| Console application only | `main.py` is a text menu; the tkinter window was removed. |
| All documentation in one README, Markdown fixed | This file. `ideas.md` and `User Stories.md` were merged into it and deleted. |
| One responsible student per story | [Team](#team), the story headings and [Responsibilities](#responsibilities). |
| US4, US6, US12 were supporting functionality | Replaced: US4 filter the timesheet, US6 monthly overtime summary, US12 absences. Validation (`time_logic.py`) and saving and loading (`storage.py`) are shared files: Matteo maintains them, and `main.py` loads and saves the data for every story. |
| Given-When-Then with invalid inputs, benefit of US7 | Every story in [User stories](#user-stories). |
| Required hours, balance period, maximum hours, no duplicated warnings | [Working-time rules](#working-time-rules), calculated once in `time_logic.py`. |
| Scope: simple rules, no Excel/PDF export | Excel and PDF export dropped, CSV only. The password login (US7) is kept deliberately small: a user file with a plain-text password, no password change, three attempts. |
| Console interaction, input validation, file processing | [How the app meets the project requirements](#how-the-app-meets-the-project-requirements). |

## Problem statement

Workers and their managers in small companies experience inaccurate and hard-to-check records of working hours in their everyday work, where start and end times are noted on paper or in simple spreadsheets, resulting in wrong hour totals, unclear overtime and extra administrative work for the manager at the end of each month.

## Project goal

Improve the efficiency and effectiveness of time recording: workers enter their working day once, the program calculates the hours and checks the rules immediately, and the manager reviews and sums up the hours without adding up timesheets by hand. Fewer wrong totals, less administrative work, and overtime that everybody can see.

## Scenario

Anna works for a small company. On Tuesday evening she starts the Time Tracker, logs in and enters her day: 2026-10-14, 08:00 to 17:00, 60 minutes break. The program calculates 8.00 hours, checks that the break is long enough and saves the entry as PENDING. On Friday her manager Carla logs in, opens the pending entries, approves Anna's entry and rejects Ben's entry because the break was too short. Ben sees the rejection with the reason, corrects the break and resubmits. At the end of the month Carla opens the team overview and the overtime summary; Anna checks her own balance and sees that she is 6 hours short.

## User roles

| Role | What they do |
|---|---|
| Worker | Logs working days, edits or deletes pending entries, filters the own timesheet, fixes rejected entries, sees the own monthly balance. |
| Manager | Reviews pending entries (approve or reject with a reason), records absences, sees the team overview and the monthly overtime summary. |

## How the app meets the project requirements

| Requirement | How the app meets it |
|---|---|
| Interactive app (user input via the console) | Text menus in `main.py`. After the login a worker menu or a manager menu is shown; every action asks for its values with `input()` and prints the result. |
| Data validation | The date, time and month formats and the entry rules are checked in `time_logic.py`: end after start, worked hours above 0 (the break must be shorter than the elapsed time), daily maximum, one entry per date, minimum break. US1, US5 and US8 use the same checks. That the break is a whole number is checked in `timesheet.py`. The other checks are in the feature files: login and review checks in `review.py`, absence checks in `reports.py`, the status filter in `overview.py`. Invalid input is never saved. In US1 and US5 a wrong format is asked again with a message; a broken rule is shown and nothing is saved. |
| File processing | `data/users.csv` is read at start. `data/timesheet.csv` and `data/absences.csv` are read at start and written after every change. A missing timesheet or absence file means an empty start, not an error. |

## Data model and files

All files are CSV files with a header row in the `data` folder.

| File | Fields |
|---|---|
| `users.csv` | `user_id, name, role, password` – role is `WORKER` or `MANAGER` |
| `timesheet.csv` | `entry_id, user_id, date, start_time, end_time, break_minutes, total_hours, comment, status, reason` |
| `absences.csv` | `user_id, date, type` – type is `VACATION`, `SICK` or `HOLIDAY` |

Status values of an entry: `PENDING` (saved, not reviewed), `APPROVED` (counted in reports), `REJECTED` (not counted, `reason` holds the manager's reason).

Formats: date `YYYY-MM-DD`, time `HH:MM` (24 h), break in whole minutes, hours shown with two decimals, month `YYYY-MM`.

## Working-time rules

Every working-time limit and calculation is defined in one place, `time_logic.py`. The balance is calculated by one function that US2 and US6 both call; the entry checks are one set of functions that US1, US5 and US8 call. The surplus warning is shown only in the balance views (US2, US6), never when logging time.

| Rule | Definition |
|---|---|
| Required hours | 8.00 h per working day (Monday to Friday), the same for every worker. Required hours of a month = working days of the month × 8.00 − 8.00 per recorded absence day of that worker (US12). |
| Balance period | One calendar month (`YYYY-MM`). Default is the current month; the user can type another one. |
| Approved hours | Sum of `total_hours` of the worker's APPROVED entries in that month. Pending and rejected entries never count. |
| Balance | approved hours − required hours, shown with a sign and two decimals, e.g. `+3.50 h`. |
| Daily maximum | At most 10.00 h worked per entry and one entry per worker and date. |
| Minimum break | More than 5.5 h worked: 15 min. More than 7 h: 30 min. More than 9 h: 60 min (Swiss Labour Act, Art. 15). A shorter break is rejected and the required break is shown. |
| Surplus warning | A monthly balance above +30.00 h prints one warning line. |

Known limit: the app refuses an absence on a day that already has a time entry ("hours were logged on that day"), but it does not stop a worker from logging hours on a day that is already recorded as an absence; the manager sees such an entry in the pending list and can reject it.

Out of scope: Excel or PDF export, a holiday calendar (public holidays are recorded as absences), password changes or password hashing, night and Sunday work rules.

## User stories

Format: *As a [role], I want to [capability], so that [benefit]*, followed by acceptance criteria and Given-When-Then examples including invalid inputs (Session 02). Names in the examples: workers Anna and Ben, manager Carla.

### Time recording (`timesheet.py`)

#### US1 – Log a working day (Matteo)

As a worker, I want to enter my working day (date, start time, end time, break) so that my hours are recorded correctly and I am paid for what I worked.

Acceptance criteria

- The worker enters date, start time, end time and break in whole minutes. A comment is optional: "Would you like to add a comment? (y/n)".
- `total_hours` = end − start − break, shown with two decimals after saving.
- A valid entry is saved as PENDING. A wrong date or time format is asked again at once. An entry that breaks a rule is not saved, the message names the rule and the worker is back in the menu.

Given-When-Then

- Given Anna enters 2026-10-14, 08:00, 17:00 and break 60, when she has answered all questions, then "Saved as PENDING: 8.00 h" and "Thank you and have a nice day" are shown and the entry is written to `timesheet.csv` with status PENDING.
- Given start 17:00 and end 08:00, then nothing is saved and "Start time must be before end time" is shown.
- Given 08:00 to 16:00 and break 15, then nothing is saved and "7.75 h worked needs at least 30 min break" is shown.
- Edge cases: date `14.10.2026` or `2026-10- 8` → "Please input a valid date format.", time `8am` → "Please input a valid time format.", asked again. A break that is not a whole number → "e.g. 30", asked again. Break as long as or longer than the elapsed time → "Error. Worked hours can't be 0 or less than 0.", not saved. More than 10.00 h worked → "Error. Worked hours can't be more than 10.", not saved. A second entry for the same date → "Please input one entry per date.", not saved (the existing entry can be changed with US5).

#### US5 – Edit a pending entry (Matteo)

As a worker, I want to edit one of my pending entries so that I can correct a mistake before the manager reviews it.

Acceptance criteria

- The worker sees a numbered list of all her own entries and types a number (0 = cancel). Only a PENDING entry can be edited: an APPROVED or REJECTED entry is refused with a message and the list is shown again.
- Date, start, end and break can be changed; pressing Enter keeps the old value. The comment is changed with a y/n question: "Would you like to change the comment? (y/n)", or "Would you like to add a comment? (y/n)" when the entry has none.
- The edited entry passes the same checks as a new entry and the hours are calculated again. The old and the new entry are shown and "Would you like to save changes? (y/n)" is asked: `y` → "Entry successfully updated." and "Thank you and have a nice day", the status stays PENDING; `n` → "New entry was not saved."

Given-When-Then (with the demo data in `data/`)

- Given Anna's pending entry no. 34 (2026-12-14, 08:00–17:00, break 60, comment "team meeting"), when she changes the end to 18:00, keeps the comment (`n`) and answers `y`, then the new entry shows 9.00 h and PENDING, "Entry successfully updated." is shown and the file is updated.
- Given an APPROVED entry, when she chooses it, then "Error, approved entries cannot be changed." is shown and nothing changes. For a REJECTED entry "Error, rejected entries can be changed under option 6 in the main menu." is shown.
- Edge cases: the new values break a rule (for example break too short) → the rule is shown and the old values are kept. An entry number that is not in her list → "No such entry found.", text instead of a number → "Please input a valid number". No entries at all → "Error, no entries found." and back to the menu.

#### US9 – Delete a pending entry (Matteo)

As a worker, I want to remove an incorrect pending entry so that my timesheet stays accurate.

Acceptance criteria

- The worker sees a numbered list of all her own entries and types a number (0 = cancel). Only a PENDING entry can be deleted, after a y/n confirmation.
- The entry is removed from the list and from the file.

Given-When-Then (with the demo data in `data/`)

- Given Anna's pending entry no. 35 (2026-12-15), when she chooses delete and confirms with `y`, then "Deleted" is shown and the entry is gone from her timesheet and from `timesheet.csv`.
- Given the same entry, when she answers `n`, then "Nothing has been deleted." is shown and nothing is removed.
- Edge cases: an APPROVED or REJECTED entry → "Please choose a PENDING entry." and the list is shown again. Entry number not in her list → "No such entry found." Any answer other than y or n → "Please input either y or n." and asked again. No entries at all → "Error, no entries found." and back to the menu.

### Worker overview (`overview.py`)

#### US2 – My monthly balance (Robert)

As a worker, I want to see my required hours, approved hours and plus/minus balance for a month so that I know whether I am ahead or behind and can correct it.

Acceptance criteria

- The prompt is `Month (YYYY-MM, Enter = this month):`. Enter uses the current month; a wrong format prints `use YYYY-MM` and asks again (also `2026-1`, which would otherwise match October to December).
- The app prints `Balance for <month>`, then `Required:`, `Approved:` and `Balance:` with two decimals (balance with a sign), and `Pending: … (not yet counted)`. Required and approved hours follow the working-time rules; the balance is approved − required.
- A balance above +30.00 h prints `Warning: surplus above +30 h`.

Given-When-Then (with the demo data in `data/`)

- Given November 2026 has 21 working days and Ben has 199.50 approved hours, when he opens 2026-11, then `Required: 168.00 h`, `Approved: 199.50 h`, `Balance:  +31.50 h` and `Warning: surplus above +30 h` are shown.
- Given Anna has one VACATION day on 2026-11-27 and 164.00 approved hours, when she opens 2026-11, then required is 160.00 and the balance is +4.00.
- Edge cases: no approved entries → `Approved: 0.00 h`, balance = −required. Month typed as `10/2026` → `use YYYY-MM`. A month in the future → required hours are shown, approved 0.00.

#### US4 – Filter my timesheet (Robert)

As a worker, I want to filter my timesheet by date range and status so that I can find specific entries quickly.

Acceptance criteria

- The app prints `Dates as YYYY-MM-DD, press Enter for no limit.`, then asks `From date:` and `To date:` (both optional) and `Status (ALL, PENDING, APPROVED, REJECTED):` (small letters are accepted).
- Only the worker's own entries are shown, sorted by date, one row per entry, e.g. `2026-10-08  08:00-16:30  break 30 min  8.00 h  APPROVED`.

Given-When-Then (with the demo data in `data/`)

- Given Anna has entries on 2026-10-01, 2026-10-08 and 2026-10-15, when she filters from 2026-10-05 to 2026-10-10 with `ALL`, then only the entry of 2026-10-08 is listed.
- Given the status filter APPROVED, when she applies it, then only approved entries are listed.
- Edge cases: a wrong date such as `14.10.2026` → `wrong format, use YYYY-MM-DD`. "From" after "to" → `from date must not be after to date`, both dates are asked again. No matching entry → `no entries found`. Unknown status → `unknown status, use ALL, PENDING, APPROVED or REJECTED`, asked again. Empty from or to → no limit on that side.

#### US8 – Fix rejected entries (Robert)

As a worker, I want to see my rejected entries with the manager's reason so that I can correct them and submit them again.

Acceptance criteria

- A numbered list of the worker's REJECTED entries, sorted by date, each with the reason, e.g. `1  2026-10-13  09:00-17:00  break 15 min  reason: break too short`.
- `Which entry do you want to fix? (1-n, 0 = cancel):` – `0` prints `nothing changed`; any other wrong answer prints `please type a number from 0 to n`.
- Date, start, end and break are asked again with the questions of US1/US5 (Enter keeps the old value); the comment is kept. The corrected entry has to pass the same entry checks as US1; then it goes back to PENDING, the reason is cleared, the hours are recalculated and it appears in the manager's pending list again (`entry corrected and sent again, status: PENDING`).

Given-When-Then (with the demo data in `data/`)

- Given Anna's entry of 2026-10-13 was rejected with "break too short", when she opens rejected entries, then the entry and the reason are shown; when she sets the break to 30 and resubmits, then the status is PENDING and Carla sees it under pending entries.
- Given Anna has no rejected entries, then `no rejected entries` is shown.
- Edge cases: the corrected entry still breaks a rule → the rule is shown (e.g. `9.50 h worked needs at least 60 min break`), then `the entry stays REJECTED`, and nothing is changed.

### Login and review (`review.py`)

#### US7 – Login (Leroy)

As a member of the organisation, I want to log in with my user ID and password so that only I can see and change my entries and the manager functions stay restricted to managers.

Acceptance criteria

- User ID, role and password come from `users.csv`. Nothing else is shown before the login succeeds.
- Workers get the worker menu, managers the manager menu. Every list and report of a worker is limited to that worker.
- After three failed attempts the program ends.

Given-When-Then

- Given `users.csv` contains anna (WORKER) and carla (MANAGER), when anna enters her correct password, then the worker menu is shown and all lists contain only Anna's entries.
- Given carla enters her correct password, then the manager menu is shown.
- Given a wrong user ID or a wrong password, when the login is checked, then "login failed" is shown without saying which of the two was wrong, and the login is asked again.
- Edge cases: third failed attempt → "Too many attempts", the program ends. Empty input counts as a failed attempt ("login failed"). Missing `users.csv` → a clear error message instead of a crash.

#### US10 – View pending entries (Leroy)

As a manager, I want to see all pending time entries so that I know what needs my review.

Acceptance criteria

- Only PENDING entries of all workers, sorted by date, with a number to select them.
- Columns: no., worker, date, start, end, break, hours, comment.

Given-When-Then

- Given 2 pending, 1 approved and 1 rejected entries, when Carla opens pending entries, then exactly 2 rows are listed with aligned columns.
- Given no pending entries, then "nothing to review" is shown.
- Edge cases: an entry without a comment shows an empty comment column, not `None`.

#### US11 – Approve or reject an entry (Ahmed)

As a manager, I want to approve or reject a pending entry, with a reason when rejecting, so that only reviewed time is counted and the worker knows what to fix.

Acceptance criteria

- Enter `0` at the entry prompt to return to the manager menu. Choose `a` or `A` to approve, or `r` or `R` to reject with a non-empty reason.
- The new status and the reason are saved. Only APPROVED entries count in reports.

Given-When-Then

- Given pending entry no. 2, when Carla chooses `a`, the app displays `entry approved`, saves the APPROVED status, and counts the hours in the team overview.
- Given pending entry no. 2, when Carla chooses `r` and types "break too short", the app displays `entry rejected`, saves the REJECTED status and reason, and shows the reason to Anna under rejected entries.
- Given the manager enters an invalid entry number, the program displays "no such entry" and asks for a number again.
- Edge cases: empty reason → asked again, the entry stays PENDING. Input other than a or r → asked again.

### Reports and absences (`reports.py`)

#### US3 – Team overview (Ahmed)

As a manager, I want an overview of the approved hours per worker and for the whole team for a month so that I can do the payroll without adding up timesheets by hand.

Acceptance criteria

- One row per worker with the approved hours, then a team total. Only APPROVED entries count.
- The selected month appears above an aligned table with `Worker` and `Approved hours` columns. Hours use two decimal places.

Given-When-Then

- Given in October Anna has approved entries of 8.00 and 7.50 h and Ben has 8.00 h approved and 4.00 h pending, when Carla opens the team overview for 2026-10, then Anna 15.50, Ben 8.00 and team total 23.50 are shown.
- Given no approved entries in the month, then every worker shows 0.00 and "no approved hours in this month" is printed.
- Edge cases: month in the wrong format → "use YYYY-MM". A worker with only rejected entries shows 0.00.

#### US6 – Monthly overtime summary (Ahmed)

As a manager, I want a monthly overtime summary per worker so that I see who is building up too much overtime or too few hours.

Acceptance criteria

- The summary lists each worker by name and shows their required hours, approved hours and balance for the chosen month, followed by the team balance. All hour values use two decimal places.
- Pressing Enter at the month prompt uses the current month. Entering a valid `YYYY-MM` uses that month.
- Workers above +30.00 h are flagged. The balance comes from the same function as in US2.

Given-When-Then

- Given for 2026-10 Anna has required 176.00 and approved 190.00 and Ben has required 176.00 and approved 160.00, when Carla opens the summary, then Anna +14.00, Ben −16.00 and team −2.00 are shown.
- Given Ben's balance is +32.00, then the line "surplus above +30 h" is printed under his row.
- Edge cases: a worker with absence days has reduced required hours. A month without entries → every balance equals −required.
- Given the manager enters a month outside `01`–`12` or uses a different format, the program displays `use YYYY-MM` and asks again.

#### US12 – Record absences (Leroy)

As a manager, I want to record absences (vacation, sick day, public holiday) for a worker so that required hours and balances are correct on days nobody is expected to work.

Acceptance criteria

- Inputs: worker, date, type (VACATION, SICK, HOLIDAY). Stored in `absences.csv`.
- Each absence day reduces that worker's required hours of its month by 8.00.
- `0` cancels at each of the three questions: the program prints `absence cancelled` and nothing is saved.

Given-When-Then

- Given Carla records anna, 2026-10-16, VACATION, when she saves, then the row is in `absences.csv` and Anna's required hours for October drop from 176.00 to 168.00.
- Given type `party`, when she saves, then it is rejected and the three allowed types are listed.
- Edge cases: a Saturday or Sunday → "absences only on working days". A second absence for the same worker and date → "already recorded". Unknown worker → "unknown user". A date with an existing time entry → "hours were logged on that day".

## Responsibilities

The code is divided by files, one file per feature area. Every user story has one owner, who implements it and commits under their own GitHub account.

| File | Owner | Content |
|---|---|---|
| `timesheet.py` | Matteo | US1 log a working day, US5 edit, US9 delete |
| `overview.py` | Robert | US2 monthly balance, US4 filter, US8 fix rejected entries |
| `review.py` | Leroy, Ahmed | US7 login, US10 pending entries (Leroy); US11 approve or reject (Ahmed) |
| `reports.py` | Ahmed, Leroy | US3 team overview, US6 overtime summary (Ahmed); US12 absences (Leroy) |

Shared files are used by everyone and are not counted as user stories. Each has a maintainer who merges changes to it; if you need something in a shared file, write it in the group chat first.

| File | Maintainer | Content |
|---|---|---|
| `main.py` | Matteo | Start, menus, calls the functions of the four feature files |
| `time_logic.py` | Matteo | Constants, worked-hours calculation, entry checks, required hours and balance |
| `storage.py` | Matteo | Reading and writing the three CSV files |
| `README.md`, `TASKS.md` | everyone | Documentation and task board |

Definition of done for a user story: acceptance criteria met, runs without errors, the owner can explain every line, integrated in `main.py`, tested by one teammate, committed with a meaningful message.

## Program structure and how to run

```text
Programming-Foundations-Project-1/
|-- main.py          start here: login, menus
|-- time_logic.py    constants, calculations, checks (shared)
|-- storage.py       CSV read and write (shared)
|-- timesheet.py     Matteo  US1 US5 US9
|-- overview.py      Robert  US2 US4 US8
|-- review.py        Leroy   US7 US10, Ahmed US11
|-- reports.py       Ahmed   US3 US6, Leroy US12
|-- data/
|   |-- users.csv
|   |-- timesheet.csv
|   `-- absences.csv
|-- docs/            demo script, study notes
|-- README.md
`-- TASKS.md
```

Program flow: start → login (US7) → worker menu or manager menu → chosen action asks for input, calls the calculation and check functions, saves to CSV, prints the result → back to the menu → exit.

Run it with Python 3.13 or newer from the project folder, no extra packages needed:

```bash
python main.py
```

Test users in `data/users.csv`: `anna` and `ben` (workers), `carla` (manager); the passwords are in the file.

## Demo data and live demo

`data/` contains demo data for the presentation: 69 entries from October to December 2026. The step-by-step live demo with the exact inputs and outputs is in [docs/demo-script.md](docs/demo-script.md).

| Month | What it shows |
|---|---|
| October 2026 | Pilot phase with a few entries; Anna's 2026-10-13 is REJECTED ("break too short") |
| November 2026 | A full month, all approved: Anna +4.00 h (one VACATION day), Ben +31.50 h (surplus warning) |
| December 2026 | The current month: approved until 11 Dec, PENDING on 14 and 15 Dec, one more REJECTED entry; 16 Dec is free for logging a new day |

- Always start the app **from the project folder** (`cd Programming-Foundations-Project-1`): `storage.py` looks for `data/` in the current folder.
- Run `git restore data/` before and after a test run, because the app saves every change to the CSV files.
- The first Given-When-Then example of US1 and the Given-When-Then numbers of US2, US4, US5, US8 and US9 match this data. Other examples in this README are illustrative and can use other numbers.

## Testing

| What | How | Result (6 Dec 2026) |
|---|---|---|
| `overview.py` (US2, US4, US8) | `python overview.py` runs 6 tests with 11 `assert` statements, based on the README examples (filter, sorting, pending hours, balance −6.00, the US8 entry check and resubmitting) | `all 6 tests passed` |
| `time_logic.py` (shared rules) | `python time_logic.py` runs 14 tests with 48 `assert` statements: date, time and month formats, hours, minimum break, working days, required hours, balance, and every entry check | `all 14 tests passed` |
| All 12 user stories | the live demo script [docs/demo-script.md](docs/demo-script.md), typed into `python main.py` with the demo data | every step as expected |
| US3, US6, US11 | manual tests, documented in Ahmed's [learning record](docs/study/README.md) | see there |

## Use of AI

- We used AI assistants (Claude; Ahmed also used Codex, as his [learning record](docs/study/README.md) says).
- We used them for drafting this README, the console code skeleton of 14 October, reviewing the code against the acceptance criteria, some fixes and the final consistency check.
- Many commits made with Claude's help carry a `Co-Authored-By` line in the git history; Codex does not add one.
- Every team member has read, tested and can explain the code of their own user stories.

## Task board

Who does what and by when: [TASKS.md](TASKS.md).
