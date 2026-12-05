# US6 learning journal · Monthly overtime summary

Ahmed Holiel · FHNW Programming Foundations · Time Tracker, Team B

## 1. Trace the balance on paper

I started with the train study sheet. For October 2026, I used 22 weekdays at eight hours each to get 176 required hours. With 190 approved hours, Anna had a `+14.00 h` balance. With 160 approved hours, Ben had `-16.00 h`. Adding the two worker balances gave a team balance of `-2.00 h`. Writing the figures out helped me see that the team accumulator belongs outside the worker loop. [Train study sheet](US6_train_study_sheet.pdf) · [Initial US6 commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/aa5b179)

## 2. Follow the result through the functions

I traced how `calculate_balance()` counts absences, gets the worker’s approved hours, and returns a dictionary with `required`, `approved`, and `balance`. The report reads those keys for display and adds the numeric balance to the team total. This applies **Session 6, Dictionaries**, to passing related results by name, and **Session 7, Functions**, to sharing the same calculation between the US2 worker view and the US6 manager view. [Balance calculation](../../time_logic.py#L120) · [US6 report](../../reports.py#L37)

## 3. Compare the month prompts

Robert pointed out that US2 accepted Enter for the current month while US6 still required a typed month. The practice version tried a separate retry loop with a current-month default. The team version then imported Robert’s `ask_month()`, so both views use the same rule. The prompt applies **Session 5, Loops** by repeating after invalid input and returning when the user presses Enter or types a valid month. [Robert’s US2 update](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/f4d59cc) · [Shared prompt](../../overview.py#L141)

## 4. Test the boundary and the effect of an absence

The final checks used a second fixture. At 206 approved and 176 required hours, Anna’s balance was **+30.00 h** and the warning did not appear. One recorded absence reduced required hours to 168, making the balance **+38.00 h** and triggering the warning. This connects **Session 4, Control Structures I**, to the strict `>` comparison and **Session 7, Testing and Debugging**, to testing both the threshold and a value above it. [Fix-list verification](README.md#fix-list-follow-up) · [US6 lecture guide](US6-Monthly-Overtime-Lecture-Guide.pdf)

## 5. Check the complete manager flow

The manager-menu test tried an invalid `2026-13`, Enter to select the current month, and a valid typed month. It checked the worker figures and team balance. The team prompt also checks that the typed month has seven characters, which rejects a one-digit month such as `2026-1`. [Original practice record](US6-Work-Trail.pdf) · [US6 refactor commit](https://github.com/MatteoTrifone/Programming-Foundations-Project-1/commit/dc8b385)
