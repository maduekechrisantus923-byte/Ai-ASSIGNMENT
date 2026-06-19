#Weekend Assignment Question Number 1
print()

full_name = "Chrisantus Madueke"  

first_name = full_name.split()[0]
shift = len(first_name)

def Mario_shift(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result += new_char
        else:
            result += char 
    return result

def decrypt(text, shift):
    return Mario_shift(text, -shift) 

encrypted = Mario_shift(full_name, shift)
decrypted = decrypt(encrypted, shift)

print("Original :", full_name)
print("Shift    :", shift)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)

print()

#Question Number 2: Birthday Calculation
dob = (18, 4, 2006)     
today = (14, 6, 2026)   

def days_from_civil(day, month, year):
    """Converts a date into a day count, 
    so two dates can be subtracted."""
    a = (14 - month) // 12
    y = year + 4800 - a
    m = month + 12 * a - 3
    return day + (153 * m + 2) // 5 + 365 * y + y // 4 - y // 100 + y // 400 - 32045

def zellers_formula(day, month, year):
    """Returns the day of the week a date fell on."""
    if month < 3:
        month += 12
        year -= 1
    K = year % 100
    J = year // 100
    h = (day + (13 * (month + 1)) // 5 + K + K // 4 + J // 4 + 5 * J) % 7
    days = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return days[h]

# 1. How many days so far from the day i was born till now
days_old = days_from_civil(*today) - days_from_civil(*dob)

# Day of the week that i was born Noted
birth_day_name = zellers_formula(*dob)

# 3. Days until my next birthday
day, month, _ = dob
_, _, t_year = today
today_count = days_from_civil(*today)
this_year_bday = days_from_civil(day, month, t_year)

if this_year_bday >= today_count:
    days_to_bday = this_year_bday - today_count
else:
    days_to_bday = days_from_civil(day, month, t_year + 1) - today_count

print("BIRTHDAY REPORT")
print(f"Date of birth        : {dob[0]:02d}/{dob[1]:02d}/{dob[2]}")
print(f"You are              : {days_old} days old")
print(f"You were born on a   : {birth_day_name}")
print(f"Days to next birthday: {days_to_bday}")
print()

print()