"""Time recording - Matteo: US1 log a working day, US5 edit, US9 delete.

Every function gets the shared lists and the logged-in user and changes the
lists in place. main.py saves the lists to the CSV files afterwards.
ask_date, ask_start_time, ask_end_time and ask_break are shared:
overview.py (US8) uses them too.
See README for the acceptance criteria and Given-When-Then examples.
"""

import time_logic
import storage

# separator line printed between screens (same as in main.py)
LINE_TIMESHEET = "=" * 34


def ask_date(old_date=""):
    """Ask until the date is valid; with an old_date, Enter keeps it."""
    while True:
        print(LINE_TIMESHEET)
        print("Please use format: YYYY-MM-DD")
        print(LINE_TIMESHEET)
        if old_date != "":
            print(f"Current date: {old_date} (press Enter to keep)")
        input_date = input("For which day? ").strip()

        if input_date == "" and old_date != "":
            return old_date

        if time_logic.is_valid_date(input_date):
            return input_date
        else:
            print("Please input a valid date format.")


def ask_start_time(old_start_time=""):
    """Ask until the start time is valid; Enter keeps an old value."""
    while True:
        print(LINE_TIMESHEET)
        print("Please use format: HH:MM")
        print(LINE_TIMESHEET)
        if old_start_time != "":
            print(f"Current start time: {old_start_time} "
                  "(press Enter to keep)")
        input_time = input("When did you start working? ").strip()

        if input_time == "" and old_start_time != "":
            return old_start_time

        if time_logic.is_valid_time(input_time):
            return input_time
        else:
            print("Please input a valid time format.")


def ask_end_time(old_end_time=""):
    """Ask until the end time is valid; Enter keeps an old value."""
    while True:
        print(LINE_TIMESHEET)
        if old_end_time != "":
            print(f"Current end time: {old_end_time} (press Enter to keep)")
        input_time = input("When did you finish working? ").strip()

        if input_time == "" and old_end_time != "":
            return old_end_time

        if time_logic.is_valid_time(input_time):
            return input_time
        else:
            print("Please input a valid time format.")


def ask_break(old_break=""):
    """Ask until the break is whole minutes; returns it as an int."""
    while True:
        print(LINE_TIMESHEET)
        print("Please write how many whole minutes.")
        print(LINE_TIMESHEET)
        if old_break != "":
            print(f"Current break: {old_break} min (press Enter to keep)")
        input_break = input("How long was your break? ").strip()

        if input_break == "" and old_break != "":
            return int(old_break)

        if input_break.isdecimal():
            return int(input_break)
        else:
            print("e.g. 30")


def ask_comment(old_comment=""):
    """Ask y/n for a new or changed comment; returns the comment text."""
    if old_comment == "":
        while True:
            # is_there_a_comment holds the y/n answer, not True/False
            is_there_a_comment = input(
                "Would you like to add a comment? (y/n) ").strip().lower()
            if is_there_a_comment == "y":
                comment = input("Comment: ").strip()
                print(LINE_TIMESHEET)
                return comment
            elif is_there_a_comment == "n" or is_there_a_comment == "":
                return ""
            else:
                print("Please input either y or n.")
    else:
        while True:
            is_there_a_comment = input(
                "Would you like to change the comment? (y/n) ").strip().lower()
            if is_there_a_comment == "y":
                comment = input("New comment: ").strip()
                print(LINE_TIMESHEET)
                return comment
            elif is_there_a_comment == "n" or is_there_a_comment == "":
                return old_comment
            else:
                print("Please input either y or n.")


def log_working_day(entries, current_user):
    """US1 - ask date, start, end, break, comment; check; add as PENDING."""
    date = ask_date()
    start_time = ask_start_time()
    end_time = ask_end_time()
    break_length = ask_break()  # break in whole minutes
    comment = ask_comment()
    status = "PENDING"
    reason = ""
    print(LINE_TIMESHEET)
    print(f"Date: {date}")
    print(f"Start: {start_time}")
    print(f"End: {end_time}")
    print(f"Break: {break_length}")
    print(f"Comment: {comment}")
    print(LINE_TIMESHEET)

    message = time_logic.check_full_entry(date, start_time, end_time,
                                          break_length, entries,
                                          current_user["user_id"], 0)
    if message != "":
        print(message)
        return

    entry_id = storage.next_entry_id(entries)
    worked_hours = time_logic.calculate_total_hours(start_time, end_time,
                                                    break_length)
    entries.append({"entry_id": entry_id, "user_id": current_user["user_id"],
                    "date": date, "start_time": start_time,
                    "end_time": end_time, "break_minutes": break_length,
                    "total_hours": worked_hours, "comment": comment,
                    "status": status, "reason": reason})
    print(f"Saved as {status}: {time_logic.format_hours(worked_hours)}")
    print("Thank you and have a nice day")


def show_entries(entries, current_user):
    """Creates a list with all the entries for one user, shows them
    and returns it."""
    # entries of the logged-in user only, in the order of the file
    single_user_entries = []

    for entry in entries:
        if entry["user_id"] == current_user["user_id"]:
            single_user_entries.append(entry)

    if len(single_user_entries) == 0:
        print("Error, no entries found.")
        return single_user_entries

    for entry_number, entry in enumerate(single_user_entries, start=1):
        date = entry["date"]
        start = entry["start_time"]
        end = entry["end_time"]
        break_minutes = entry["break_minutes"]
        hours = float(entry["total_hours"])
        # the comment is only shown when the entry has one
        comment_part = ""
        if entry["comment"] != "":
            comment_part = f"comment: {entry['comment']}  "
        status = entry["status"]
        print(f"{entry_number}  {date}  {start}-{end}  "
              f"break {break_minutes} min  {hours:.2f} h  "
              f"{comment_part}{status}")
    return single_user_entries


# returns ONE entry (a dictionary) or 0, although the name is plural
def choose_single_user_entries(single_user_entries):
    """Requests input from user and validates that input as a selection
    of the chosen entry and returns either the selection or 0 if cancelled.
    """
    while True:
        # chosen_entry is first the typed text, then that text as an int
        chosen_entry = input(f"{LINE_TIMESHEET}\nInput 0 to cancel\n"
                             "Which entry do you choose? ").strip()

        if not chosen_entry.isdecimal():
            print("Please input a valid number")
            continue

        chosen_entry = int(chosen_entry)

        if chosen_entry == 0:
            return 0

        if chosen_entry > len(single_user_entries):
            print("No such entry found.")
            continue
        return (single_user_entries[chosen_entry - 1])


def show_single_entry(entry):
    """Prints a whole entry that is given in the parameter."""
    date = entry["date"]
    start = entry["start_time"]
    end = entry["end_time"]
    break_minutes = entry["break_minutes"]
    hours = float(entry["total_hours"])
    # the comment is only shown when the entry has one
    comment_part = ""
    if entry["comment"] != "":
        comment_part = f"comment: {entry['comment']}  "
    status = entry["status"]
    print(f"{date}  {start}-{end}  break {break_minutes} min  "
          f"{hours:.2f} h  {comment_part}{status}")


def choose_pending_entry(entries, current_user):
    """US5 - show the user's entries until a PENDING one is chosen.

    Returns the chosen entry, or 0 if there are none or the user cancels.
    """
    while True:
        single_user_entries = show_entries(entries, current_user)

        if len(single_user_entries) == 0:
            return 0

        chosen_entry = choose_single_user_entries(single_user_entries)

        if chosen_entry == 0:
            return 0
        if chosen_entry["status"] == "APPROVED":
            print("Error, approved entries cannot be changed.")
            continue
        if chosen_entry["status"] == "REJECTED":
            print("Error, rejected entries can be changed "
                  "under option 6 in the main menu.")
            continue
        return chosen_entry


def ask_new_values(chosen_entry):
    """US5 - ask every field again (Enter keeps the old value).

    Returns a new dictionary with date, times, break and comment.
    """
    new_date = ask_date(chosen_entry["date"])
    new_start_time = ask_start_time(chosen_entry["start_time"])
    new_end_time = ask_end_time(chosen_entry["end_time"])
    new_break = ask_break(chosen_entry["break_minutes"])

    print(f"Current comment: {chosen_entry['comment']}")
    new_comment = ask_comment(chosen_entry["comment"])

    return {"date": new_date, "start_time": new_start_time,
            "end_time": new_end_time, "break_minutes": new_break,
            "comment": new_comment}


def check_and_save_entry(entries, current_user, chosen_entry, temporary_entry):
    """US5 - check the new values; if they pass, show both and ask to save."""
    message = time_logic.check_full_entry(temporary_entry["date"],
                                          temporary_entry["start_time"],
                                          temporary_entry["end_time"],
                                          temporary_entry["break_minutes"],
                                          entries, current_user["user_id"],
                                          chosen_entry["entry_id"])

    if message != "":
        print(message)
        return
    print("Old entry:")
    show_single_entry(chosen_entry)

    print("New entry:")
    worked_hours = time_logic.calculate_total_hours(
        temporary_entry["start_time"], temporary_entry["end_time"],
        temporary_entry["break_minutes"])
    temporary_entry["total_hours"] = worked_hours
    temporary_entry["status"] = "PENDING"
    show_single_entry(temporary_entry)

    confirm_changes(chosen_entry, temporary_entry)


def confirm_changes(chosen_entry, temporary_entry):
    """US5 - ask y/n; on y copy the new values into the chosen entry."""
    while True:
        # the y/n answer, not True/False
        entry_change_confirmed = input(
            "Would you like to save changes? (y/n) ").strip().lower()

        if entry_change_confirmed == "y":
            chosen_entry.update(temporary_entry)
            print("Entry successfully updated.")
            print("Thank you and have a nice day")
            return

        elif entry_change_confirmed == "n":
            print("New entry was not saved.")
            return

        else:
            print("Please input either y or n.")


def edit_pending_entry(entries, current_user):
    """US5 - change one of the user's PENDING entries, keep it PENDING."""
    # chosen_entry is the entry dictionary, or 0 when nothing was chosen
    chosen_entry = choose_pending_entry(entries, current_user)
    if chosen_entry == 0:
        return
    temporary_entry = ask_new_values(chosen_entry)
    check_and_save_entry(entries, current_user, chosen_entry, temporary_entry)


def delete_pending_entry(entries, current_user):
    """US9 - choose one of the user's PENDING entries and delete it after y."""
    while True:
        single_user_entries = show_entries(entries, current_user)
        if len(single_user_entries) == 0:
            return
        # the entry dictionary, or 0 when the user cancels
        chosen_entry = choose_single_user_entries(single_user_entries)
        if chosen_entry == 0:
            return
        if chosen_entry["status"] != "PENDING":
            print(f"{LINE_TIMESHEET}\nPlease choose a PENDING entry.")
            continue
        break
    show_single_entry(chosen_entry)
    while True:
        # the y/n answer, not True/False
        deletion_confirmed = input(
            f"{LINE_TIMESHEET} \nWould you like to delete this entry? (y/n) "
        ).strip().lower()
        if deletion_confirmed == "y":
            entries.remove(chosen_entry)
            print("Deleted")
            return
        elif deletion_confirmed == "n":
            print("Nothing has been deleted.")
            return
        else:
            print("Please input either y or n.")
