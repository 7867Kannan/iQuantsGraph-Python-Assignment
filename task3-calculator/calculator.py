from datetime import datetime, timedelta
import math


# 1. INPUT VALIDATION

def get_positive_number(message):

    while True:
        try:
            value = float(input(message))

            if not math.isfinite(value) or value <= 0:
                print("Please enter a number greater than zero.")
            else:
                return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def get_days():

    while True:
        try:
            days = int(input("Enter number of days: "))

            if days <= 0:
                print("Days must be greater than zero.")
            else:
                return days

        except ValueError:
            print("Please enter a valid positive integer.")


def get_start_date():

    while True:
        try:
            date = input("Enter start date (dd/mm/yyyy): ")
            return datetime.strptime(date, "%d/%m/%Y")

        except ValueError:
            print("Invalid date. Example: 24/11/2026")


# 2. COLLECT USER INPUTS

def get_inputs():

    print("\n===== OFFICE COMMUTE CALCULATOR =====\n")

    name = input("Enter your name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter your name: ").strip()

    card = get_positive_number("Enter card balance: ")
    wallet = get_positive_number("Enter wallet balance: ")
    meals = get_positive_number("Enter meal cost: ")
    travel = get_positive_number("Enter travel cost: ")

    days = get_days()
    start_date = get_start_date()

    return name, card, wallet, meals, travel, days, start_date


# 3. CALCULATE EXPENSES

def calculate_expenses(card, wallet, meals, travel, days):

    total_travel = travel * days
    total_meals = meals * days

    total_expense = total_travel + total_meals

    remaining_card = card - total_travel
    remaining_wallet = wallet - total_meals

    return total_travel, total_meals, total_expense, remaining_card, remaining_wallet


# 4. DISPLAY RESULTS

def display_results(name, card, wallet, meals, travel, days,
                    start_date, results):

    total_travel, total_meals, total_expense, remaining_card, remaining_wallet = results

    daily_expense = meals + travel

    end_date = start_date + timedelta(days=days - 1)

    print("\n========== EXPENSE SUMMARY ==========")

    print(f"\nName: {name}")

    print("\n---------- DAILY EXPENSES ----------")

    print(f"Travel: Rs. {travel:.2f}")
    print(f"Meals: Rs. {meals:.2f}")
    print(f"Total Daily Expense: Rs. {daily_expense:.2f}")

    print("\n---------- TOTAL EXPENSES ----------")

    print(f"Total Travel Expense: Rs. {total_travel:.2f}")
    print(f"Total Meal Expense: Rs. {total_meals:.2f}")
    print(f"Total Expense: Rs. {total_expense:.2f}")

    print("\n---------- REMAINING BALANCES ----------")

    if remaining_card >= 0:
        print(f"Remaining Card Balance: Rs. {remaining_card:.2f}")
    else:
        print("Card Balance: Insufficient")
        print(f"Card Shortage: Rs. {abs(remaining_card):.2f}")

    if remaining_wallet >= 0:
        print(f"Remaining Wallet Balance: Rs. {remaining_wallet:.2f}")
    else:
        print("Wallet Balance: Insufficient")
        print(f"Wallet Shortage: Rs. {abs(remaining_wallet):.2f}")

        print("\n---------- BALANCE STATUS ----------")

        if remaining_card >= 0:
            print("Card balance is sufficient.")
        else:
            print(f"Card shortage: Rs. {-remaining_card:.2f}")

        if remaining_wallet >= 0:
            print("Wallet balance is sufficient.")
        else:
            print(f"Wallet shortage: Rs. {-remaining_wallet:.2f}")

    print("\n---------- OFFICE DURATION ----------")

    print("Start Date:", start_date.strftime("%d/%m/%Y"))
    print("End Date:", end_date.strftime("%d/%m/%Y"))

    print("\n=====================================")


# 5. MAIN FUNCTION

def main():

    try:
        name, card, wallet, meals, travel, days, start_date = get_inputs()

        results = calculate_expenses(
            card, wallet, meals, travel, days
        )

        display_results(
            name, card, wallet, meals, travel,
            days, start_date, results
        )

    except (KeyboardInterrupt, EOFError):
        print("\nProgram cancelled. Exiting safely.")


if __name__ == "__main__":
    main()