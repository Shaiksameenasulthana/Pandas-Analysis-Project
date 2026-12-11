"""Functions for loading and validating the Global Superstore workbook."""

from pathlib import Path
import pandas as pd


def load_workbook(file_path: Path):
    """Load Orders and optional Returns sheets from the Excel workbook."""
    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}\n"
            "Place 'Global Superstore.xls' inside the project's data folder."
        )

    workbook = pd.ExcelFile(file_path)
    sheet_lookup = {name.strip().lower(): name for name in workbook.sheet_names}

    orders_sheet = sheet_lookup.get("orders")
    if orders_sheet is None:
        raise ValueError(
            "The workbook must contain an 'Orders' worksheet. "
            f"Available sheets: {workbook.sheet_names}"
        )

    orders = pd.read_excel(file_path, sheet_name=orders_sheet)
    orders.columns = orders.columns.astype(str).str.strip()

    returns = None
    returns_sheet = sheet_lookup.get("returns")
    if returns_sheet:
        returns = pd.read_excel(file_path, sheet_name=returns_sheet)
        returns.columns = returns.columns.astype(str).str.strip()

    print(f"Loaded Orders sheet: {orders.shape[0]:,} rows, {orders.shape[1]} columns")
    if returns is not None:
        print(f"Loaded Returns sheet: {returns.shape[0]:,} rows, {returns.shape[1]} columns")
    else:
        print("No Returns sheet found. Returns analysis will be skipped.")

    return orders, returns
