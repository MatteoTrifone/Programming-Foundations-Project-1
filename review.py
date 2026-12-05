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


def approve_or_reject(entries):
    """Approve or reject a selected pending entry."""
    pending = pending_by_date(entries)
    if not pending:
        print("nothing to review")
        return

    for number, entry in enumerate(pending, start=1):
        print(number, entry["user_id"], entry["date"])

    choice = input("Select entry number: ").strip()
    while not choice.isdecimal() or not 1 <= int(choice) <= len(pending):
        print("no such entry")
        choice = input("Select entry number: ").strip()
    selected_entry = pending[int(choice) - 1]

    if selected_entry["status"] != "PENDING":
        print("entry is not pending")
        return

    answer = input("Approve or reject (a/r): ")
    while answer not in ("a", "r"):
        answer = input("Approve or reject (a/r): ")

    if answer == "a":
        selected_entry["status"] = "APPROVED"
        return

    reason = input("Reason: ").strip()
    while not reason:
        reason = input("Reason: ").strip()
    selected_entry["status"] = "REJECTED"
    selected_entry["reason"] = reason
