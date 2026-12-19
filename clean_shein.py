

import pandas as pd
import os
import glob

# Locate the original SHEIN CSV files
data_folder =r"C:\Users\USER\Data-Engineering\projects\data\raw\archive (4)"

# Find all CSV fikes automatically
csv_files =glob.glob(os.path.join(data_folder, "*.csv"))

print("Number of CSV files found:", len(csv_files))
# STAGE 1: DATA LOADING AND EXPLORATION (EDA)


# Create a folder for EDA reports
report_folder = r"C:\Users\USER\Data-Engineering\Projects\data\raw\reports"
os.makedirs(report_folder, exist_ok=True)

# Store results from each CSV file
file_summary = []
column_summary = []
all_columns = {}
formatting_summary =[]

# Load and inspect each CSV file individually
for file in csv_files:
    try:
        df = pd.read_csv(file)

        filename = os.path.basename(file)

        # Check formatting issues
        text_columns = df.select_dtypes(include=["object"])

        whitespace_issues = sum(
            text_columns[col].astype(str).str.contains(
                r"^\s|\s$", regex=True
            ).sum()
            for col in text_columns.columns
        ) 

        empty_strings = sum(
            text_columns[col].astype(str).str.strip().eq("").sum()
            for col in text_columns.columns
        )

        # Check exact duplicates
        exact_duplicates = df.duplicated().sum()

        # Check possible near duplicates
        near_duplicates = 0

        title_columns = [
            col for col in ["goods-title-link", "rank-title"]
            if col in df.columns
        ]

        if title_columns and "price" in df.columns:
            near_duplicates = df.duplicated(
                subset=[title_columns[0], "price"]
            ).sum()

        # Store results
        formatting_summary.append({
            "File": filename,
            "Text_Whitespace_Issues": whitespace_issues,
            "Empty_Strings": empty_strings,
            "Exact_Duplicates": exact_duplicates,
            "Possible_Near_Duplicates": near_duplicates
        })

        # Record the columns in each file
        all_columns[filename] = list(df.columns)

        # Profile each file
        file_summary.append({
                "File": filename,
                "Rows": len(df),
                "Columns": len(df.columns),
                "Column_Names": ", ".join(df.columns),
                "Exact_Duplicates": df.duplicated().sum(),
                "Completely_Empty_Rows": df.isna().all(axis=1).sum()
            })

        # Inspect each column
        for col in df.columns:
            column_summary.append({
                "File": filename,
                "Column": col,
                "Data_Type": str(df[col].dtype),
                "Missing_Values": df[col].isna().sum(),
                "Missing_Percentage": round(
                    df[col].isna().mean() * 100, 2
                ),
                "Unique_Values": df[col].nunique()
            })

        print("Inspected:", filename)

    except Exception as e:
        print("Error reading", file, ":", e)

# Save file-level summary
pd.DataFrame(file_summary).to_csv(
    os.path.join(report_folder, "eda_file_summary.csv"),
    index=False
)

# Save column-level summary
pd.DataFrame(column_summary).to_csv(
    os.path.join(report_folder, "eda_column_summary.csv"),
    index=False
)
pd.DataFrame(formatting_summary).to_csv(
    os.path.join(report_folder, "eda_formatting_duplicates.csv"),
    index =False
)

# Compare column structures
column_sets = {
    filename: set(columns)
    for filename, columns in all_columns.items()
}

schema_groups = {}

for filename, columns in column_sets.items():
    schema_key = tuple(sorted(columns))
    schema_groups.setdefault(schema_key, []).append(filename)

with open(
    os.path.join(report_folder, "eda_schema_comparison.txt"),
    "w",
    encoding="utf-8"
) as report:

    report.write("EDA SCHEMA COMPARISON\n\n")
    report.write(f"Files inspected: {len(csv_files)}\n")
    report.write(f"Different column structures: {len(schema_groups)}\n\n")

    for number, (columns, files) in enumerate(
        schema_groups.items(), start=1
    ):
        report.write(f"STRUCTURE {number}\n")
        report.write(f"Columns: {', '.join(columns)}\n")
        report.write(f"Files: {', '.join(files)}\n\n")

print("\nEDA inspection completed.")
print("Reports saved in:", report_folder)
