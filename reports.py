"""Reports and absences - Ahmed: US3 team overview, US6 overtime summary, US12 absences.

US3 and US6 only count APPROVED entries. US6 uses time_logic.calculate_balance(),
the same function as US2. US12 changes the absences list in place; main.py saves it.
See README for the acceptance criteria and Given-When-Then examples.
"""

from datetime import datetime

import time_logic
from overview import ask_month


def show_team_overview(entries, users):
    """US3 - approved hours per worker and team total for a month."""
    month = input("Month (YYYY-MM): ")
    if len(month) != 7 or not time_logic.is_valid_month(month):
        print("use YYYY-MM")
        return

    workers = [user for user in users if user["role"] == "WORKER"]
    name_width = max(12, max((len(worker["name"]) for worker in workers), default=0))
    print(f"Team overview for {month}")
    print(f"{'Worker':<{name_width}} {'Approved hours':>14}")

    team_total = 0.0
    for worker in workers:
        total = time_logic.approved_hours(entries, worker["user_id"], month)
        print(f"{worker['name']:<{name_width}} {total:>14.2f}")
        team_total += total

    print(f"{'Team total':<{name_width}} {team_total:>14.2f}")
    if team_total == 0:
        print("no approved hours in this month")


def show_overtime_summary(entries, absences, users):
    """US6 - required, approved, balance per worker for a month; flag > +30 h."""
    month = ask_month()

    team_total = 0.0
    for user in users:
        if user["role"] != "WORKER":
            continue
        result = time_logic.calculate_balance(
            entries, absences, user["user_id"], month
        )
        balance = result["balance"]
        team_total += balance
        required = time_logic.format_hours(result["required"])
        approved = time_logic.format_hours(result["approved"])
        print(f"{user['name']:<12} required {required}  "
              f"approved {approved}  balance {time_logic.format_balance(balance)}")
        if balance > time_logic.SURPLUS_WARNING:
            print("  surplus above +30 h")
    print("Team:", time_logic.format_balance(team_total))



def ask_absence_worker(users):
    """Ask for a valid worker ID."""
    while True:
        user_id = input("Worker user ID: ").strip().lower()

        for user in users:
            if user["user_id"].lower() == user_id and user["role"] == "WORKER":
                return user["user_id"]

        print("unknown user")


def ask_absence_date():
    """Ask for a valid working day."""
    while True:
        absence_date = input("Date (YYYY-MM-DD): ").strip()

        if not time_logic.is_valid_date(absence_date):
            print("wrong date format. Use YYYY-MM-DD")
            continue

        absence_day = datetime.strptime(
            absence_date, time_logic.DATE_FORMAT
        ).date()

        if not time_logic.is_working_day(absence_day):
            print("absences only on working days")
            continue

        return absence_date


def ask_absence_type():
    """Ask for VACATION, SICK or HOLIDAY."""
    while True:
        absence_type = input(
            "Absence type (VACATION/SICK/HOLIDAY): "
        ).strip().upper()

        if absence_type in time_logic.ABSENCE_TYPES:
            return absence_type

        print("invalid type. Choose VACATION, SICK or HOLIDAY")


def check_absence(absences, entries, user_id, absence_date):
    """Check for duplicate absences or existing time entries."""
    for absence in absences:
        if absence["user_id"] == user_id and absence["date"] == absence_date:
            print("already recorded")
            return False

    for entry in entries:
        if entry["user_id"] == user_id and entry["date"] == absence_date:
            print("hours were logged on that day")
            return False

    return True


def record_absence(absences, entries, users):
    """US12 - Record an absence for a worker."""
    print("US12 - Record an absence")

    user_id = ask_absence_worker(users)
    absence_date = ask_absence_date()

    if not check_absence(absences, entries, user_id, absence_date):
        return

    absence_type = ask_absence_type()

    new_absence = {
        "user_id": user_id,
        "date": absence_date,
        "type": absence_type
    }

    absences.append(new_absence)
    print("Absence successfully recorded!")
