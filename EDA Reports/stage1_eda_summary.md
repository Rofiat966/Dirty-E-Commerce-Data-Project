# STAGE 1: DATA LOADING AND EXPLORATION (EDA)

## 1. Introduction

The first stage of this project focuses on Data Loading and Exploratory Data Analysis (EDA) of the SHEIN e-commerce dataset. The purpose of this stage is to understand the structure, content, and quality of the original data before carrying out any cleaning or transformation.

The dataset consists of multiple CSV files containing product information from different e-commerce categories. Each file was loaded and examined individually using Python and the Pandas library.

## 2. Dataset Overview

A total of 21 CSV files were identified in the raw dataset folder.

Each CSV file was loaded programmatically using a Python loop rather than loading the files manually. This approach made the exploration process more efficient and reproducible.

The following information was collected for each file:

- Number of rows.
- Number of columns.
- Column names.
- Data types.
- Missing values.
- Exact duplicate records.
- Completely empty rows.

## 3. Data Profiling

Each file was profiled individually to understand its structure and identify differences between the datasets.

The profiling process examined the number of records, available columns, data types, and unique values in each column.

The results were saved in:

- `eda_file_summary.csv`
- `eda_column_summary.csv`

These files contain the detailed profiling results for the individual CSV files.

## 4. Column Consistency Across Files

The column structures of the 21 CSV files were compared to determine whether they contained consistent columns.

The schema comparison identified differences in the column names and structures across the files.

Files with identical column structures were grouped together, while files with different structures were documented separately.

The results were saved in `eda_schema_comparison.txt`.
### Actual Finding

The schema comparison identified **9 different column structures** across the 21 CSV files. This indicates that the files do not all contain the same set of columns. Some files share identical structures, while others have differences in their available columns.

This finding will be important during the data merging stage because the column structures will need to be aligned before the files can be combined.

## 5. Missing Values

Missing values were examined in each column of every CSV file.

The analysis recorded the number and percentage of missing values to identify columns with incomplete information.

This examination is important because missing data may affect the accuracy of future analysis and may require appropriate treatment during the cleaning stage.

Detailed missing-value results are available in `eda_column_summary.csv`.
### Actual Finding

In the `us-s-shein-baby-and-maternity.csv` file, the `goods-title-link--jump` column contains 4,394 missing values. This indicates that some product records in this category do not have information in this field. The missing values will be investigated during the data cleaning stage to determine the appropriate treatment.

In the `us-s-shein-appliances` file, the `goods-title-link--jump` and `goods-title-link--jump href` columns each contain 3,946 missing values. These missing entries indicate incomplete product information in the Appliances dataset and will be investigated during the cleaning stage.

## 6. Formatting Issues

The dataset was examined for obvious formatting inconsistencies.

The checks included:

- Unnecessary leading or trailing spaces in column names.
- Unnecessary leading or trailing spaces in text values.
- Empty text fields.
- Inconsistent data representations that may require further investigation.

No formatting changes were made during this stage.
### Actual Finding

The formatting inspection of the `us-s-shein-baby-and-maternity` file detected 0 text-whitespace issues. This means no leading or trailing whitespace was identified in its text fields by the check performed.

The formatting inspection of the `us-s-shein-appliances` file detected 0 text-whitespace issues in its text fields.

## 7. Duplicate Records

Duplicate records were investigated to identify repeated product entries.

Two types of duplicates were considered:

- **Exact duplicates:** Records in which all column values are identical.
- **Possible near duplicates:** Records with matching product titles and prices.

These checks help identify repeated or potentially similar product records that may need further investigation during the cleaning stage.

The detailed results were saved in `eda_formatting_duplicates.csv`.

The inspection also identified 265 possible near-duplicate records in the Appliances dataset based on matching product titles and prices. These records will be investigated during data cleaning.

### Actual Finding

The `us-s-shein-baby-and-maternity` file contains 18 exact duplicate records. These are records in which all column values are identical. They have been identified for further investigation during the data cleaning stage.
The inspection also identified 48 possible near-duplicate records based on matching product titles and prices. These records will require further investigation during the cleaning stage to determine whether they represent repeated products or legitimate product variations.

The `us-s-shein-appliances` file contains 209 exact duplicate records, where all column values are identical. These records have been identified for further investigation during data cleaning.
## 8. Data Quality Summary Table

The following table summarises the main areas examined during the EDA stage.

| Data Quality Area | Inspection Performed | Purpose |
|---|---|---|
| Dataset loading | Loaded all 21 CSV files individually | Confirm that all files can be accessed |
| Dataset profiling | Examined rows, columns and data types | Understand the structure of each file |
| Column consistency | Compared column structures across files | Identify schema differences |
| Missing values | Checked missing values in each column | Identify incomplete information |
| Formatting issues | Checked whitespace and empty text fields | Identify formatting inconsistencies |
| Duplicate records | Checked exact and possible near duplicates | Identify repeated product records |

## 9. EDA Conclusion

The exploratory data analysis provided an initial understanding of the SHEIN e-commerce dataset before cleaning.

The inspection examined the individual CSV files, their structures, column consistency, missing values, formatting issues, and possible duplicate records.

The findings from this stage will guide the next stage of the project, which involves data cleaning and preparation.

**Important:** No original dataset was cleaned, modified, merged, or deleted during this EDA stage. All original files were preserved.


