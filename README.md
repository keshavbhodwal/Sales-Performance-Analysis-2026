# Sales Performance Analysis using Python

## Problem Statement

This project analyzes retail sales performance across regions, categories, products, customers, cities, and time. The goal is to clean a messy sales dataset, build business metrics, identify revenue and margin patterns, and create visual insights that support better pricing and sales decisions.

## Why This Project Matters

Recruiters do not only look for Pandas syntax. They look for whether you can use data to answer business questions.

This project focuses on questions such as:

- Which region generates the highest revenue?
- Which region has weaker profit margins despite strong sales?
- Which categories and products drive performance?
- How does revenue change over time?
- Do high discounts reduce profitability?

## Dataset

The project includes a generated retail sales dataset with 650+ rows.

Columns include:

- `OrderID`
- `OrderDate`
- `CustomerID`
- `Product`
- `Category`
- `Region`
- `City`
- `Quantity`
- `Sales`
- `Discount`
- `Profit`

The dataset intentionally includes realistic data quality issues:

- Missing values
- Duplicate rows
- Mixed date formats
- Currency-formatted numeric values
- Percent-formatted discounts
- Inconsistent text casing and spacing
- Sales and quantity outliers

See [data_dictionary.md](data_dictionary.md) for column details.

## Tools Used

- Python
- Pandas
- Matplotlib
- Jupyter Notebook

## Project Structure

```text
sales-performance-analysis-python/
|
|-- data.csv
|-- generate_dataset.py
|-- analysis.py
|-- analysis.ipynb
|-- data_dictionary.md
|-- charts/
|   |-- revenue_by_region.png
|   |-- profit_margin_by_region.png
|   |-- category_revenue.png
|   |-- monthly_revenue_trend.png
|   |-- top_10_products_by_revenue.png
|   |-- top_10_cities_by_revenue.png
|-- README.md
|-- requirements.txt
```

## Steps Performed

1. Generated a realistic 650+ row retail sales dataset.
2. Loaded the dataset using Pandas.
3. Audited missing values, duplicate rows, and inconsistent data types.
4. Removed duplicate records.
5. Standardized text columns such as region, category, city, and product.
6. Converted mixed date formats into datetime.
7. Cleaned currency-formatted sales and profit columns.
8. Cleaned decimal and percent discount formats.
9. Filled missing values using business-friendly rules.
10. Created new analysis features:
    - `Revenue`
    - `Profit_Margin`
    - `Month`
    - `Year`
    - `Quarter`
    - `Average_Order_Value`
    - `High_Discount_Flag`
    - `Sales_Outlier_Flag`
11. Analyzed performance by region, category, product, city, month, and discount level.
12. Created dashboard-style charts.
13. Wrote business insights and recommendations.

## Key Business Insights

- West generates the highest revenue, but it has weaker profit margins compared with stronger-margin regions.
- This suggests a possible pricing, discounting, or product mix inefficiency in the West region.
- High-discount orders should be monitored because they can reduce profit margin.
- Category and product analysis helps identify where the business should focus sales and inventory efforts.
- Monthly revenue trends help leadership understand seasonal patterns and performance changes over time.

## Business Recommendation

The business should review pricing, discount strategy, and product mix in the West region. High revenue is useful, but if margin is weak, the business may be buying growth through discounts instead of earning efficient profit.

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Generate the larger dataset:

```bash
python generate_dataset.py
```

Run the analysis:

```bash
python analysis.py
```

Note: `analysis.py` automatically regenerates `data.csv` if it detects the old small practice dataset.

The generated charts will be saved inside the `charts/` folder.

## Resume Bullet

Built a Sales Performance Analysis project using Python, Pandas, and Matplotlib on a 650+ row retail dataset with missing values, duplicates, inconsistent formats, outliers, feature engineering, time-based analysis, dashboard-style visualizations, and business recommendations.
