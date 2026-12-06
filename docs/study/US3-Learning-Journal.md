# US3 learning journal · Team overview

Ahmed Holiel · FHNW Programming Foundations · Time Tracker, Team B

## 1. Turn the story into a calculation

I started by asking how many approved hours each worker logged in the selected month. I traced one worker’s subtotal first, then added the worker subtotals to get the team total. My first report implementation is in the project history. [Initial US3 commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/5e0d50c)

## 2. Work through a small set of entries

For October 2026, I used Anna’s approved entries of 8.00 and 7.50 hours and Ben’s approved entry of 8.00 hours. Ben also had a pending 4.00-hour entry. The expected result was **15.50 for Anna, 8.00 for Ben, and 23.50 for the team**. This exercise connects **Session 4, Control Structures I**, to the rule that the worker, month, and approval status must all match for an entry to count. It also applies **Session 5, Loops**, to building a subtotal and a running team total.

## 3. Reproduce the month-input bug

The practice version accepted `abcd-ef` because it checked whether the text had seven characters and a dash in the right position. It then printed zero totals. When the practice script called the team report with the same input, the date parser rejected it and the program printed `use YYYY-MM`. The exercise showed why a format check needs both the expected text layout and a valid calendar month. [Input validation commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/f1ab78e)

## 4. Reuse the calculation and improve the output

The team version now calls `approved_hours()` for each worker. That helper also supplies the approved hours used by US6. The report adds the returned subtotal to the team total and formats the result for display. This connects **Session 7, Functions**, to the distinction between returning a numeric result and printing it. After the fix list, the report also shows the selected month and column headings. [Shared calculation](../../time_logic.py#L116) · [US3 report](../../reports.py#L16) · [Fix-list commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/bfa7a26)

## 5. Verify the result

The manager-menu checks confirmed the 23.50-hour total and zero totals for a month with no approved entries. A long worker name checked that the heading and numbers still lined up. A separate US11 test approved an 8.00-hour entry and then ran US3 to confirm those hours appeared in the report. US3 now shares US6’s month prompt. Enter selects the current month, and invalid input prints `use YYYY-MM` before asking again. These checks apply the representative and edge-case testing examples from **Session 7, Testing and Debugging**. [Fix-list verification](README.md#fix-list-follow-up)
