"""Worker overview (Robert): US4, US2 and US8.

main.py calls one function per user story, always with the shared
lists and the logged-in user:

    US4 filter my timesheet   -> filter_timesheet()      (menu 4)
    US2 my monthly balance    -> show_monthly_balance()  (menu 5)
    US8 fix rejected entries  -> fix_rejected_entries()  (menu 6)

Only the logged-in user's own entries are ever shown.
Run "python overview.py" to run the tests at the bottom.
"""

import datetime

import time_logic
import timesheet


# ---------- US4 - Filter my timesheet (worker menu 4) ----------
# Flow: ask dates -> ask status -> filter -> sort -> print
# filter_entries() and sort_by_date() are also used by US8.

def ask_optional_date(prompt):
    """Ask until the input is "" (no limit) or a valid date."""
    while True:
        text = input(prompt).strip()
        if text == "":
            return ""
        if time_logic.is_valid_date(text):
            return text
        print("wrong format, use YYYY-MM-DD")


def ask_status():
    """Ask until the status is ALL, PENDING, APPROVED or REJECTED."""
    allowed = ["ALL", "PENDING", "APPROVED", "REJECTED"]
    while True:
        text = input("Status (ALL, PENDING, APPROVED, REJECTED): ")
        status = text.strip().upper()
        if status in allowed:
            return status
        print("unknown status, use ALL, PENDING, APPROVED or REJECTED")


def filter_entries(entries, user_id, from_date, to_date, status):
    """Return a new list with the entries that pass all four rules.

    from_date and to_date can be "" (no limit), status can be "ALL".
    """
    found = []
    for entry in entries:
        keep = True

        # rule 1: only the user's own entries
        if entry["user_id"] != user_id:
            keep = False

        # rule 2: not before the from date
        if from_date != "" and entry["date"] < from_date:
            keep = False

        # rule 3: not after the to date
        if to_date != "" and entry["date"] > to_date:
            keep = False

        # rule 4: only the chosen status
        if status != "ALL" and entry["status"] != status:
            keep = False

        if keep == True:
            found.append(entry)
    return found


def sort_by_date(entries):
    """Return the entries in a new list, oldest date first."""
    # sorted() can sort the date texts, but not the dictionaries.
    # So: 1. collect the dates, 2. sort them, 3. pick the entries.
    dates = []
    for entry in entries:
        if entry["date"] not in dates:
            dates.append(entry["date"])

    dates = sorted(dates)

    sorted_entries = []
    for date in dates:
        for entry in entries:
            if entry["date"] == date:
                sorted_entries.append(entry)
    return sorted_entries


def print_entries(entries):
    """Print one row per entry: date, times, break, hours, status."""
    for entry in entries:
        date = entry["date"]
        start = entry["start_time"]
        end = entry["end_time"]
        break_minutes = entry["break_minutes"]
        # the CSV gives text; :.2f needs a number
        hours = float(entry["total_hours"])
        status = entry["status"]
        row = f"{date}  {start}-{end}  break {break_minutes} min"
        row = row + f"  {hours:.2f} h  {status}"
        print(row)


def filter_timesheet(entries, current_user):
    """US4 - list my entries, filtered by date range and status."""
    print("Dates as YYYY-MM-DD, press Enter for no limit.")
    while True:
        from_date = ask_optional_date("From date: ")
        to_date = ask_optional_date("To date: ")
        if from_date != "" and to_date != "" and from_date > to_date:
            print("from date must not be after to date")
        else:
            break
    status = ask_status()

    user_id = current_user["user_id"]
    found = filter_entries(entries, user_id, from_date, to_date, status)

    if len(found) == 0:
        print("no entries found")
    else:
        sorted_entries = sort_by_date(found)
        print_entries(sorted_entries)


# ---------- US2 - My monthly balance (worker menu 5) ----------
# Flow: ask month -> calculate (Matteo) + pending hours -> print

def current_month():
    """Return this month as text, e.g. "2026-12"."""
    today = datetime.date.today()
    return today.strftime(time_logic.MONTH_FORMAT)


def ask_month():
    """Ask until the input is "" (this month) or a valid month."""
    while True:
        month = input("Month (YYYY-MM, Enter = this month): ").strip()
        if month == "":
            return current_month()
        # is_valid_month also accepts "2026-1", so check the length too
        if len(month) == 7 and time_logic.is_valid_month(month):
            return month
        print("use YYYY-MM")


def pending_hours(entries, user_id, month):
    """Add up the hours of the user's PENDING entries in the month."""
    total = 0.0
    for entry in entries:
        keep = True
        if entry["user_id"] != user_id:
            keep = False
        if entry["status"] != "PENDING":
            keep = False
        # "2026-10-08" starts with "2026-10", so it is in that month
        if entry["date"].startswith(month) == False:
            keep = False
        if keep == True:
            hours = float(entry["total_hours"])
            total = total + hours
    return total


def print_balance(month, result, pending):
    """Print the hours of one month and a warning above +30 h."""
    required_text = time_logic.format_hours(result["required"])
    approved_text = time_logic.format_hours(result["approved"])
    balance_text = time_logic.format_balance(result["balance"])
    pending_text = time_logic.format_hours(pending)

    print(f"Balance for {month}")
    print(f"Required: {required_text}")
    print(f"Approved: {approved_text}")
    print(f"Balance:  {balance_text}")
    print(f"Pending:  {pending_text} (not yet counted)")
    if result["balance"] > time_logic.SURPLUS_WARNING:
        print("Warning: surplus above +30 h")


def show_monthly_balance(entries, absences, current_user):
    """US2 - show required, approved and balance hours of a month."""
    month = ask_month()
    user_id = current_user["user_id"]

    # the same calculation as the manager's overtime summary (US6)
    result = time_logic.calculate_balance(entries, absences, user_id, month)
    pending = pending_hours(entries, user_id, month)

    print_balance(month, result, pending)


# ---------- US8 - Fix rejected entries (worker menu 6) ----------
# Flow: list my rejected entries -> choose one -> ask new values
#       -> check (Matteo) -> PENDING again, or it stays REJECTED

def print_rejected_entries(rejected):
    """Print the rejected entries with a number and the reason."""
    number = 1
    for entry in rejected:
        date = entry["date"]
        start = entry["start_time"]
        end = entry["end_time"]
        break_minutes = entry["break_minutes"]
        reason = entry["reason"]
        row = f"{number}  {date}  {start}-{end}  break {break_minutes} min"
        row = row + f"  reason: {reason}"
        print(row)
        number = number + 1


def ask_entry_number(count):
    """Ask until the answer is 0 (cancel) or a number 1 to count."""
    # input() gives text, so the allowed answers are texts too
    allowed = ["0"]
    for number in range(1, count + 1):
        allowed.append(str(number))

    while True:
        prompt = f"Which entry do you want to fix? (1-{count}, 0 = cancel): "
        answer = input(prompt).strip()
        if answer in allowed:
            return int(answer)
        print(f"please type a number from 0 to {count}")


def resubmit_entry(entry, new_date, new_start, new_end, new_break):
    """Write the new values into the entry and set it to PENDING."""
    new_hours = time_logic.calculate_total_hours(new_start, new_end, new_break)

    # as text, like the values that come from the CSV file
    entry["date"] = new_date
    entry["start_time"] = new_start
    entry["end_time"] = new_end
    entry["break_minutes"] = str(new_break)
    entry["total_hours"] = str(new_hours)
    entry["status"] = "PENDING"
    entry["reason"] = ""


def correct_entry(entries, entry, user_id):
    """Ask for the new values; resubmit the entry if they pass."""
    # Matteo's questions from US1/US5: Enter keeps the old value
    new_date = timesheet.ask_date(entry["date"])
    new_start = timesheet.ask_start_time(entry["start_time"])
    new_end = timesheet.ask_end_time(entry["end_time"])
    new_break = timesheet.ask_break(entry["break_minutes"])

    # Matteo's rule checks. With the entry_id, the entry does not
    # count as its own duplicate date.
    entry_id = entry["entry_id"]
    problem = time_logic.check_full_entry(new_date, new_start, new_end,
                                          new_break, entries, user_id,
                                          entry_id)

    if problem != "":
        print(problem)
        print("the entry stays REJECTED")
    else:
        resubmit_entry(entry, new_date, new_start, new_end, new_break)
        print("entry corrected and sent again, status: PENDING")


def fix_rejected_entries(entries, current_user):
    """US8 - show my REJECTED entries, correct one, resubmit it."""
    user_id = current_user["user_id"]
    found = filter_entries(entries, user_id, "", "", "REJECTED")
    rejected = sort_by_date(found)
    count = len(rejected)

    if count == 0:
        print("no rejected entries")
    else:
        print_rejected_entries(rejected)
        number = ask_entry_number(count)
        if number == 0:
            print("nothing changed")
        else:
            # the list on screen starts at 1, list indexes at 0
            entry = rejected[number - 1]
            correct_entry(entries, entry, user_id)


# ---------- Tests: run "python overview.py" ----------

if __name__ == "__main__":
    # US4: three entries of Anna and one of Ben
    test_entries = [
        {"user_id": "anna", "date": "2026-10-15", "status": "REJECTED"},
        {"user_id": "anna", "date": "2026-10-01", "status": "APPROVED"},
        {"user_id": "anna", "date": "2026-10-08", "status": "PENDING"},
        {"user_id": "ben", "date": "2026-10-08", "status": "APPROVED"},
    ]

    # Test 1 - README example: 10-05 to 10-10 -> only Anna's 10-08
    found = filter_entries(test_entries, "anna", "2026-10-05",
                           "2026-10-10", "ALL")
    assert len(found) == 1
    assert found[0]["date"] == "2026-10-08"

    # Test 2 - sorting: oldest date first
    found = filter_entries(test_entries, "anna", "", "", "ALL")
    sorted_entries = sort_by_date(found)
    assert sorted_entries[0]["date"] == "2026-10-01"
    assert sorted_entries[2]["date"] == "2026-10-15"

    # US2: Anna has 170 approved and 8 pending hours in October
    balance_entries = [
        {"user_id": "anna", "date": "2026-10-01", "status": "APPROVED",
         "total_hours": "170.0"},
        {"user_id": "anna", "date": "2026-10-08", "status": "PENDING",
         "total_hours": "8.0"},
        {"user_id": "ben", "date": "2026-10-08", "status": "PENDING",
         "total_hours": "7.5"},
    ]

    # Test 3 - pending: only Anna's PENDING hours, not Ben's
    assert pending_hours(balance_entries, "anna", "2026-10") == 8.0

    # Test 4 - README: 22 working days, 170 approved -> -6.00
    result = time_logic.calculate_balance(balance_entries, [], "anna",
                                          "2026-10")
    assert result["required"] == 176.0
    assert result["balance"] == -6.0

    # US8: README example, rejected because of "break too short"
    rejected_entry = {"entry_id": "3", "user_id": "anna",
                      "date": "2026-10-13", "start_time": "09:00",
                      "end_time": "17:00", "break_minutes": "15",
                      "total_hours": "7.75", "comment": "",
                      "status": "REJECTED", "reason": "break too short"}
    us8_entries = [rejected_entry]

    # Test 5 - break 30 instead of 15: no problem (not its own
    # duplicate, because its entry_id "3" is skipped)
    problem = time_logic.check_full_entry("2026-10-13", "09:00", "17:00",
                                          30, us8_entries, "anna", "3")
    assert problem == ""

    # Test 6 - resubmit: PENDING, reason cleared, hours recalculated
    resubmit_entry(rejected_entry, "2026-10-13", "09:00", "17:00", 30)
    assert rejected_entry["status"] == "PENDING"
    assert rejected_entry["reason"] == ""
    assert rejected_entry["total_hours"] == "7.5"

    print("all 6 tests passed")
