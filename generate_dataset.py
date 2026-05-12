import csv
import random
from datetime import datetime, timedelta
from pathlib import Path


DATA_PATH = Path("data.csv")
SEED = 20260509


PRODUCTS = [
    {"Product": "Laptop", "Category": "Technology", "Base": 820, "Margin": 0.15},
    {"Product": "Phone", "Category": "Technology", "Base": 620, "Margin": 0.16},
    {"Product": "Tablet", "Category": "Technology", "Base": 540, "Margin": 0.14},
    {"Product": "Monitor", "Category": "Technology", "Base": 320, "Margin": 0.13},
    {"Product": "Printer", "Category": "Technology", "Base": 260, "Margin": 0.10},
    {"Product": "Keyboard", "Category": "Technology", "Base": 80, "Margin": 0.18},
    {"Product": "Mouse", "Category": "Technology", "Base": 45, "Margin": 0.17},
    {"Product": "Desk", "Category": "Furniture", "Base": 360, "Margin": 0.09},
    {"Product": "Chair", "Category": "Furniture", "Base": 180, "Margin": 0.08},
    {"Product": "Table", "Category": "Furniture", "Base": 410, "Margin": 0.07},
    {"Product": "Bookshelf", "Category": "Furniture", "Base": 250, "Margin": 0.06},
    {"Product": "Cabinet", "Category": "Furniture", "Base": 300, "Margin": 0.07},
    {"Product": "Notebook", "Category": "Office Supplies", "Base": 18, "Margin": 0.22},
    {"Product": "Pen Set", "Category": "Office Supplies", "Base": 12, "Margin": 0.25},
    {"Product": "Paper Ream", "Category": "Office Supplies", "Base": 24, "Margin": 0.20},
    {"Product": "Binder", "Category": "Office Supplies", "Base": 15, "Margin": 0.19},
    {"Product": "Stapler", "Category": "Office Supplies", "Base": 22, "Margin": 0.18},
    {"Product": "Storage Box", "Category": "Office Supplies", "Base": 36, "Margin": 0.16},
]


REGION_CITIES = {
    "West": ["Los Angeles", "San Francisco", "Seattle", "Portland", "Denver"],
    "East": ["New York", "Boston", "Philadelphia", "Washington", "Baltimore"],
    "South": ["Dallas", "Atlanta", "Miami", "Houston", "Charlotte"],
    "Central": ["Chicago", "Detroit", "Minneapolis", "St. Louis", "Cleveland"],
}


def weighted_region():
    return random.choices(
        ["West", "East", "South", "Central"],
        weights=[0.37, 0.22, 0.22, 0.19],
        k=1,
    )[0]


def messy_region(region, index):
    if index % 97 == 0:
        return region.lower()
    if index % 131 == 0:
        return region.upper()
    if index % 173 == 0:
        return f" {region} "
    return region


def messy_category(category, index):
    if index % 89 == 0:
        return category.lower()
    if index % 113 == 0:
        return category.upper()
    if index % 157 == 0:
        return f" {category}"
    return category


def messy_date(order_date, index):
    if index % 71 == 0:
        return order_date.strftime("%m/%d/%Y")
    if index % 103 == 0:
        return order_date.strftime("%d-%m-%Y")
    return order_date.strftime("%Y-%m-%d")


def money_text(value, index):
    if index % 127 == 0:
        return f"${value:,.2f}"
    if index % 149 == 0:
        return f"{value:,.2f}"
    return f"{value:.2f}"


def discount_text(value, index):
    if index % 137 == 0:
        return f"{round(value * 100)}%"
    return f"{value:.2f}"


def generate_sales_dataset(output_path=DATA_PATH, rows=650):
    random.seed(SEED)
    output_path = Path(output_path)
    records = []

    for index in range(1, rows + 1):
        region = weighted_region()
        city = random.choice(REGION_CITIES[region])
        product = random.choice(PRODUCTS)
        quantity = random.randint(1, 7)

        if index % 121 == 0:
            quantity = random.randint(25, 55)

        discount = round(random.uniform(0, 0.28), 2)
        if region == "West":
            discount += 0.07
        if product["Category"] == "Furniture":
            discount += 0.04
        if index % 144 == 0:
            discount = 0.65
        discount = min(discount, 0.70)

        order_date = datetime(2024, 1, 1) + timedelta(days=random.randint(0, 545))
        seasonal_boost = 1.25 if order_date.month in [1, 11, 12] else 1.0

        unit_price = product["Base"] * random.uniform(0.85, 1.20) * seasonal_boost
        if region == "West":
            unit_price *= 1.08
        if index % 160 == 0:
            unit_price *= 5

        sales = unit_price * quantity * (1 - discount)

        margin = product["Margin"]
        if region == "West":
            margin -= 0.045
        if discount > 0.25:
            margin -= 0.035
        if product["Category"] == "Furniture":
            margin -= 0.015

        profit = sales * margin

        records.append(
            {
                "OrderID": f"ORD-{10000 + index:05d}",
                "OrderDate": messy_date(order_date, index),
                "CustomerID": "" if index % 167 == 0 else f"C{random.randint(1000, 1179)}",
                "Product": product["Product"].lower() if index % 109 == 0 else product["Product"],
                "Category": messy_category(product["Category"], index),
                "Region": messy_region(region, index),
                "City": "" if index % 181 == 0 else city,
                "Quantity": "" if index % 151 == 0 else quantity,
                "Sales": "" if index % 163 == 0 else money_text(sales, index),
                "Discount": discount_text(discount, index),
                "Profit": "" if index % 139 == 0 else money_text(profit, index),
            }
        )

    records.extend([records[22].copy(), records[118].copy(), records[376].copy()])

    with output_path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=list(records[0].keys()))
        writer.writeheader()
        writer.writerows(records)

    return len(records)


if __name__ == "__main__":
    row_count = generate_sales_dataset()
    print(f"Generated {row_count} rows in {DATA_PATH}")
