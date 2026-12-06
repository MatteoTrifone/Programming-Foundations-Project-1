# US11 learning journal · Approve or reject an entry

Ahmed Holiel · FHNW Programming Foundations · Time Tracker, Team B

## 1. Read Leroy’s review flow

I practised with US11, which Leroy Omokhuale originally implemented. I followed one entry from the pending list to a decision and then to the stored timesheet. The program displays the pending rows in date order. The first displayed number is `1`, so the selected list index is `number - 1`. This connects **Session 6, Lists and Dictionaries**, to the difference between a row’s position in a list and fields such as `status` and `reason` inside the row. [Leroy’s initial US11 commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/2fb0030)

## 2. Reproduce two input failures

The early practice script converted the input directly to an integer. `abc` caused a `ValueError`, and `99` tried to select a row outside the test list. When the practice script used the team review function, `abc` printed `no such entry` and the program asked again. The two examples showed that numeric conversion and a range check solve different problems. This applies **Session 5, Loops**, to retrying input and **Session 8, Files and Exceptions**, to handling conversion errors. [Earlier validation changes](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/f1ab78e)

## 3. Trace the fix-list changes

The review accepts `0` to cancel. It trims and lowercases the decision, so uppercase `A` and `R` work. A separate helper keeps asking when the rejection reason contains only spaces. Approval prints `entry approved`, and rejection prints `entry rejected`. The entry prompt now uses `isdecimal()` to reject `²` and catches `ValueError` if `int()` still fails, for example when someone pastes a very long number. Both cases print `no such entry` and ask again. [Selection and review code](../../review.py#L111) · [Earlier fix-list commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/bfa7a26)

## 4. Follow the change from memory to CSV

The review updates a dictionary in memory. After the review function returns, the manager menu calls `save_entries()`. That function writes the records with `csv.DictWriter`. This connects **Session 9, Structured Data**, to why reopening the CSV is a stronger check than reading the confirmation alone. [Manager menu](../../main.py#L74) · [CSV writer](../../storage.py#L30)

## 5. Verify both the saved decision and its effect on US3

The final manager-menu checks confirmed that cancelling preserved the pending status, invalid entry numbers prompted again, and a whitespace-only reason was rejected. The test reopened a temporary CSV and verified the approved and rejected statuses and the saved reason. In a follow-up US3 run, Anna’s approved **8.00 h** appeared in the team total, while Ben’s rejected **4.00 h** stayed out. [Team and AI contributions](README.md#contributions)

## How one approval affects both reports

When the manager approves Anna’s 8-hour entry in US11, the app changes its status from `PENDING` to `APPROVED` and saves it. The confirmation tells the manager what happened, and US3 checks the entry’s status when it adds up her hours. If Anna already had 160 approved hours, US3 now shows 168. With 168 required hours, her US6 balance goes from −8 hours to zero.
