import calendar
from datetime import date, datetime


def days_in_month(year: int, month: int) -> int:
    """Return the number of days in a given year and month."""
    return calendar.monthrange(year, month)[1]


def parse_and_validate_dob(date_str: str, today: date | None = None) -> date:
    """Validate YYYY-MM-DD input and ensure it is a real, non-future date."""
    if today is None:
        today = date.today()

    cleaned = date_str.strip()
    if not cleaned:
        raise ValueError("Date of birth cannot be empty. Use YYYY-MM-DD.")

    try:
        dob = datetime.strptime(cleaned, "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError(
            "Invalid date or calendar entry. Enter a valid date as YYYY-MM-DD."
        ) from exc

    if dob > today:
        raise ValueError(
            f"Future dates are not allowed ({dob.isoformat()} > {today.isoformat()})."
        )

    return dob


def calculate_age(dob: date, today: date | None = None) -> tuple[int, int, int]:
    """Return exact age as (years, months, days) from dob up to today."""
    if today is None:
        today = date.today()

    if dob > today:
        raise ValueError("Date of birth cannot be after today's date.")

    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

    if days < 0:
        months -= 1
        if today.month == 1:
            prev_year, prev_month = today.year - 1, 12
        else:
            prev_year, prev_month = today.year, today.month - 1
        days += days_in_month(prev_year, prev_month)

    if months < 0:
        years -= 1
        months += 12

    return years, months, days


def format_age(age: tuple[int, int, int]) -> str:
    """Format (years, months, days) with proper singular/plural labels."""
    years, months, days = age
    y_unit = "year" if years == 1 else "years"
    m_unit = "month" if months == 1 else "months"
    d_unit = "day" if days == 1 else "days"
    return f"{years} {y_unit}, {months} {m_unit}, {days} {d_unit}"


def run_cli() -> None:
    """Run an interactive CLI loop for rapid calculations."""
    print("=== Exact Age Calculator ===")
    print("Format: YYYY-MM-DD | Type 'q' or 'exit' to quit\n")

    while True:
        raw_input = input("Enter Date of Birth (YYYY-MM-DD): ").strip()
        if raw_input.lower() in {"q", "quit", "exit"}:
            print("Exiting Age Calculator.")
            break

        try:
            today = date.today()
            dob = parse_and_validate_dob(raw_input, today=today)
            age = calculate_age(dob, today=today)
            print(f"As of {today.isoformat()}: {format_age(age)}\n")
        except ValueError as err:
            print(f"[Invalid Input] {err}\n")


def run_gui() -> None:
    """Run a simple Tkinter GUI window for age calculation."""
    import tkinter as tk
    from tkinter import ttk

    root = tk.Tk()
    root.title("Age Calculator")
    root.geometry("380x210")
    root.resizable(False, False)

    frame = ttk.Frame(root, padding=16)
    frame.pack(fill="both", expand=True)

    ttk.Label(frame, text="Date of Birth (YYYY-MM-DD):").pack(anchor="w")
    entry = ttk.Entry(frame, width=28)
    entry.pack(anchor="w", pady=(4, 10))
    entry.focus()

    result_var = tk.StringVar(value="Enter a date and click Calculate.")
    result_label = ttk.Label(frame, textvariable=result_var, wraplength=340)
    result_label.pack(anchor="w", pady=(8, 0))

    def on_calculate(_event=None) -> None:
        try:
            today = date.today()
            dob = parse_and_validate_dob(entry.get(), today=today)
            age = calculate_age(dob, today=today)
            result_var.set(f"As of {today.isoformat()}:\n{format_age(age)}")
        except ValueError as err:
            result_var.set(f"Error: {err}")

    ttk.Button(frame, text="Calculate Age", command=on_calculate).pack(anchor="w")
    entry.bind("<Return>", on_calculate)
    root.mainloop()


if __name__ == "__main__":
    import sys

    if "--gui" in sys.argv:
        run_gui()
    else:
        run_cli()