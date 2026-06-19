# Exercise 2 = Birthday Countdown Machine
# No imports allowed = everything from scratch

# Birth date as a tuple (day, month, year)
dob = (18,4, 2006)          
day_b, month_b, year_b = dob

# "Today" (current date): 19 June 2026
today_day, today_month, today_year = 19, 6, 2026

# ------------------------------------------------------------
# 1. Helper: days from 1 Jan year 1 to a given date
# ------------------------------------------------------------
def days_from_epoch(day, month, year):
    """Total days from 1 Jan 0001 (proleptic Gregorian) to given date."""
    # Days contributed by whole years before this year
    y = year - 1
    leap_years = y // 4 - y // 100 + y // 400
    total = 365 * y + leap_years

    # Days contributed by months of the current year
    month_days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    for m in range(1, month):      # months before current month
        total += month_days[m - 1]
        # Add leap day for February if year is leap and we passed February
        if m == 2 and (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
            total += 1

    total += day
    return total

# 2. How many days old?
days_old = days_from_epoch(today_day, today_month, today_year) - days_from_epoch(day_b, month_b, year_b)

# ------------------------------------------------------------
# 3. Day of the week born — Zeller's formula
# ------------------------------------------------------------
def zeller_weekday(day, month, year):
    """Return weekday name using Zeller's congruence (0=Saturday)."""
    if month < 3:
        month += 12
        year -= 1
    q = day
    m = month
    J = year // 100
    K = year % 100
    h = (q + (13 * (m + 1)) // 5 + K + K // 4 + J // 4 + 5 * J) % 7
    days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return days[h]

weekday_born = zeller_weekday(day_b, month_b, year_b)

# ------------------------------------------------------------
# 4. Days until the next birthday
# ------------------------------------------------------------
# Next birthday is on (day_b, month_b). Which year?
# If today is already past that date in the current year, use next year; else same year.
if (today_month > month_b) or (today_month == month_b and today_day >= day_b):
    next_birthday_year = today_year + 1
else:
    next_birthday_year = today_year

days_until_birthday = days_from_epoch(day_b, month_b, next_birthday_year) - days_from_epoch(today_day, today_month, today_year)

# ------------------------------------------------------------
# 5. Formatted report
# ------------------------------------------------------------
print("=" * 40)
print("BIRTHDAY COUNTDOWN REPORT")
print("=" * 40)
print(f"Date of birth:   {day_b:02d}/{month_b:02d}/{year_b}")
print(f"Today:           {today_day:02d}/{today_month:02d}/{today_year}")
print("-" * 40)
print(f"Days old:        {days_old:,} days")
print(f"Born on a:       {weekday_born}")
print(f"Next birthday in: {days_until_birthday} days")
print("=" * 40)