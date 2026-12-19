
# Dirty E-Commerce Data — Data Cleaning, Merging & Analysis

## Project Overview

This project focuses on cleaning, merging and analysing SHEIN e-commerce datasets using Python.

The project involves 21 CSV files containing e-commerce product information. The datasets were inspected to identify data quality issues, cleaned and combined into one master dataset for further analysis.

## Project Objectives

- Perform Exploratory Data Analysis (EDA).
- Identify missing values, inconsistent columns and duplicate records.
- Clean and standardise product data.
- Merge multiple CSV files into one master dataset.
- Perform feature engineering.
- Analyse product categories, prices and discounts.
- Generate reports and visualisations.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- Visual Studio Code
- Git and GitHub
- Microsoft Excel

## Project Structure

- `clean_shein.py` — Performs Exploratory Data Analysis.
- `clean_shein_data.py` — Handles data cleaning, merging, feature engineering and analysis.
- `shein_cleaned_master.csv` — Final cleaned master dataset.
- `EDA Reports/` — Contains exploratory data analysis reports.
- `Cleaning Reports/` — Contains missing-value and duplicate reports.
- `Analysis/` — Contains analysis results and visualisations.
- `SHEIN_Data_Cleaning_Project_Report.docx` — Written project report.
- `Dirty_E-Commerce_Data_Presentation.pptx` — Project presentation.
- `.gitignore` — Specifies files Git should ignore.

## Key Results

- 21 CSV files processed.
- 82,105 initial records.
- 9 different column structures identified.
- 2,876 exact duplicate records removed.
- 79,229 final records.
- 18 columns in the final dataset.
- 4 additional features created.

## Feature Engineering

Four additional features were created:

1. `price_category`
2. `discount_depth`
3. `discounted_price`
4. `title_length`

## Analysis and Visualisation

The project includes analysis of:

- Product count by category.
- Average price by category.
- Average discount by category.

Visualisations were generated using Matplotlib.

## Limitations

- Some columns contained a high percentage of missing values.
- Currency conventions were not independently verified.
- Negative discount values were interpreted as discount percentages and converted to positive values.
- Exact duplicates were removed; near-duplicates were not automatically removed.
- Product categories were inferred from source filenames.

## Conclusion

The project demonstrates how raw e-commerce data can be inspected, cleaned, merged, transformed and analysed to produce a more organised dataset suitable for further analysis.
