"""
Ecommerce Sales Data Cleaning and Analysis with Pandas

This script cleans the raw ecommerce sales data and creates business insights.
It handles missing values, duplicate rows, inconsistent categories, and invalid prices.
"""

from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RAW_FILE = DATA_DIR / "sales.csv"
CLEANED_FILE = DATA_DIR / "sales_cleaned.csv"
SUMMARY_FILE = DATA_DIR / "revenue_by_category.csv"


def load_data(file_path: Path) -> pd.DataFrame:
    """Load the raw sales CSV file."""
    return pd.read_csv(file_path)


def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean sales data by fixing categories, duplicates, missing values, and invalid prices."""
    cleaned_df = df.copy()

    # Normalize category names: electronics -> Electronics
    cleaned_df["category"] = cleaned_df["category"].str.strip().str.title()

    # Convert quantity and price to numeric values
    cleaned_df["quantity"] = pd.to_numeric(cleaned_df["quantity"], errors="coerce")
    cleaned_df["price"] = pd.to_numeric(cleaned_df["price"], errors="coerce")

    # Remove exact duplicate rows
    cleaned_df = cleaned_df.drop_duplicates()

    # Remove rows with missing price or invalid negative price
    cleaned_df = cleaned_df.dropna(subset=["price"])
    cleaned_df = cleaned_df[cleaned_df["price"] >= 0]

    # Add revenue column
    cleaned_df["revenue"] = cleaned_df["quantity"] * cleaned_df["price"]

    return cleaned_df


def get_revenue_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate total revenue by product category."""
    return (
        df.groupby("category", as_index=False)["revenue"]
        .sum()
        .sort_values("revenue", ascending=False)
    )


def main() -> None:
    DATA_DIR.mkdir(exist_ok=True)

    raw_df = load_data(RAW_FILE)
    cleaned_df = clean_sales_data(raw_df)
    revenue_by_category = get_revenue_by_category(cleaned_df)

    cleaned_df.to_csv(CLEANED_FILE, index=False)
    revenue_by_category.to_csv(SUMMARY_FILE, index=False)

    print("Cleaned data saved to:", CLEANED_FILE)
    print("Revenue summary saved to:", SUMMARY_FILE)
    print("\nRevenue by Category")
    print(revenue_by_category.to_string(index=False))


if __name__ == "__main__":
    main()
