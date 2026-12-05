"""Reports and absences - Ahmed: US3 team overview, US6 overtime summary, US12 absences.

US3 and US6 only count APPROVED entries. US6 uses time_logic.calculate_balance(),
the same function as US2. US12 changes the absences list in place; main.py saves it.
See README for the acceptance criteria and Given-When-Then examples.
"""

import time_logic
from datetime import datetime


def show_team_overview(entries, users):
    """US3 - approved hours per worker and team total for a month."""
    month = input("Month (YYYY-MM): ")
    if len(month) != 7 or not time_logic.is_valid_month(month):
        print("use YYYY-MM")
        return

    team_total = 0.0
    for user in users:
        if user["role"] != "WORKER":
            continue
        total = 0.0
        for entry in entries:
            if (entry["user_id"] == user["user_id"]
                    and entry["status"] == "APPROVED"
                    and entry["date"].startswith(month)):
                total = total + float(entry["total_hours"])
        print(f"{user['name']:<12} {total:>8.2f}")
        team_total = team_total + total

    print(f"{'Team total':<12} {team_total:>8.2f}")
    if team_total == 0:
        print("no approved hours in this month")


def show_overtime_summary(entries, absences, users):
    """US6 - required, approved, balance per worker for a month; flag > +30 h."""
    month = input("Enter month (YYYY-MM): ")
    while len(month) != 7 or not time_logic.is_valid_month(month):
        month = input("Wrong format. Enter month (YYYY-MM): ")

    # getting calculator balance with approved hrs .
    team_total = 0.0
    for user in users:
        if user["role"] != "WORKER":
            continue
        result = time_logic.calculate_balance(entries, absences, user["user_id"], month)
        team_total = team_total + result["balance"]
        required = time_logic.format_hours(result["required"])
        approved = time_logic.format_hours(result["approved"])
        balance = time_logic.format_balance(result["balance"])
        print(f"{user['name']:<12} required {required}  "
              f"approved {approved}  balance {balance}")
        if result["balance"] > time_logic.SURPLUS_WARNING:
            print("  surplus above +30 h")
    print("Team:", time_logic.format_balance(team_total))


def record_absence(absences, entries, users):

    print("US12 - Record an absence")

    # 1. Find worker
    while True:
        user_id = input("Worker user ID: ").strip().lower()

        worker_found = False

        for user in users:
            if user["user_id"].lower() == user_id and user["role"] == "WORKER":
                worker_found = True
                break

        if worker_found:
            break

        print("unknown user")

    # 2. Validate date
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

        break


    # 3. Check existing absence
    for absence in absences:
        if absence["user_id"] == user_id and absence["date"] == absence_date:
            print("already recorded")
            return

    # 4. Check existing time entry
    for entry in entries:
        if entry["user_id"] == user_id and entry["date"] == absence_date:
            print("hours were logged on that day")
            return

    # 5. Validate absence type
    while True:
        absence_type = input(
            "Absence type (VACATION/SICK/HOLIDAY): "
        ).strip().upper()

        if absence_type in time_logic.ABSENCE_TYPES:
            break

        print("invalid type. Choose VACATION, SICK or HOLIDAY")

    # 6. Create and save absence
    new_absence = {
        "user_id": user_id,
        "date": absence_date,
        "type": absence_type
    }

    absences.append(new_absence)

    print("Absence successfully recorded!")
