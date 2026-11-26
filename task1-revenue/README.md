# Task 1 – Revenue Analysis and Visualization

## 1. Project Description

This project calculates total revenue from a Python dictionary and displays the revenue details using a bar chart.

It identifies revenue entries using their IDs and displays their corresponding names.

If a revenue ID is not available in the revenue details, the program displays `Unknown`.

## 2. Technologies Used

- Python 3
- Matplotlib

## 3. Files Included

- `revenue.py` – Python program for calculating and displaying revenue.
- `revenue_plot.png` – Generated revenue bar chart.
- `README.md` – Project information and instructions.

## 4. Installation

Install the required package using:


pip install matplotlib


Alternatively, install all project dependencies from the main project folder:


pip install -r requirements.txt


## 5. How to Run

Open the terminal inside the `task1-revenue` folder.

Run:

python revenue.py


## 6. How the Program Works

1. Stores revenue information in dictionaries.
2. Selects dictionary entries whose keys start with `Rev`.
3. Excludes `cash` and `todayCash`.
4. Finds revenue names using the revenue ID.
5. Displays `Unknown` when an ID is missing.
6. Calculates the total revenue.
7. Creates a bar chart using Matplotlib.
8. Saves the chart as `revenue_plot.png`.

## 7. Output

The program displays the total revenue in the terminal.

Expected output:

Total Revenue: 1181.170


It also generates a bar chart showing revenue names and their corresponding amounts.

All numerical values displayed on the chart use exactly three decimal places.

## 8. Design Decisions

The program uses separate functions for revenue name lookup, total calculation and chart generation.

This makes the code easier to understand and maintain.

## 11. Time Spent

Time spent on this task: 3 HOURS.

## 10. Conclusion

This project demonstrates Python dictionaries, loops, conditions, functions, string methods and data visualization using Matplotlib.