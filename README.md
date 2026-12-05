# Customer Data Cleaning & Excel Reporting Pipeline

A practical Python data cleaning and reporting pipeline built with **pandas** and **openpyxl** to transform messy raw customer CSV files into clean, structured, and auto-sized Excel spreadsheets (`.xlsx`) ready for analysis and business reporting.

## Overview & Business Value

In real-world analytics workflows, raw data exports often contain formatting inconsistencies, duplicate columns or rows, invalid data types, and out-of-range values that distort reports. This script automates the preprocessing stage so downstream analysis and Excel review start from reliable, standardized data.

### Key Capabilities
* **Schema & Duplicate Cleanup:** Standardizes column header casing, removes duplicate columns and stray index columns (`Unnamed`), and drops exact duplicate rows.
* **Text & Category Standardization:** Cleans whitespace, normalizes casing, replaces spaces with underscores where appropriate, and unifies categorical labels (`m` / `f` to `male` / `female`).
* **Type Validation & Outlier Filtering:** Coerces `Age` and `Rating` to numeric values, filters out unrealistic values outside expected ranges while preserving missing entries (`NaN`), and parses `Purchasedate` into `datetime`.
* **Presentation-Ready Excel Export:** Automatically creates the output folder and exports a single formatted `.xlsx` file with dynamic column widths so dates and labels display clearly without `###` truncation.

## Tech Stack
* **Language:** Python
* **Libraries:** `pandas`, `openpyxl`, `os`
* **Tools:** VS Code, Git & GitHub

## Project Structure
```text
.
├── data/
│   └── new_table.xlsx                 # Clean output with auto-fitted column widths
├── fake_customer_data_with_errors.csv # Sample raw dataset with data quality issues
├── program.py                         # Main cleaning and export pipeline
├── requirements.txt                   # Project dependencies
└── README.md                          # Documentation
.
├── data/
│   └── new_table.xlsx                # Generated cleaned Excel output
├── fake_customer_data_with_errors.csv # Raw input dataset
├── program.py                        # Main data cleaning and export script
├── requirements.txt                  # Python dependencies
└── README.md                         # Project documentation
