print("Welcome to the Leap Year Checker!")

def singleOrRange():
    while True:
        choice = input("Do you want to check a single year or a range of years? (single/range): ").strip().lower()
        if choice in ('single', 's'):
            singleCheck()
            return
        elif choice in ('range', 'r'):
            rangeCheck()
            return
        else:
            print("Invalid choice. Please enter 'single' or 'range'.")

def yearValid():
    while True:
        try:
            year = int(input("Enter a year: "))
            if year < 0:
                print("Please enter a positive integer.")
            else:
                return year
        except ValueError:
            print("Invalid input. Enter a numeric year.")

def isLeapYear(year):
    if year % 400 == 0:
        return "div400"
    if year % 100 == 0:
        return "div100"
    if year % 4 == 0:
        return "div4"
    return "not"

def singleCheck():
    year = yearValid()
    result = isLeapYear(year)

    explanations = {
        "div400": f"{year} is a leap year because it is divisible by 400.",
        "div100": f"{year} is not a leap year because it is divisible by 100 but not 400.",
        "div4":   f"{year} is a leap year because it is divisible by 4 but not by 100.",
        "not":    f"{year} is not a leap year because it is not divisible by 4."
    }

    print(explanations[result])

def rangeCheck():
    while True:
        try:
            start_year = int(input("Enter the start year: "))
            end_year = int(input("Enter the end year: "))

            if start_year < 0 or end_year < 0:
                print("Years must be positive integers.")
            elif start_year > end_year:
                print("Start year must be <= end year.")
            else:
                break
        except ValueError:
            print("Invalid input. Enter numeric values.")

    print(f"Leap years between {start_year} and {end_year}:")
    for year in range(start_year, end_year + 1):
        if isLeapYear(year) in ("div400", "div4"):
            print(year)

while True:
    singleOrRange()
    again = input("Do you want to check another? (yes/no): ").strip().lower()
    if again not in ('yes', 'y'):
        print("Thank you for using the Leap Year Checker. Goodbye!")
        break