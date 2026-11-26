# E-Commerce Sales and Inventory Analysis

This project analyses order transactions and inventory levels for an online store. I used SQL to answer sales questions and Excel to build an inventory workbook that flags overstocked and low-stock products.

## Important note about the data

I do not have access to real company data, so `src/generate_data.py` creates a made-up dataset (200 products, 45,500 orders over 6 months, and stock levels). All numbers in the output files come from this generated data and are only for practice. If you have your own data, replace the CSV files in the `data` folder and keep the same column names.

## Technologies used

- Python (pandas, numpy)
- SQL (SQLite)
- Microsoft Excel (built with openpyxl)

## What the project does

- Loads products, orders and inventory into a SQLite database.
- Runs 16 reusable SQL query files from the `sql` folder (JOIN, GROUP BY, HAVING, subqueries and aggregate functions) and saves each result as a CSV in `output`.
- Builds an Excel workbook with:
  - Products and Sales_By_Product sheets
  - Inventory_Check sheet that uses INDEX-MATCH and VLOOKUP to pull data from the other sheets
  - A stock status column (Low Stock, Overstocked, OK) with conditional formatting
  - A Summary sheet with counts and percentages
  - A Region_Category sheet with a SUMIFS table of revenue by region and category

## Folder structure

```
E_Commerce_Sales_Inventory_Analysis/
    data/               generated CSV files
    sql/                the SQL query files
    src/                python scripts
    output/             query results and the Excel workbook
    requirements.txt
    README.md
```

## How to run

1. Install Python 3.9 or higher.
2. Install the packages:

```
pip install -r requirements.txt
```

3. Run the scripts in this order from the project folder:

```
python src/generate_data.py
python src/load_to_sqlite.py
python src/run_queries.py
python src/build_workbook.py
```

4. Open `output/inventory_workbook.xlsx` in Excel.

## Results from my last run (on the generated data)

- 45,500 orders loaded, 43,670 of them fulfilled
- 200 products: 30 flagged Overstocked (15%) and 20 flagged Low Stock (10%)
- The Excel summary counts match the SQL results in `14_overstocked_products.csv` and `13_low_stock_products.csv`

The data is random, so these numbers are not real business results.

## Things to know

- Overstocked means stock is more than 3 months of average sales. Low stock means stock is at or below the reorder level. These are my own simple rules.
- Pivot Tables are not created by the script because openpyxl cannot make them. The Region_Category sheet uses SUMIFS to give a similar table. To make a real Pivot Table, open the workbook in Excel, select the Region_Category data in columns A to C and use Insert > PivotTable.
- XLOOKUP is not used in the workbook. I used INDEX-MATCH and VLOOKUP so the formulas could be checked with LibreOffice.
- The formulas were recalculated with LibreOffice and there were no formula errors. I have not opened the file in desktop Excel.
- I have not measured any reduction in reporting time. The SQL files are reusable templates and nothing more is claimed about them.
