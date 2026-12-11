"""Entry point for the Pandas data analysis project."""

from pathlib import Path
from src.data_loader import load_workbook
from src.analysis import run_analysis

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "Global Superstore.xls"
OUTPUT_DIR = BASE_DIR / "outputs"


def main():
    print("=" * 65)
    print("PANDAS DATA ANALYSIS PROJECT")
    print("=" * 65)

    orders, returns = load_workbook(DATA_FILE)
    run_analysis(orders, returns, OUTPUT_DIR)

    print("\nAnalysis completed.")
    print(f"Results saved in: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
