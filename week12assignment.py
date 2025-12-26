def process_sales_data(Sales_data):
    category_totals = {}
    high_value = []

    with open(Sales_data, "r") as data:
        for line in data:
            line = line.strip()
            if not line:
                continue
            parts = line.split(',')
            if len(parts) != 4:
                continue
            try:
                product = parts[0]
                category = parts[1]
                price = float(parts[2])
                quantity = int(parts[3]) 
                revenue = price * quantity
                category_totals[category] = category_totals.get(category, 0) + revenue
                if revenue > 500:
                    high_value.append(f"{product}: ${revenue:.2f}")
            except ValueError:
                continue
    return category_totals, high_value

def save_revenue_report(category_totals, high_value_items):
    with open("revenue_report.txt", "w") as report:
        print("CATEGORY REVENUE SUMMARY", file = report)
        print("------------------------", file = report)
        for category, total in category_totals.items():
            print(f"{category}: ${total:.2f}", file=report)
        print("\nHIGH VALUE TRANSACTIONS (> $500)", file= report)
        print("--------------------------------", file = report)
        for item in high_value_items:
            print(item, file = report)

if __name__== "__main__":
    totals, high = process_sales_data("sales_data.txt")
    save_revenue_report(totals, high)
    print("Report saved!")
