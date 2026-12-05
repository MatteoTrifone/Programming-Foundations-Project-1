"""Login and review - Leroy: US7 login, US10 pending entries, US11 approve/reject.

See README for the acceptance criteria and Given-When-Then examples.
"""

import time_logic


def login(users):

    attempts = 0

    while True:
        user_id = input("User ID: ").strip().lower()
        password = input("User Password: ")

        for user in users:
            if user["user_id"].lower() == user_id and user["password"] == password:
                return user

        print("login failed")
        attempts += 1
        if attempts >= 3: 
            print("Too many attempts")
            return None




def pending_by_date(entries):
    """Return pending entries from oldest to newest."""
    pending = [entry for entry in entries if entry["status"] == "PENDING"]
    return sorted(pending, key=lambda entry: entry["date"])


def show_pending_entries(entries):
    pending = pending_by_date(entries)
    if not pending:
        print("nothing to review")
        return

    headers = [
        "no.", "worker", "date", "start",
        "end", "break", "hours", "comment"
    ]

    rows = []

    for number, entry in enumerate(pending, start=1):
        row = [
            str(number),                   # Die Nummer wird als Text gespeichert.
            entry["user_id"],              # Schlüsselzugriff auf die User-ID.
            entry["date"],                 # Datum des Eintrags.
            entry["start_time"],           # Arbeitsbeginn.
            entry["end_time"],             # Arbeitsende.
            str(entry["break_minutes"]),   # In der Tabelle wird Text ausgegeben.
            entry["total_hours"],          # Bereits berechnete Arbeitsstunden.
            entry["comment"] or "",         # None oder leer wird als leerer Text angezeigt.
        ]
        rows.append(row)

    
    widths = []

    for column_numbers in range(len(headers)):
        widest = len(headers[column_numbers])
        
        for row in rows:
            if len(row[column_numbers]) > widest:
                widest = len(row[column_numbers])
        widths.append(widest)

    for i in range(len(headers)):
        if i == len(headers) - 1:
            print(headers[i].ljust(widths[i]))
        else:
            print(headers[i].ljust(widths[i]), end=" | ")

    print("-" * (sum(widths) + 3 * (len(headers) - 1)))

    for row in rows: 
        for i in range(len(row)):
            if i == len(row) - 1:
                print(row[i].ljust(widths[i]))
            else:
                print(row[i].ljust(widths[i]), end= " | ")


def choose_pending_entry(pending):
    """Return the chosen entry, or None if the manager cancels."""
    for number, entry in enumerate(pending, start=1):
        print(number, entry["user_id"], entry["date"])

    while True:
        choice = input("Select entry number (0 = cancel): ").strip()
        if choice == "0":
            return None
        if choice.isdecimal():
            try:
                number = int(choice)
            except ValueError:
                print("no such entry")
                continue
            if 1 <= number <= len(pending):
                return pending[number - 1]
        print("no such entry")


def ask_decision():
    """Read an approval or rejection decision."""
    while True:
        answer = input("Approve or reject (a/r): ").strip().lower()
        if answer in ("a", "r"):
            return answer


def ask_reason():
    """Read a non-empty rejection reason."""
    while True:
        reason = input("Reason: ").strip()
        if reason:
            return reason


def approve_or_reject(entries):
    """Approve or reject a selected pending entry."""
    pending = pending_by_date(entries)
    if not pending:
        print("nothing to review")
        return

    selected_entry = choose_pending_entry(pending)
    if selected_entry is None:
        return

    if selected_entry["status"] != "PENDING":
        print("entry is not pending")
        return

    if ask_decision() == "a":
        selected_entry["status"] = "APPROVED"
        print("entry approved")
    else:
        selected_entry["reason"] = ask_reason()
        selected_entry["status"] = "REJECTED"
        print("entry rejected")
