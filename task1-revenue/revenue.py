import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from pathlib import Path


# 1. Revenue data
data = {
    'cash': 942.498,
    'todayCash': 9053.299,
    'Rev00016': 348.8300000005,
    'Rev00013': 31.99993,
    'Rev00015': 92.36,
    'Rev00017': 287.34,
    'Rev00020': 296.1,
    'Rev00018': 47.54,
    'Rev00045': 77.00
}


# 2. Revenue ID details
revTypes = {
    'Rev00016': {'name': 'Petty cash', 'connectedTo': 'Physical'},
    'Rev00013': {'name': 'Debit card', 'connectedTo': 'HDFC'},
    'Rev00015': {'name': 'PhonePe', 'connectedTo': 'ICICI'},
    'Rev00017': {'name': 'Google pay', 'connectedTo': 'SBI'},
    'Rev00020': {'name': 'UPI', 'connectedTo': 'ICICI'},
    'Rev00018': {'name': 'Credit card', 'connectedTo': 'SBI'}
}


# 3. Find revenue name
def get_rev_name(revId) -> str:

    if revId in revTypes:
        return revTypes[revId]['name']

    return 'Unknown'


# 4. Calculate total revenue
def calculate_total_revenue():

    total = 0

    for key, amount in data.items():

        if key.startswith('Rev'):
            total = total + amount

    return total


# 5. Create revenue bar chart
def generate_revenue_plot():

    names = []
    amounts = []

    for key, amount in data.items():

        if key.startswith('Rev'):

            names.append(get_rev_name(key))
            amounts.append(amount)

    plt.figure(figsize=(10, 6))

    bars = plt.bar(names, amounts, edgecolor='black')

    plt.title('Revenue Analysis')
    plt.xlabel('Revenue Type')
    plt.ylabel('Revenue Amount')

    # Display Y-axis values with three decimal places
    plt.gca().yaxis.set_major_formatter(
        FormatStrFormatter('%.3f')
    )

    # Display amount above each bar
    for bar in bars:

        amount = bar.get_height()

        plt.text(
            bar.get_x() + bar.get_width() / 2,
            amount,
            f'{amount:.3f}',
            ha='center',
            va='bottom'
        )

    plt.grid(axis='y', linestyle='--', alpha=0.5)

    plt.xticks(rotation=20)
    plt.tight_layout()

    # Save the chart in the same folder
    output_file = Path(__file__).resolve().parent / 'revenue_plot.png'

    plt.savefig(output_file, dpi=300)

    plt.close()

    print("Revenue chart created successfully.")


# 6. Main function
def main():

    total = calculate_total_revenue()

    print(f"Total Revenue: {total:.3f}")

    generate_revenue_plot()


if __name__ == "__main__":
    main()