"""Worker overview - Robert: US2 monthly balance, US4 filter, US8 fix rejected.

The three menu functions get the shared lists and the logged-in user. Only
the user's own entries are ever shown. US2 uses time_logic.calculate_balance().
See README for the acceptance criteria and Given-When-Then examples.
"""

from datetime import date

import time_logic
import timesheet


def is_written_correctly(text, length):
    """True if: right length, "-" at places 4 and 7, only 0-9 elsewhere.

    Use 10 for a date (2026-10-08) and 7 for a month (2026-10).
    """
    if len(text) != length:
        return False
    position = 0
    for character in text:
        if position == 4 or position == 7:
            if character != "-":
                return False
        elif character not in "0123456789":
            return False
        position = position + 1
    return True


def ask_optional_date(prompt):
    """Ask until the input is "" (no limit) or a valid YYYY-MM-DD date."""
    while True:
        text = input(prompt).strip()
        if text == "":
            return ""
        if is_written_correctly(text, 10) and time_logic.is_valid_date(text):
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
    """Return a new list with only the entries that match all filters.

    from_date and to_date can be "" (no limit), status can be "ALL".
    """
    found = []
    for entry in entries:
        keep = True

        # not my entry -> throw it out
        if entry["user_id"] != user_id:
            keep = False

        # a from date was given and the entry is before it -> throw it out
        if from_date != "" and entry["date"] < from_date:
            keep = False

        # a to date was given and the entry is after it -> throw it out
        if to_date != "" and entry["date"] > to_date:
            keep = False

        # a status was chosen and the entry has another status -> throw it out
        if status != "ALL" and entry["status"] != status:
            keep = False

        if keep == True:
            found.append(entry)
    return found


def sort_by_date(entries):
    """Return a new list with the entries sorted by date (oldest first)."""
    # 1. collect every date once
    dates = []
    for entry in entries:
        if entry["date"] not in dates:
            dates.append(entry["date"])

    # 2. sort the dates (YYYY-MM-DD text sorts in the right order)
    dates = sorted(dates)

    # 3. go through the dates in order and pick the entries of each date
    sorted_entries = []
    for date in dates:
        for entry in entries:
            if entry["date"] == date:
                sorted_entries.append(entry)
    return sorted_entries


def print_entries(entries):
    """Print one row per entry: date, start, end, break, hours, status."""
    for entry in entries:
        date = entry["date"]
        start = entry["start_time"]
        end = entry["end_time"]
        break_minutes = entry["break_minutes"]
        hours = float(entry["total_hours"])
        status = entry["status"]
        line = f"{date}  {start}-{end}  break {break_minutes} min"
        print(f"{line}  {hours:.2f} h  {status}")


def current_month():
    """Today's month as text, e.g. "2026-11"."""
    today = date.today()
    return today.strftime(time_logic.MONTH_FORMAT)


def ask_month():
    """Ask until the input is empty (= this month) or a month like 2026-10."""
    while True:
        month = input("Month (YYYY-MM, Enter = this month): ").strip()
        if month == "":
            return current_month()
        if is_written_correctly(month, 7) and time_logic.is_valid_month(month):
            return month
        print("use YYYY-MM")


def pending_hours(entries, user_id, month):
    """Add up the hours of the user's PENDING entries in the month."""
    # the month goes from day 01 to day 31 (as text, like in US4)
    first_day = month + "-01"
    last_day = month + "-31"

    # reuse the US4 filter: only my PENDING entries in this month
    pending = filter_entries(entries, user_id, first_day, last_day, "PENDING")

    # add up the hours
    total = 0.0
    for entry in pending:
        hours = float(entry["total_hours"])
        total = total + hours
    return total


def show_monthly_balance(entries, absences, current_user):
    """US2 - required, approved, balance of a month; warning above +30 h."""
    month = ask_month()
    user_id = current_user["user_id"]

    # Matteo's function does the maths: required, approved and balance
    result = time_logic.calculate_balance(entries, absences, user_id, month)
    required = result["required"]
    approved = result["approved"]
    balance = result["balance"]

    # pending hours are not counted yet, so I add them up myself
    pending = pending_hours(entries, user_id, month)

    # turn the numbers into text like "176.00 h" and "-6.00 h"
    required_text = time_logic.format_hours(required)
    approved_text = time_logic.format_hours(approved)
    balance_text = time_logic.format_balance(balance)
    pending_text = time_logic.format_hours(pending)

    print(f"Balance for {month}")
    print(f"Required: {required_text}")
    print(f"Approved: {approved_text}")
    print(f"Balance:  {balance_text}")
    print(f"Pending:  {pending_text} (not yet counted)")

    # more than +30 h -> one warning line
    if balance > time_logic.SURPLUS_WARNING:
        print("Warning: surplus above +30 h")


def filter_timesheet(entries, current_user):
    """US4 - list the user's entries filtered by date range and status."""
    from_prompt = "From date (YYYY-MM-DD, Enter = no limit): "
    to_prompt = "To date (YYYY-MM-DD, Enter = no limit): "
    while True:
        from_date = ask_optional_date(from_prompt)
        to_date = ask_optional_date(to_prompt)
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


def print_rejected_entries(rejected):
    """Print the rejected entries with a number and the manager's reason."""
    number = 1
    for entry in rejected:
        date = entry["date"]
        start = entry["start_time"]
        end = entry["end_time"]
        break_minutes = entry["break_minutes"]
        reason = entry["reason"]
        line = f"{number}  {date}  {start}-{end}  break {break_minutes} min"
        print(f"{line}  reason: {reason}")
        number = number + 1


def ask_entry_number(count):
    """Ask until the answer is 0 (cancel) or a number from 1 to count."""
    # all allowed answers as text: "0", "1", "2", ...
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
    """Write the corrected values into the entry, send it back as PENDING."""
    new_hours = time_logic.calculate_total_hours(new_start, new_end, new_break)

    # store everything as text, like the values that come from the CSV
    entry["date"] = new_date
    entry["start_time"] = new_start
    entry["end_time"] = new_end
    entry["break_minutes"] = str(new_break)
    entry["total_hours"] = str(new_hours)
    entry["status"] = "PENDING"
    entry["reason"] = ""


def correct_entry(entries, entry, user_id):
    """Ask for the corrected values, check them, resubmit if they are fine."""
    # Matteo's questions from US1/US5: Enter keeps the old value
    new_date = timesheet.ask_date(entry["date"])
    new_start = timesheet.ask_start_time(entry["start_time"])
    new_end = timesheet.ask_end_time(entry["end_time"])
    new_break = timesheet.ask_break(entry["break_minutes"])

    # Matteo's date question also accepts e.g. "2026-10- 8", so check it myself
    if is_written_correctly(new_date, 10) == False:
        message = "wrong format, use YYYY-MM-DD"
    else:
        # Matteo's entry checks, the same as for a new entry
        # (entry_id is given so the entry doesn't count as its own duplicate)
        entry_id = entry["entry_id"]
        message = time_logic.check_full_entry(new_date, new_start, new_end,
                                              new_break, entries, user_id,
                                              entry_id)

    if message != "":
        print(message)
        print("the entry stays REJECTED")
    else:
        resubmit_entry(entry, new_date, new_start, new_end, new_break)
        print("entry corrected and sent again, status: PENDING")


def fix_rejected_entries(entries, current_user):
    """US8 - show REJECTED entries with the reason, correct and resubmit."""
    user_id = current_user["user_id"]

    # reuse the US4 functions: only my REJECTED entries, sorted by date
    found = filter_entries(entries, user_id, "", "", "REJECTED")
    rejected = sort_by_date(found)

    if len(rejected) == 0:
        print("no rejected entries")
    else:
        print_rejected_entries(rejected)
        count = len(rejected)
        number = ask_entry_number(count)
        if number == 0:
            print("nothing changed")
        else:
            entry = rejected[number - 1]
            correct_entry(entries, entry, user_id)


if __name__ == "__main__":
    # Quick checks for US4: run `python overview.py`
    test_entries = [
        {"user_id": "anna", "date": "2026-10-15", "status": "REJECTED"},
        {"user_id": "anna", "date": "2026-10-01", "status": "APPROVED"},
        {"user_id": "anna", "date": "2026-10-08", "status": "PENDING"},
        {"user_id": "ben", "date": "2026-10-08", "status": "APPROVED"},
    ]

    # Test 1 - README example: from 10-05 to 10-10 -> only Anna's 10-08
    found = filter_entries(test_entries, "anna", "2026-10-05", "2026-10-10",
                           "ALL")
    assert len(found) == 1
    assert found[0]["date"] == "2026-10-08"

    # Test 2 - status filter: only Anna's approved entry, not Ben's
    found = filter_entries(test_entries, "anna", "", "", "APPROVED")
    assert len(found) == 1
    assert found[0]["date"] == "2026-10-01"

    # Test 3 - from and to on the same day: that day is included
    found = filter_entries(test_entries, "anna", "2026-10-08", "2026-10-08",
                           "ALL")
    assert len(found) == 1

    # Test 4 - no limits: all three of Anna's entries
    found = filter_entries(test_entries, "anna", "", "", "ALL")
    assert len(found) == 3

    # Test 5 - nothing found: empty list
    found = filter_entries(test_entries, "anna", "2027-01-01", "", "ALL")
    assert found == []

    # Test 6 - sorting: oldest date first
    found = filter_entries(test_entries, "anna", "", "", "ALL")
    sorted_entries = sort_by_date(found)
    assert sorted_entries[0]["date"] == "2026-10-01"
    assert sorted_entries[1]["date"] == "2026-10-08"
    assert sorted_entries[2]["date"] == "2026-10-15"

    print("all US4 checks passed")

    # Quick checks for US2
    # one big approved entry instead of 22 small ones: only the sum matters
    balance_entries = [
        {"user_id": "anna", "date": "2026-10-01", "status": "APPROVED",
         "total_hours": "170.0"},
        {"user_id": "anna", "date": "2026-10-08", "status": "PENDING",
         "total_hours": "8.0"},
        {"user_id": "anna", "date": "2026-10-15", "status": "PENDING",
         "total_hours": "7.5"},
        {"user_id": "anna", "date": "2026-10-20", "status": "REJECTED",
         "total_hours": "7.75"},
        {"user_id": "anna", "date": "2026-11-02", "status": "PENDING",
         "total_hours": "8.0"},
        {"user_id": "ben", "date": "2026-10-08", "status": "PENDING",
         "total_hours": "7.5"},
    ]
    two_absences = [
        {"user_id": "anna", "date": "2026-10-12", "type": "VACATION"},
        {"user_id": "anna", "date": "2026-10-13", "type": "VACATION"},
    ]

    # Test 7 - pending: only Anna's PENDING entries in October (8.0 + 7.5)
    assert pending_hours(balance_entries, "anna", "2026-10") == 15.5

    # Test 8 - nothing pending: Anna has no entries in December
    assert pending_hours(balance_entries, "anna", "2026-12") == 0.0

    # Test 9 - README example: 22 working days, 170 approved -> -6.00
    result = time_logic.calculate_balance(balance_entries, [], "anna",
                                          "2026-10")
    assert result["required"] == 176.0
    assert result["approved"] == 170.0
    assert result["balance"] == -6.0

    # Test 10 - README example: 2 absence days -> required 160, balance +10
    result = time_logic.calculate_balance(balance_entries, two_absences,
                                          "anna", "2026-10")
    assert result["required"] == 160.0
    assert result["balance"] == 10.0

    # Test 11 - no approved entries: approved 0.00, balance = -required
    result = time_logic.calculate_balance(balance_entries, [], "anna",
                                          "2026-12")
    assert result["approved"] == 0.0
    assert result["balance"] == -result["required"]

    print("all US2 checks passed")

    # Quick checks for US8
    # README example: rejected because of "break too short"
    rejected_entry = {"entry_id": "3", "user_id": "anna",
                      "date": "2026-10-13", "start_time": "09:00",
                      "end_time": "17:00", "break_minutes": "15",
                      "total_hours": "7.75", "comment": "",
                      "status": "REJECTED", "reason": "break too short"}
    other_entry = {"entry_id": "4", "user_id": "anna",
                   "date": "2026-10-14", "start_time": "08:00",
                   "end_time": "16:30", "break_minutes": "30",
                   "total_hours": "8.0", "comment": "",
                   "status": "APPROVED", "reason": ""}
    us8_entries = [rejected_entry, other_entry]

    # Test 12 - only the REJECTED entry is in the list
    found = filter_entries(us8_entries, "anna", "", "", "REJECTED")
    assert len(found) == 1
    assert found[0]["reason"] == "break too short"

    # Test 13 - still a 15 min break: the check finds a problem
    message = time_logic.check_full_entry("2026-10-13", "09:00", "17:00", 15,
                                          us8_entries, "anna", "3")
    assert message != ""

    # Test 14 - moved to a date that already has an entry: a problem
    message = time_logic.check_full_entry("2026-10-14", "09:00", "17:00", 30,
                                          us8_entries, "anna", "3")
    assert message != ""

    # Test 15 - README example: break 30 -> no problem (not its own duplicate)
    message = time_logic.check_full_entry("2026-10-13", "09:00", "17:00", 30,
                                          us8_entries, "anna", "3")
    assert message == ""

    # Test 16 - resubmit: PENDING, reason cleared, hours recalculated
    resubmit_entry(rejected_entry, "2026-10-13", "09:00", "17:00", 30)
    assert rejected_entry["status"] == "PENDING"
    assert rejected_entry["reason"] == ""
    assert rejected_entry["break_minutes"] == "30"
    assert rejected_entry["total_hours"] == "7.5"

    # Test 17 - no rejected entries left
    found = filter_entries(us8_entries, "anna", "", "", "REJECTED")
    assert found == []

    print("all US8 checks passed")

    # Quick checks for the format fixes (after the review of 29 Nov)
    # Test 18 - correctly written date and month
    assert is_written_correctly("2026-10-08", 10) == True
    assert is_written_correctly("2026-10", 7) == True

    # Test 19 - a space or a missing 0 is rejected
    assert is_written_correctly("2026-10- 8", 10) == False
    assert is_written_correctly("2026-1", 7) == False

    # Test 20 - other characters than 0-9 and "-" are rejected
    assert is_written_correctly("2026/10", 7) == False
    assert is_written_correctly("２０２６-10", 7) == False  # wide digits

    # Test 21 - the default month (Enter) looks like YYYY-MM
    assert is_written_correctly(current_month(), 7) == True

    print("all format checks passed")
