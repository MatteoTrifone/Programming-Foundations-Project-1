"""Login and review.

Leroy: US7 login, US10 pending entries. Ahmed: US11 approve/reject.

See README for the acceptance criteria and Given-When-Then examples.
"""


def login(users):
    """US7 - Log in a user with a maximum of three attempts."""
    attempts = 0

    while True:
        user_id = input("User ID: ").strip().lower()
        password = input("User Password: ")

        for user in users:
            same_user = user["user_id"].lower() == user_id
            correct_password = user["password"] == password
            if same_user and correct_password:
                return user

        print("login failed")
        attempts += 1
        if attempts >= 3:
            print("Too many attempts")
            return None


def get_pending_entries(entries):
    """Find all pending entries and sort them by date."""
    pending = []

    for entry in entries:
        if entry["status"] == "PENDING":
            pending.append(entry)

    pending.sort(key=lambda entry: entry["date"])
    return pending


def build_pending_rows(pending):
    """Create table rows from pending entries."""
    rows = []

    for number, entry in enumerate(pending, start=1):
        row = [
            str(number),                    # Number as text.
            entry["user_id"],               # Worker ID.
            entry["date"],                  # Entry date.
            entry["start_time"],            # Start time.
            entry["end_time"],              # End time.
            str(entry["break_minutes"]),    # Break as text.
            f'{float(entry["total_hours"]):.2f}',  # Hours with two decimals.
            entry["comment"] or "",          # Empty comment if missing.
        ]
        rows.append(row)

    return rows


def calculate_column_widths(headers, rows):
    """Calculate the width of each table column."""
    widths = []

    for column_numbers in range(len(headers)):
        widest = len(headers[column_numbers])

        for row in rows:
            if len(row[column_numbers]) > widest:
                widest = len(row[column_numbers])

        widths.append(widest)

    return widths


def print_table_row(row, widths):
    """Print one table row with aligned columns."""
    for i in range(len(row)):
        if i == len(row) - 1:
            print(row[i].ljust(widths[i]))
        else:
            print(row[i].ljust(widths[i]), end=" | ")


def show_pending_entries(entries):
    """US10 - Show all pending entries in an aligned table."""
    pending = get_pending_entries(entries)

    if len(pending) == 0:
        print("nothing to review")
        return

    headers = [
        "no.", "worker", "date", "start",
        "end", "break", "hours", "comment"
    ]

    rows = build_pending_rows(pending)
    widths = calculate_column_widths(headers, rows)

    print_table_row(headers, widths)
    print("-" * (sum(widths) + 3 * (len(headers) - 1)))

    for row in rows:
        print_table_row(row, widths)


def choose_pending_entry(pending):
    """Select a pending entry or cancel with 0."""

    while True:
        choice = input("Select entry number (0 to cancel): ").strip()

        if not choice.isdecimal():
            print("no such entry")
            continue

        try:
            number = int(choice)
        except ValueError:
            print("no such entry")
            continue

        if number == 0:
            return None

        if number < 1 or number > len(pending):
            print("no such entry")
            continue

        selected_entry = pending[number - 1]

        if selected_entry["status"] != "PENDING":
            print("entry is not pending")
            continue

        return selected_entry


def ask_decision():
    """Ask the manager to approve, reject or cancel."""

    while True:
        decision = input("Approve (a), reject (r), cancel (0): ")
        decision = decision.strip().lower()

        if decision == "a" or decision == "r" or decision == "0":
            return decision

        print("please choose a, r or 0")


def ask_reason():
    """Ask for a rejection reason or cancel with 0."""

    while True:
        reason = input("Reason for rejection (0 to cancel): ").strip()

        if reason == "0":
            return None

        if reason != "":
            return reason

        print("reason cannot be empty")


def approve_or_reject(entries):
    """US11 - Approve or reject a pending entry."""
    pending = get_pending_entries(entries)

    if len(pending) == 0:
        print("nothing to review")
        return

    for number, entry in enumerate(pending, start=1):
        print(number, entry["user_id"], entry["date"])

    selected_entry = choose_pending_entry(pending)
    if selected_entry is None:
        print("review cancelled")
        return

    decision = ask_decision()
    if decision == "0":
        print("review cancelled")
        return

    if decision == "a":
        selected_entry["status"] = "APPROVED"
        selected_entry["reason"] = ""
        print("entry approved")
        return

    reason = ask_reason()
    if reason is None:
        print("review cancelled")
        return

    selected_entry["status"] = "REJECTED"
    selected_entry["reason"] = reason
    print("entry rejected")
