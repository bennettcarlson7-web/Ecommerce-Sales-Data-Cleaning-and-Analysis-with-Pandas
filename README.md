# Ecommerce Sales Data Cleaning and Analysis with Pandas

## Project Title
Ecommerce Sales Data Cleaning and Analysis with Pandas

## Project Scenario
This project is for a small ecommerce company. The raw sales dataset contains missing values, duplicate rows, inconsistent category names, and invalid prices. The goal is to clean the data and generate useful business insights with Pandas.

## Dataset Problems
The raw dataset includes:

- Missing price values
- Duplicate rows
- Negative prices
- Inconsistent category names such as `electronics` and `Electronics`

## Project Structure
```text
pandas-sales-project/
│
├── data/
│   ├── sales.csv
│   ├── sales_cleaned.csv
│   └── revenue_by_category.csv
│
├── notebooks/
│   └── sales_analysis.ipynb
│
├── scripts/
│   └── sales_analysis.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Cleaning Steps
The script performs these steps:

1. Loads the raw `sales.csv` file.
2. Standardizes product category names.
3. Removes duplicate rows.
4. Converts quantity and price columns to numeric values.
5. Removes rows with missing prices.
6. Removes rows with negative prices.
7. Creates a `revenue` column using `quantity * price`.
8. Groups revenue by category.

## Expected Output
Revenue by category:

| Category | Revenue |
|---|---:|
| Electronics | 1500 |
| Furniture | 450 |
| Kitchen | 100 |
| Office | 45 |

## How to Run
Install dependencies:

```bash
pip install -r requirements.txt
```

Run the analysis script:

```bash
python scripts/sales_analysis.py
```

Open the notebook:

```bash
jupyter notebook notebooks/sales_analysis.ipynb
```

## Output Files
After running the script, these files are created or updated:

- `data/sales_cleaned.csv`
- `data/revenue_by_category.csv`

## Business Insight
Electronics generated the highest revenue. Furniture was second, while Kitchen and Office had smaller revenue totals. This helps the business understand which product categories are currently driving sales.
