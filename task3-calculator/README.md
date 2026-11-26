# Task 3 – Office Commute Calculator

## 1. Project Description

This is a simple Python program that calculates office travel and meal expenses.

It collects the user's details, calculates total expenses and displays the remaining card and wallet balances.

It also checks whether the available balances are sufficient to cover the expenses.

## 2. Technologies Used

- Python 3
- datetime module
- math module

No external Python packages are required.

## 3. Files Included

- `calculator.py` – Main Python program.
- `sample_run.txt` – Sample execution and test cases.
- `README.md` – Project information and instructions.

## 4. How to Run

**Step 1:** Install Python 3 on your computer.

**Step 2:** Open the terminal or command prompt.

**Step 3:** Navigate to the `task3-calculator` folder.

**Step 4:** Run the following command:

```bash
python calculator.py
```

## 5. Input Details

The program asks for the following seven inputs in order:

1. Name
2. Card balance
3. Wallet balance
4. Meal cost
5. Travel cost
6. Number of days
7. Start date (`dd/mm/yyyy`)

## 6. Calculations

The program uses the following formulas:

**Total Travel Expense**

Travel Cost × Number of Days

**Total Meal Expense**

Meal Cost × Number of Days

**Total Expense**

Total Travel Expense + Total Meal Expense

**Remaining Card Balance**

Card Balance − Total Travel Expense

**Remaining Wallet Balance**

Wallet Balance − Total Meal Expense

**End Date**

Start Date + (Number of Days − 1) calendar days

The program assumes one travel charge and one meal charge per day.

## 7. Input Validation

The program checks the user inputs before performing calculations.

- Rejects non-numeric balance and cost inputs.
- Rejects zero and negative balances and costs.
- Accepts only positive numbers for balances and costs.
- Rejects zero or negative working days.
- Rejects invalid dates.
- Displays understandable error messages.
- Handles keyboard interruption and end-of-input safely.

## 8. Design Decisions

The program is divided into three main responsibilities:

**Input Collection:** Collects information from the user and validates the inputs.

**Calculation:** Calculates travel expenses, meal expenses and remaining balances.

**Presentation:** Displays the expense summary and balance status, including shortage amounts when balances are insufficient.

This structure makes the program easier to understand and maintain.

## 9. Sample Execution

The file `sample_run.txt` contains a complete sample execution and additional test cases covering normal and invalid input scenarios.

## 10. Time Spent

Time spent on this task: 5 hours.

## 11. Conclusion

This project demonstrates basic Python concepts such as functions, input validation, type conversion, arithmetic operations, conditional statements and date calculations.