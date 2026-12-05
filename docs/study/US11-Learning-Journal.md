# US11 learning journal · Approve or reject an entry

Ahmed Holiel · FHNW Programming Foundations · Time Tracker, Team B

## 1. Read Leroy’s review flow

I practised with US11, which Leroy Omokhuale originally implemented. I followed one entry from the pending list to a decision and then to the stored timesheet. The program displays the pending rows in date order. The first displayed number is `1`, so the selected list index is `number - 1`. This connects **Session 6, Lists and Dictionaries**, to the difference between a row’s position in a list and fields such as `status` and `reason` inside the row. [Leroy’s initial US11 commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/2fb0030)

## 2. Reproduce two input failures

The early practice script converted the input directly to an integer. `abc` caused a `ValueError`, and `99` tried to select a row outside the test list. When the practice script used the team review function, `abc` printed `no such entry` and the program asked again. The two examples showed that numeric conversion and a range check solve different problems. This applies **Session 5, Loops**, to retrying input and **Session 8, Files and Exceptions**, to handling conversion errors. [Practice record](US6-Work-Trail.pdf) · [Earlier validation changes](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/f1ab78e)

## 3. Trace the fix-list changes

The review now accepts `0` at the entry prompt to return to the manager menu. It trims and lowercases the decision, so uppercase `A` and `R` work. A separate helper keeps asking when the rejection reason contains only spaces. Approval prints `entry approved`, and rejection prints `entry rejected`. With separate input helpers, I can trace what each function returns before the review code updates the entry. [Selection and review code](../../review.py#L89) · [Fix-list commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/bfa7a26)

## 4. Follow the change from memory to CSV

The review updates a dictionary in memory. After the review function returns, the manager menu calls `save_entries()`. That function writes the records with `csv.DictWriter`. This connects **Session 9, Structured Data**, to why reopening the CSV is a stronger check than reading the confirmation alone. [Manager menu](../../main.py#L74) · [CSV writer](../../storage.py#L30)

## 5. Verify both the saved decision and its effect on US3

The final manager-menu checks confirmed that cancelling preserved the pending status, invalid entry numbers prompted again, and a whitespace-only reason was rejected. The test reopened a temporary CSV and verified the approved and rejected statuses and the saved reason. In a follow-up US3 run, Anna’s approved **8.00 h** appeared in the team total, while Ben’s rejected **4.00 h** stayed out. [US11 lecture guide](US11-Approve-or-Reject-Lecture-Guide.pdf) · [Team and AI contributions](README.md#contributions)
