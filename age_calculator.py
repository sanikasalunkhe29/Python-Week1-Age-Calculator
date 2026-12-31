
from datetime import date
import calendar
import re


def add_months(original_date, months):
    """Add months while handling different month lengths."""
    month_index = original_date.month - 1 + months

    year = original_date.year + month_index // 12
    month = month_index % 12 + 1

    last_day = calendar.monthrange(year, month)[1]
    day = min(original_date.day, last_day)

    return date(year, month, day)


def calculate_age(dob):
    today = date.today()

    if dob > today:
        raise ValueError("Date of birth cannot be in the future.")

    # Calculate completed years
    years = today.year - dob.year

    anniversary = add_months(dob, years * 12)

    if anniversary > today:
        years -= 1
        anniversary = add_months(dob, years * 12)

    # Calculate completed months
    months = (today.year - anniversary.year) * 12
    months += today.month - anniversary.month

    month_date = add_months(anniversary, months)

    if month_date > today:
        months -= 1
        month_date = add_months(anniversary, months)

    # Calculate remaining days
    days = (today - month_date).days

    return years, months, days


def main():
    print("=" * 40)
    print("       AGE CALCULATOR")
    print("=" * 40)

    while True:
        dob_input = input(
            "\nEnter your date of birth (YYYY-MM-DD): "
        ).strip()

        try:
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", dob_input):
                raise ValueError("Use YYYY-MM-DD format.")

            dob = date.fromisoformat(dob_input)

            years, months, days = calculate_age(dob)

            print("\nYour Exact Age:")
            print(f"Years  : {years}")
            print(f"Months : {months}")
            print(f"Days   : {days}")

            break

        except ValueError as error:
            print("Invalid input:", error)
            print("Please enter a valid date of birth.")


if __name__ == "__main__":
    main()
