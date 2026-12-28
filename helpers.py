from datetime import date

def get_number(prompt):
    while True:
        try:
            number = int(input(prompt))
            break
        except ValueError:
            print("Please enter a whole number.")
    return number

def get_amount(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number <= 0:
                print("Please enter a nonzero positive number.")
            else:
                break
        except ValueError:
            print("Please enter a number.")
    return number

def get_date(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            return date.today()
        try:
            return date.fromisoformat(text)
        except ValueError:
            print("Please use YYYY-MM-DD, like 2026-12-27")
