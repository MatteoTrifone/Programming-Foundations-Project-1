# Live demo script – Wed 16 Dec 2026

Tested on 6 Dec 2026 with the demo data in `data/`. If you type exactly these inputs, you get exactly these outputs. One story from start to finish: Anna works, Carla reviews, Ben sees the result.

## Before the demo

```bash
cd Programming-Foundations-Project-1    # the app only finds data/ from the project folder
git restore data/                       # start from the demo data
python main.py
```

## The demo data

| Month | What it shows |
|---|---|
| October 2026 | Pilot phase: a few entries. Anna's 2026-10-13 is REJECTED ("break too short") |
| November 2026 | A full month, all approved. Anna +4.00 h (one VACATION day on 11-27); **Ben +31.50 h** (surplus warning) |
| December 2026 | Current month: approved until 11 Dec, PENDING on 14 and 15 Dec, Anna's 2026-12-09 REJECTED ("more than 10 hours"). **16 Dec is free** for US1 |

## A) Anna (worker)

| # | Story (who) | Type | You see |
|---|---|---|---|
| 1 | US7 login (Leroy) | `anna`, `wrong` | `login failed` |
| 2 | | `anna`, `anna123` | worker menu |
| 3 | US1 log a day (Matteo) | `1`, `2026-12-16`, `08:00`, `17:00`, `60`, `n` | summary of the new entry (saved as PENDING) |
| 4 | US5 edit (Matteo) | `2`, `35`, Enter, Enter, `17:00`, Enter, `n`, `y` | `New entry:`, then `2026-12-15  08:00-17:00  break 30 min  8.50 h  PENDING`, `Entry successfully updated.` |
| 5 | US9 delete (Matteo) | `3`, `34`, `y` | `Deleted` (the 2026-12-14 "team meeting" entry) |
| 6 | US4 filter (Robert) | `4`, `2026-12-01`, Enter, `pending` | two rows: 2026-12-15 (8.50 h) and 2026-12-16 (8.00 h), PENDING |
| 7 | US2 balance (Robert) | `5`, Enter | `Balance for 2026-12`, `Required: 176.00 h`, `Approved: 64.00 h`, `Balance:  -112.00 h`, `Pending:  16.50 h (not yet counted)` |
| 8 | US8 fix rejected (Robert) | `6` | `1  2026-10-13 … reason: break too short`, `2  2026-12-09 … reason: more than 10 hours` |
| 9 | | `2`, Enter, Enter, `18:00`, Enter | `9.50 h worked needs at least 60 min break`, `the entry stays REJECTED` |
| 10 | | `6`, `2`, Enter, Enter, `18:00`, `60` | `entry corrected and sent again, status: PENDING` |
| 11 | | `0` | `Bye!` |

## B) Carla (manager)

| # | Story (who) | Type | You see |
|---|---|---|---|
| 12 | login | start `python main.py` again, then `carla`, `carla123` | manager menu |
| 13 | US10 pending list (Leroy) | `1` | table with 5 rows; no. 1 is Anna's fixed 2026-12-09 entry (9.00 h) |
| 14 | US11 approve (Ahmed) | `2`, `1`, `a` | `entry approved` |
| 15 | US11 reject | `2`, `1`, `r`, `please split the day into two entries` | `entry rejected` (Ben's 9.50 h day, 2026-12-14) |
| 16 | US3 team overview (Ahmed) | `3`, `2026-11` | Anna 164.00, Ben 199.50, Team total 363.50 |
| 17 | US6 overtime summary (Ahmed) | `4`, `2026-11` | Ben `balance +31.50 h` + `surplus above +30 h`; `Team: +35.50 h` |
| 18 | US12 absence (Leroy) | `5`, `ben`, `2026-12-28`, `VACATION` | `Absence successfully recorded!` |
| 19 | | `0` | `Bye!` |

## C) Ben (worker), if there is time

| # | Story | Type | You see |
|---|---|---|---|
| 20 | login | start `python main.py` again, then `ben`, `ben123` | worker menu |
| 21 | US2 | `5`, `2026-11` | `Balance:  +31.50 h`, `Warning: surplus above +30 h` |
| 22 | US8 | `6` | `1  2026-12-14 … reason: please split the day into two entries`; then `0` → `nothing changed` |
| 23 | | `0` | `Bye!` |

## After the demo

```bash
git restore data/
```
