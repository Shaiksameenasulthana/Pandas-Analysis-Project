# Pandas Data Analysis Project

A script-based Python project demonstrating practical **Pandas data analysis** with the Global Superstore workbook. The project loads Excel data, checks data quality, summarizes business performance, applies filtering and feature engineering, exports CSV reports, and generates portfolio-ready charts.

> **Project role in my portfolio:** This is a supporting Python/Pandas project. My Global Superstore EDA project is the main business-focused exploratory analysis showcase.

## Project highlights

- Loaded **51,290 order records** and an optional Returns worksheet.
- Checked data dimensions, data types, duplicate rows, and missing values.
- Calculated descriptive statistics and overall sales/profit metrics.
- Analyzed category, subcategory, market, region, customer segment, and shipping performance.
- Summarized monthly sales and profit across the available period.
- Examined the relationship between discount and profit.
- Identified the 10 most and least profitable products by total profit.
- Demonstrated filtering, grouping, binning, and feature engineering.
- Exported analysis tables to CSV and generated five PNG charts.

## Tools and technologies

- Python
- Pandas
- Matplotlib
- xlrd (to read the `.xls` workbook)
- Excel / CSV
- Git and GitHub

## Project structure

```text
Pandas-Analysis-Project/
├── data/
│   └── .gitkeep
├── images/
│   ├── 01_category_performance.png
│   ├── 02_subcategory_profit.png
│   ├── 03_market_performance.png
│   ├── 04_monthly_trends.png
│   └── 05_discount_profit.png
├── outputs/
│   └── .gitkeep
├── src/
│   ├── __init__.py
│   ├── analysis.py
│   └── data_loader.py
├── create_visualizations.py
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Visualizations

### 1. Category performance

![Category performance](images/01_category_performance.png)

### 2. Subcategory profitability

![Subcategory profit](images/02_subcategory_profit.png)

### 3. Market performance

![Market performance](images/03_market_performance.png)

### 4. Monthly sales and profit trends

![Monthly trends](images/04_monthly_trends.png)

### 5. Discount and profit relationship

![Discount and profit](images/05_discount_profit.png)

## Key findings

The figures below are based on the current run of the supplied workbook and the generated analysis reports.

| Metric | Result |
|---|---:|
| Order rows | 51,290 |
| Distinct orders | 25,035 |
| Total sales | 12,642,501.91 |
| Total profit | 1,467,457.29 |
| Overall profit margin | 11.61% |
| Discount-profit correlation | -0.316 |

Additional observations:

- Technology recorded the highest category profit (**663,778.73**).
- APAC recorded the highest market sales (**3,585,744.13**) and market profit (**436,000.05**).
- Tables recorded a total loss of **64,083.39**, making it an area for further investigation.
- Consumer was the highest-sales customer segment.
- The Returns worksheet contained 1,173 rows and the analysis matched 1,172 distinct returned orders to the Orders data.

**Interpretation note:** The discount-profit correlation is negative in this dataset, but correlation does not establish that discounts caused lower profit. The results are descriptive and should be interpreted in the context of product mix, market, order size, and other factors.

**Data quality note:** The source workbook has 41,296 missing Postal Code values in the Orders sheet. These are reported rather than automatically removed. Missing postal codes may be expected for some locations.

## Run the project on Windows

### 1. Clone or download this repository

```powershell
git clone <your-repository-url>
cd Pandas-Analysis-Project
```

### 2. Add the dataset locally

Place the workbook in this location:

```text
data/Global Superstore.xls
```

The workbook must contain an `Orders` worksheet. A `Returns` worksheet is optional. The dataset is intentionally excluded from GitHub; obtain it from an authorized source and follow its redistribution terms.

### 3. Create and activate a virtual environment

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script activation, use Command Prompt instead:

```cmd
.venv\Scripts\activate.bat
```

### 4. Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Run the analysis and generate charts

```powershell
python main.py
```

The program prints the analysis, saves CSV reports in `outputs/`, and generates five charts in `images/`.

## Generated reports

The `outputs/` folder receives CSV files for:

- Missing values and descriptive statistics
- Category, subcategory, market, region, and segment performance
- Shipping mode order counts
- Monthly sales and profit
- Top and bottom 10 products by profit
- Engineered feature examples
- Filtered high-profit orders

The CSV reports are generated locally and excluded from GitHub to keep the repository focused. The five selected PNG charts are committed so visitors can see the results immediately.

## Notes and limitations

- The analysis uses the workbook as supplied; it does not claim to be a production reporting system.
- Profit margin is calculated as total profit divided by total sales.
- Returns analysis counts distinct returned Order IDs that match the Orders worksheet; it does not calculate refunded revenue.
- Postal Code missing values are reported and not imputed.
- The discount-profit correlation is descriptive, not causal.
- The source Excel workbook is not included in this repository.

## Author
Shaik Sameena Sulthana.
GitHub: @Shaiksameenasulthana.
**Python | Pandas | Data Analysis**
