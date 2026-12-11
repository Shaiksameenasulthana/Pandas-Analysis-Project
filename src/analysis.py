"""Pandas exploration, manipulation and business-summary functions."""

from pathlib import Path
import pandas as pd


REQUIRED_COLUMNS = [
    "Order ID", "Sales", "Profit", "Shipping Cost", "Discount",
    "Category", "Sub-Category", "Segment", "City", "State",
    "Country", "Region", "Market", "Customer ID", "Customer Name",
    "Ship Mode", "Order Date"
]


def _prepare_data(orders: pd.DataFrame) -> pd.DataFrame:
    """Return a prepared copy; do not modify the source DataFrame in place."""
    df = orders.copy()
    df.columns = df.columns.astype(str).str.strip()

    missing_columns = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing_columns:
        raise ValueError(
            "The Orders sheet is missing expected columns: "
            + ", ".join(missing_columns)
        )

    for col in ["Sales", "Profit", "Shipping Cost", "Discount"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    return df


def _save_csv(data: pd.DataFrame, output_dir: Path, filename: str):
    data.to_csv(output_dir / filename, index=True, encoding="utf-8-sig")


def run_analysis(orders: pd.DataFrame, returns: pd.DataFrame | None, output_dir: Path):
    """Run the project analysis and save useful CSV outputs."""
    output_dir.mkdir(parents=True, exist_ok=True)
    df = _prepare_data(orders)

    print("\n1. DATA OVERVIEW")
    print("-" * 45)
    print(f"Rows: {len(df):,}")
    print(f"Columns: {df.shape[1]}")
    print(f"Duplicate rows: {df.duplicated().sum():,}")
    print("\nColumn data types:")
    print(df.dtypes.to_string())
    print("\nMissing values:")
    missing = df.isna().sum().rename("Missing Values").to_frame()
    print(missing.to_string())
    _save_csv(missing, output_dir, "missing_values_report.csv")

    print("\n2. DESCRIPTIVE STATISTICS")
    print("-" * 45)
    print(df[["Sales", "Profit", "Discount", "Shipping Cost"]].describe().round(2))
    stats = df[["Sales", "Profit", "Discount", "Shipping Cost"]].describe().round(2)
    stats.to_csv(output_dir / "descriptive_statistics.csv")

    print("\n3. OVERALL BUSINESS SUMMARY")
    print("-" * 45)
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    profit_margin = (total_profit / total_sales * 100) if total_sales else float("nan")
    print(f"Total sales: {total_sales:,.2f}")
    print(f"Total profit: {total_profit:,.2f}")
    print(f"Distinct orders: {total_orders:,}")
    print(f"Overall profit margin: {profit_margin:.2f}%")

    print("\n4. CATEGORY PERFORMANCE")
    print("-" * 45)
    category = df.groupby("Category").agg(
        Sales=("Sales", "sum"),
        Profit=("Profit", "sum"),
        Average_Discount=("Discount", "mean"),
    )
    category["Profit Margin %"] = (category["Profit"] / category["Sales"] * 100).where(
        category["Sales"].ne(0)
    )
    category["Sales Contribution %"] = (
        category["Sales"] / total_sales * 100 if total_sales else float("nan")
    )
    category = category.sort_values("Profit", ascending=False)
    print(category.round(2).to_string())
    _save_csv(category.round(2), output_dir, "category_performance.csv")

    print("\n5. SUB-CATEGORY PERFORMANCE")
    print("-" * 45)
    subcategory = df.groupby("Sub-Category").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).sort_values("Profit", ascending=False)
    print(subcategory.round(2).to_string())
    _save_csv(subcategory.round(2), output_dir, "subcategory_performance.csv")

    print("\n6. MARKET AND REGION PERFORMANCE")
    print("-" * 45)
    market = df.groupby("Market").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).sort_values("Profit", ascending=False)
    print(market.round(2).to_string())
    _save_csv(market.round(2), output_dir, "market_performance.csv")

    region = df.groupby("Region").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum"),
        Shipping_Cost=("Shipping Cost", "sum")
    ).sort_values("Profit", ascending=False)
    _save_csv(region.round(2), output_dir, "region_performance.csv")

    print("\n7. SEGMENT AND SHIPPING ANALYSIS")
    print("-" * 45)
    segment = df.groupby("Segment").agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).sort_values("Sales", ascending=False)
    shipping = df.groupby("Ship Mode")["Order ID"].nunique().sort_values(ascending=False)
    print("Segment summary:\n", segment.round(2).to_string())
    print("\nDistinct orders by shipping mode:\n", shipping.to_string())
    _save_csv(segment.round(2), output_dir, "segment_performance.csv")
    _save_csv(shipping.to_frame("Distinct Orders"), output_dir, "shipping_mode_orders.csv")

    print("\n8. MONTHLY SALES AND PROFIT")
    print("-" * 45)
    monthly = (
        df.dropna(subset=["Order Date"])
          .set_index("Order Date")
          .resample("MS")[["Sales", "Profit"]]
          .sum()
    )
    print(monthly.head(12).round(2).to_string())
    monthly.to_csv(output_dir / "monthly_sales_profit.csv")

    print("\n9. DISCOUNT AND PROFIT RELATIONSHIP")
    print("-" * 45)
    correlation = df[["Discount", "Profit"]].corr().iloc[0, 1]
    print(f"Correlation between Discount and Profit: {correlation:.3f}")
    print("Interpretation: correlation indicates association, not causation.")

    print("\n10. TOP AND BOTTOM PRODUCTS BY PROFIT")
    print("-" * 45)
    products = df.groupby("Product Name")["Profit"].sum().sort_values()
    bottom_products = products.head(10).to_frame("Total Profit")
    top_products = products.tail(10).sort_values(ascending=False).to_frame("Total Profit")
    print("Bottom 10 products:\n", bottom_products.round(2).to_string())
    print("\nTop 10 products:\n", top_products.round(2).to_string())
    _save_csv(bottom_products.round(2), output_dir, "bottom_10_products.csv")
    _save_csv(top_products.round(2), output_dir, "top_10_products.csv")

    print("\n11. PANDAS FEATURE ENGINEERING EXAMPLES")
    print("-" * 45)
    # Create new columns without overwriting original business fields.
    df["City_Segment"] = df["City"].astype("string") + " - " + df["Segment"].astype("string")
    df["Sales Group"] = pd.cut(
        df["Sales"], bins=[-float("inf"), 500, 1000, float("inf")],
        labels=["Low", "Medium", "High"]
    )
    df["Profit Group"] = pd.cut(
        df["Profit"], bins=[-float("inf"), 0, 500, 1000, float("inf")],
        labels=["Loss", "Low", "Medium", "High"]
    )
    df["Discount Group"] = pd.cut(
        df["Discount"], bins=[-float("inf"), 0.25, 0.5, float("inf")],
        labels=["Low", "Medium", "High"]
    )
    print(df[["City", "Segment", "City_Segment", "Sales Group", "Profit Group", "Discount Group"]].head(10))
    df[["Order ID", "City_Segment", "Sales Group", "Profit Group", "Discount Group"]].to_csv(
        output_dir / "engineered_features_sample.csv", index=False, encoding="utf-8-sig"
    )

    print("\n12. FILTERING EXAMPLE")
    print("-" * 45)
    high_profit = df.loc[
        (df["Profit"] > 1000) & (df["Shipping Cost"] < 600),
        ["Order ID", "City", "Category", "Sales", "Profit", "Shipping Cost"]
    ]
    print(f"Orders with Profit > 1,000 and Shipping Cost < 600: {len(high_profit):,}")
    high_profit.to_csv(output_dir / "filtered_high_profit_orders.csv", index=False, encoding="utf-8-sig")

    print("\n13. RETURNS SUMMARY")
    print("-" * 45)
    if returns is not None and "Order ID" in returns.columns:
        returned_ids = returns["Order ID"].dropna().astype(str).unique()
        order_ids = df["Order ID"].dropna().astype(str)
        returned_order_count = order_ids[order_ids.isin(returned_ids)].nunique()
        returned_share = returned_order_count / total_orders * 100 if total_orders else 0
        print(f"Distinct returned orders: {returned_order_count:,}")
        print(f"Distinct orders: {total_orders:,}")
        print(f"Returned order share: {returned_share:.2f}%")
    else:
        print("Returns worksheet not available or does not contain Order ID; skipped.")

    print("\n14. KEY BUSINESS QUESTION ANSWERS")
    print("-" * 45)
    print("City with lowest total profit:", df.groupby("City")["Profit"].sum().idxmin())
    print("State with highest total profit:", df.groupby("State")["Profit"].sum().idxmax())
    print("Segment with highest sales:", df.groupby("Segment")["Sales"].sum().idxmax())
    print("Most frequently appearing customer:", df["Customer Name"].value_counts().idxmax())
    print("Market with lowest sales:", df.groupby("Market")["Sales"].sum().idxmin())
    print("Market with highest sales:", df.groupby("Market")["Sales"].sum().idxmax())
    print("Number of distinct categories:", df["Category"].nunique())
    print("Number of distinct sub-categories:", df["Sub-Category"].nunique())
    print("Number of distinct markets:", df["Market"].nunique())
    print("Number of distinct customers:", df["Customer ID"].nunique())

    print("\nCSV reports have been saved to the outputs folder.")
