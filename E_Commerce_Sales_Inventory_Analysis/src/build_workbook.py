import sqlite3
import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.formatting.rule import CellIsRule, FormulaRule

connection = sqlite3.connect("ecommerce.db")

products = pd.read_sql_query("SELECT * FROM products", connection)
inventory = pd.read_sql_query("SELECT * FROM inventory", connection)
sales = pd.read_sql_query(
    "SELECT product_id, SUM(quantity) AS units_sold, "
    "ROUND(SUM(quantity * unit_price), 2) AS revenue "
    "FROM orders JOIN products USING (product_id) "
    "WHERE fulfilled = 1 GROUP BY product_id",
    connection,
)
region_sales = pd.read_sql_query(
    "SELECT o.region, p.category, ROUND(SUM(o.quantity * p.unit_price), 2) AS revenue "
    "FROM orders o JOIN products p ON o.product_id = p.product_id "
    "WHERE o.fulfilled = 1 GROUP BY o.region, p.category",
    connection,
)
connection.close()

header_font = Font(name="Arial", bold=True, color="FFFFFF")
header_fill = PatternFill("solid", fgColor="1F4E78")
normal_font = Font(name="Arial")

workbook = Workbook()

sheet_products = workbook.active
sheet_products.title = "Products"
sheet_sales = workbook.create_sheet("Sales_By_Product")
sheet_inventory = workbook.create_sheet("Inventory_Check")
sheet_summary = workbook.create_sheet("Summary")
sheet_region = workbook.create_sheet("Region_Category")


def write_table(sheet, dataframe):
    sheet.append(list(dataframe.columns))
    for row in dataframe.itertuples(index=False):
        sheet.append(list(row))
    for cell in sheet[1]:
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")
    for column_cells in sheet.columns:
        longest = max(len(str(cell.value)) if cell.value is not None else 0 for cell in column_cells)
        sheet.column_dimensions[column_cells[0].column_letter].width = min(longest + 3, 30)


write_table(sheet_products, products)
write_table(sheet_sales, sales)

headers = [
    "product_id", "product_name", "category", "stock_on_hand", "reorder_level",
    "units_sold_6m", "avg_monthly_units", "months_of_stock", "lead_time_days", "stock_status",
]
sheet_inventory.append(headers)

total_products = len(inventory)
for index, row in enumerate(inventory.itertuples(index=False), start=2):
    sheet_inventory.cell(row=index, column=1, value=row.product_id)
    sheet_inventory.cell(row=index, column=2, value="=INDEX(Products!$B$2:$B$201,MATCH(A" + str(index) + ",Products!$A$2:$A$201,0))")
    sheet_inventory.cell(row=index, column=3, value="=INDEX(Products!$C$2:$C$201,MATCH(A" + str(index) + ",Products!$A$2:$A$201,0))")
    sheet_inventory.cell(row=index, column=4, value=row.stock_on_hand)
    sheet_inventory.cell(row=index, column=5, value=row.reorder_level)
    sheet_inventory.cell(row=index, column=6, value="=IFERROR(VLOOKUP(A" + str(index) + ",Sales_By_Product!$A$2:$C$201,2,FALSE),0)")
    sheet_inventory.cell(row=index, column=7, value="=F" + str(index) + "/6")
    sheet_inventory.cell(row=index, column=8, value="=IF(G" + str(index) + "=0,0,D" + str(index) + "/G" + str(index) + ")")
    sheet_inventory.cell(row=index, column=9, value="=VLOOKUP(A" + str(index) + ",Products!$A$2:$G$201,7,FALSE)")
    sheet_inventory.cell(row=index, column=10, value="=IF(D" + str(index) + "<=E" + str(index) + ",\"Low Stock\",IF(H" + str(index) + ">3,\"Overstocked\",\"OK\"))")
    sheet_inventory.cell(row=index, column=7).number_format = "0.0"
    sheet_inventory.cell(row=index, column=8).number_format = "0.0"

for cell in sheet_inventory[1]:
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center")
for column_letter, width in zip("ABCDEFGHIJ", [12, 22, 16, 14, 14, 14, 18, 16, 16, 14]):
    sheet_inventory.column_dimensions[column_letter].width = width

last_row = total_products + 1
status_range = "J2:J" + str(last_row)
sheet_inventory.conditional_formatting.add(
    status_range, FormulaRule(formula=['J2="Low Stock"'], fill=PatternFill("solid", bgColor="F8CBAD"))
)
sheet_inventory.conditional_formatting.add(
    status_range, FormulaRule(formula=['J2="Overstocked"'], fill=PatternFill("solid", bgColor="FFE699"))
)
sheet_inventory.freeze_panes = "A2"

sheet_summary["A1"] = "Inventory Summary"
sheet_summary["A1"].font = Font(name="Arial", bold=True, size=14)
summary_rows = [
    ("Total SKUs", "=COUNTA(Inventory_Check!A2:A" + str(last_row) + ")", "0"),
    ("Overstocked SKUs", "=COUNTIF(Inventory_Check!J2:J" + str(last_row) + ",\"Overstocked\")", "0"),
    ("Low stock SKUs", "=COUNTIF(Inventory_Check!J2:J" + str(last_row) + ",\"Low Stock\")", "0"),
    ("Overstocked percent", "=B4/B3", "0.0%"),
    ("Low stock percent", "=B5/B3", "0.0%"),
    ("Total stock units", "=SUM(Inventory_Check!D2:D" + str(last_row) + ")", "#,##0"),
    ("Total revenue", "=SUM(Sales_By_Product!C2:C201)", "#,##0.00"),
]
for offset, (label, formula, number_format) in enumerate(summary_rows, start=3):
    sheet_summary.cell(row=offset, column=1, value=label).font = normal_font
    cell = sheet_summary.cell(row=offset, column=2, value=formula)
    cell.number_format = number_format
    cell.font = normal_font
sheet_summary.column_dimensions["A"].width = 24
sheet_summary.column_dimensions["B"].width = 18

sheet_summary["A12"] = "Notes"
sheet_summary["A12"].font = Font(name="Arial", bold=True)
sheet_summary["A13"] = "Overstocked means stock is more than 3 months of average sales."
sheet_summary["A14"] = "Low stock means stock is at or below the reorder level."
sheet_summary["A15"] = "Data is generated by src/generate_data.py and is not real company data."

categories = sorted(region_sales["category"].unique())
regions = sorted(region_sales["region"].unique())
write_table(sheet_region, region_sales)
sheet_region["F1"] = "Revenue by region (rows) and category (columns)"
sheet_region["F1"].font = Font(name="Arial", bold=True)
sheet_region.cell(row=2, column=6, value="Region")
for column_index, category in enumerate(categories, start=7):
    sheet_region.cell(row=2, column=column_index, value=category)
last_data_row = len(region_sales) + 1
for row_index, region in enumerate(regions, start=3):
    sheet_region.cell(row=row_index, column=6, value=region)
    for column_index in range(7, 7 + len(categories)):
        column_letter = sheet_region.cell(row=2, column=column_index).column_letter
        formula = (
            "=SUMIFS($C$2:$C$" + str(last_data_row) + ",$A$2:$A$" + str(last_data_row)
            + ",$F" + str(row_index) + ",$B$2:$B$" + str(last_data_row) + "," + column_letter + "$2)"
        )
        cell = sheet_region.cell(row=row_index, column=column_index, value=formula)
        cell.number_format = "#,##0"
for cell in sheet_region[2][5:7 + len(categories) - 1]:
    cell.font = header_font
    cell.fill = header_fill
sheet_region.column_dimensions["F"].width = 14
for column_index in range(7, 7 + len(categories)):
    letter = sheet_region.cell(row=2, column=column_index).column_letter
    sheet_region.column_dimensions[letter].width = 16

workbook.save("output/inventory_workbook.xlsx")
print("Workbook saved to output/inventory_workbook.xlsx")
