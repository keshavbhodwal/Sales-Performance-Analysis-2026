# Data Dictionary

This project uses a synthetic retail sales dataset designed for portfolio practice.
It contains 650 original generated rows plus 3 deliberate duplicate rows.

## Columns

- `OrderID`: Unique order identifier.
- `OrderDate`: Date of the order. The raw data includes mixed date formats.
- `CustomerID`: Customer identifier. Some values are intentionally missing.
- `Product`: Product sold. Some values use inconsistent casing.
- `Category`: Product category. Some values use inconsistent casing and spacing.
- `Region`: Sales region. Some values use inconsistent casing and spacing.
- `City`: Customer/order city. Some values are intentionally missing.
- `Quantity`: Number of units sold. Some values are missing and some are outliers.
- `Sales`: Revenue from the order. Some values include currency symbols or commas.
- `Discount`: Discount applied. Some values are decimal format and some use percent format.
- `Profit`: Profit from the order. Some values are missing or formatted as currency.

## Intentional Data Quality Issues

- Missing values
- Duplicate rows
- Mixed date formats
- Currency-formatted numeric values
- Percent-formatted discount values
- Inconsistent text casing
- Outlier sales and quantity values

These issues are included so the project can demonstrate realistic data cleaning.
