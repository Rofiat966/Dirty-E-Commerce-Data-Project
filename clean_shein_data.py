import pandas as pd
import os
import glob

# Original SHEIN dataset folder
data_folder = r"C:\Users\USER\Data-Engineering\Projects\data\raw\archive (4)"

# Folder for cleaned data
output_folder = r"C:\Users\USER\Data-Engineering\Projects\data\processed\cleaned"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Find all CSV files
csv_files = glob.glob(os.path.join(data_folder, "*.csv"))

print("Number of CSV files found:", len(csv_files))
print("Cleaning output folder:", output_folder)


# STEP 2: IDENTIFY MISSING VALUES

missing_value_results = []

for file in csv_files:
    df = pd.read_csv(file)
    filename = os.path.basename(file)

    for column in df.columns:
        missing_count = df[column].isna().sum()
        missing_percentage = round(
            (missing_count / len(df)) * 100, 2
        ) if len(df) > 0 else 0

        missing_value_results.append({
            "File": filename,
            "Column": column,
            "Missing_Values": missing_count,
            "Missing_Percentage": missing_percentage
        })

# Save missing value report
missing_report = os.path.join(
    output_folder,
    "missing_values_report.csv"
)

pd.DataFrame(missing_value_results).to_csv(
    missing_report,
    index=False
)

print("Missing value inspection completed.")
print("Report saved to:", missing_report)

# STEP 3: CHECK NON-MISSING VALUES

for file in csv_files:
    df = pd.read_csv(file)
    filename = os.path.basename(file)

    for column in ["goods-title-link--jump", "goods-title-link--jump href"]:
        if column in df.columns:
            print("\nFile:", filename)
            print("Column:", column)
            print("Non-missing values:")
            print(df[column].dropna().head(5).to_list())

# STEP 4: HANDLE HIGHLY MISSING COLUMNS

# Keep these columns because their available values contain useful information.
# Missing values will remain blank; no artificial values will be inserted.

print("\nMissing-value decision:")
print("goods-title-link--jump: Retain available product descriptions.")
print("goods-title-link--jump href: Retain available product URLs.")
print("Missing values will remain blank.")

# CHECK THE rank title COLUMN

for file in csv_files:
    df = pd.read_csv(file)

    if "rank title" in df.columns:
        print("\nFile:", os.path.basename(file))
        print("Available rank title values:")
        print(df["rank title"].dropna().head(5).to_list())

# rank title has 90.58% missing values.
# Retain available values and leave missing values blank.

# STEP 5: STANDARDIZE COLUMN NAMES AND TEXT

for file in csv_files:
    df = pd.read_csv(file)

    # Remove unnecessary spaces from column names
    df.columns = df.columns.str.strip()

    # Remove unnecessary spaces from text values
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].str.strip()

print("Text cleaning completed.")

# STEP 6: IDENTIFY PRICE AND DISCOUNT COLUMNS

for file in csv_files:
    df = pd.read_csv(file)

    print("\nFile:", os.path.basename(file))

    for column in df.columns:
        if "price" in column.lower() or "discount" in column.lower():
            print("Relevant column:", column)

# STEP 7: CLEAN PRICE AND DISCOUNT COLUMNS

for file in csv_files:
    df = pd.read_csv(file)

    # Convert price to numeric values
    df["price"] = (
        df["price"].astype(str)
        .str.replace(r"[^0-9.-]", "", regex=True)
    )
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Convert discount to numeric values
    df["discount"] = (
        df["discount"].astype(str)
        .str.replace("%", "", regex=False)
        .str.replace(r"[^0-9.-]", "", regex=True)
    )
    df["discount"] = pd.to_numeric(df["discount"], errors="coerce")

    print("Processed:", os.path.basename(file))

print("Price and discount cleaning completed.")

# STEP 8: CLEAN AND MERGE ALL DATASETS

cleaned_data = []

for file in csv_files:
    df = pd.read_csv(file)

    # Standardize column names
    df.columns = df.columns.str.strip()

    # Clean price
    df["price"] = pd.to_numeric(
        df["price"].astype(str).str.replace(
            r"[^0-9.-]", "", regex=True
        ),
        errors="coerce"
    )

    # Clean discount
    df["discount"] = pd.to_numeric(
        df["discount"].astype(str).str.replace(
            r"[^0-9.-]", "", regex=True
        ),
        errors="coerce"
    )

    # Record original file
    df["source_file"] = os.path.basename(file)

    cleaned_data.append(df)

# Combine all files and align different columns
master_df = pd.concat(cleaned_data, ignore_index=True, sort=False)

# Save master dataset
master_file = os.path.join(
    output_folder,
    "shein_cleaned_master.csv"
)

master_df.to_csv(master_file, index=False)

print("All datasets merged successfully.")
print("Total rows:", len(master_df))
print("Total columns:", len(master_df.columns))
print("Master file saved to:", master_file)

# STEP 9: CHECK MASTER DATASET COLUMNS

print("\nMaster dataset columns:")
print(master_df.columns.tolist())


# STEP 10: FEATURE ENGINEERING

# 1. Categorize product prices
master_df["price_category"] = pd.cut(
    master_df["price"],
    bins=[-float("inf"), 10, 30, 50, 100, float("inf")],
    labels=["Very Low", "Low", "Medium", "High", "Premium"]
)

# 2. Classify discount levels
master_df["discount_depth"] = pd.cut(
    master_df["discount"],
    bins=[-float("inf"), 0, 20, 50, 100, float("inf")],
    labels=["No Discount", "Low Discount", "Moderate Discount",
            "High Discount", "Suspicious Discount"]
)

# 3. Calculate estimated discounted price
master_df["discounted_price"] = (
    master_df["price"] * (1 - master_df["discount"] / 100)
)

# 4. Calculate product description length
master_df["title_length"] = (
    master_df["goods-title-link--jump"]
    .fillna("")
    .astype(str)
    .str.len()
)

# Save updated master dataset
master_file = os.path.join(
    output_folder,
    "shein_cleaned_master.csv"
)

master_df.to_csv(master_file, index=False)

print("Feature engineering completed.")
print("New columns:", [
    "price_category",
    "discount_depth",
    "discounted_price",
    "title_length"
])


# STEP 11: DATA ANALYSIS

import matplotlib.pyplot as plt

# 1. Number of products in each category
category_counts = master_df["source_file"].value_counts()

print("\n1. PRODUCT COUNT BY CATEGORY")
print(category_counts)

# 2. Average product price by category
average_prices = master_df.groupby(
    "source_file"
)["price"].mean().sort_values(ascending=False)

print("\n2. AVERAGE PRICE BY CATEGORY")
print(average_prices.round(2))

# 3. Average discount by category
average_discounts = master_df.groupby(
    "source_file"
)["discount"].mean().sort_values(ascending=False)

print("\n3. AVERAGE DISCOUNT BY CATEGORY")
print(average_discounts.round(2))

# 4. Identify suspicious prices and discounts
suspicious_prices = master_df[
    master_df["price"] <= 0
]

suspicious_discounts = master_df[
    (master_df["discount"] < 0) |
    (master_df["discount"] > 100)
]

print("\n4. DATA ANOMALIES")
print("Zero or negative prices:", len(suspicious_prices))
print("Suspicious discounts:", len(suspicious_discounts))

# Save analysis tables
category_counts.to_csv(
    os.path.join(output_folder, "product_count_by_category.csv")
)

average_prices.to_csv(
    os.path.join(output_folder, "average_price_by_category.csv")
)

average_discounts.to_csv(
    os.path.join(output_folder, "average_discount_by_category.csv")
)

# CHART 1: Product count by category
plt.figure(figsize=(12, 7))
category_counts.plot(kind="bar")
plt.title("Number of Products by Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Products")
plt.xticks(rotation=75, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "products_by_category.png"))
plt.close()

# CHART 2: Average price by category
plt.figure(figsize=(12, 7))
average_prices.plot(kind="bar")
plt.title("Average Product Price by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Price")
plt.xticks(rotation=75, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "average_price_by_category.png"))
plt.close()

# CHART 3: Average discount by category
plt.figure(figsize=(12, 7))
average_discounts.plot(kind="bar")
plt.title("Average Discount by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Discount (%)")
plt.xticks(rotation=75, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "average_discount_by_category.png"))
plt.close()

print("\nDATA ANALYSIS COMPLETED.")
print("Analysis tables and charts saved successfully.")


# STEP 12: INVESTIGATE DISCOUNT VALUES

print("\nDISCOUNT INVESTIGATION")

for file in csv_files[:3]:
    df = pd.read_csv(file)

    print("\nFile:", os.path.basename(file))
    print("Original discount examples:")
    print(df["discount"].dropna().head(10).tolist())

print("\nCleaned discount statistics:")
print(master_df["discount"].describe())

print("\nNegative discount records:")
print((master_df["discount"] < 0).sum())

print("\nPositive discount records:")
print((master_df["discount"] > 0).sum())


# STEP 13: STANDARDIZE DISCOUNT VALUES

# Preserve the original numeric discount values
master_df["discount_original"] = master_df["discount"]

# Convert negative discount percentages to positive values
master_df["discount"] = master_df["discount"].abs()

# Recalculate discount categories
master_df["discount_depth"] = pd.cut(
    master_df["discount"],
    bins=[-float("inf"), 0, 20, 50, 100, float("inf")],
    labels=[
        "No Discount",
        "Low Discount",
        "Moderate Discount",
        "High Discount",
        "Suspicious Discount"
    ]
)

# Recalculate discounted prices
master_df["discounted_price"] = (
    master_df["price"] *
    (1 - master_df["discount"] / 100)
)

# Recalculate average discount by category
corrected_discounts = master_df.groupby(
    "source_file"
)["discount"].mean().round(2)

corrected_discounts.to_csv(
    os.path.join(output_folder, "corrected_average_discounts.csv")
)

# Save corrected master dataset
master_df.to_csv(master_file, index=False)

print("\nDISCOUNT STANDARDIZATION COMPLETED")
print("Average discounts after correction:")
print(corrected_discounts)

print(
    "Discounts above 100%:",
    (master_df["discount"] > 100).sum()
)
print("Corrected master dataset saved.")


# STEP 14: REFRESH FINAL ANALYSIS AND CHARTS

# Recalculate category summaries using corrected discounts
category_counts = master_df["source_file"].value_counts()

average_prices = master_df.groupby(
    "source_file"
)["price"].mean().sort_values(ascending=False)

average_discounts = master_df.groupby(
    "source_file"
)["discount"].mean().sort_values(ascending=False)

# Save updated analysis tables
category_counts.to_csv(
    os.path.join(output_folder, "product_count_by_category.csv")
)

average_prices.to_csv(
    os.path.join(output_folder, "average_price_by_category.csv")
)

average_discounts.to_csv(
    os.path.join(output_folder, "average_discount_by_category.csv")
)

# Regenerate corrected discount chart
plt.figure(figsize=(12, 7))
average_discounts.plot(kind="bar")
plt.title("Average Discount by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Discount (%)")
plt.xticks(rotation=75, ha="right")
plt.tight_layout()
plt.savefig(
    os.path.join(output_folder, "average_discount_by_category.png")
)
plt.close()

# Final quality checks
print("\nFINAL DATA QUALITY CHECK")
print("Total records:", len(master_df))
print("Total columns:", len(master_df.columns))
print("Duplicate rows:", master_df.duplicated().sum())
print("Missing prices:", master_df["price"].isna().sum())
print("Missing discounts:", master_df["discount"].isna().sum())
print("Discounts above 100%:", (master_df["discount"] > 100).sum())

print("\nFINAL MASTER DATASET SAVED.")


# STEP 15: REMOVE EXACT DUPLICATES

# Save duplicate records for documentation
duplicate_report = master_df[
    master_df.duplicated(keep=False)
]

duplicate_report.to_csv(
    os.path.join(output_folder, "duplicate_records_report.csv"),
    index=False
)

# Remove exact duplicate rows
master_df = master_df.drop_duplicates().reset_index(drop=True)

# Save final cleaned master dataset
master_df.to_csv(master_file, index=False)

# Update product count after duplicate removal
master_df["source_file"].value_counts().to_csv(
    os.path.join(output_folder, "final_product_counts.csv")
)

print("\nDUPLICATE REMOVAL COMPLETED")
print("Records remaining:", len(master_df))
print("Duplicates removed:", len(duplicate_report) - len(
    duplicate_report.drop_duplicates()
))
print("Final master dataset saved.")


# STEP 16: UPDATE FINAL ANALYSIS AFTER DUPLICATE REMOVAL

category_counts = master_df["source_file"].value_counts()

average_prices = master_df.groupby(
    "source_file"
)["price"].mean().sort_values(ascending=False)

average_discounts = master_df.groupby(
    "source_file"
)["discount"].mean().sort_values(ascending=False)

# Save updated tables
category_counts.to_csv(
    os.path.join(output_folder, "product_count_by_category.csv")
)
average_prices.to_csv(
    os.path.join(output_folder, "average_price_by_category.csv")
)
average_discounts.to_csv(
    os.path.join(output_folder, "average_discount_by_category.csv")
)

# Generate updated charts
charts = [
    (category_counts, "Product Count by Category",
     "Number of Products", "products_by_category.png"),
    (average_prices, "Average Price by Category",
     "Average Price", "average_price_by_category.png"),
    (average_discounts, "Average Discount by Category",
     "Average Discount (%)", "average_discount_by_category.png")
]

for data, chart_title, y_label, filename in charts:
    plt.figure(figsize=(12, 7))
    data.plot(kind="bar")
    plt.title(chart_title)
    plt.xlabel("Product Category")
    plt.ylabel(y_label)
    plt.xticks(rotation=75, ha="right")
    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, filename))
    plt.close()

print("\nFINAL ANALYSIS AND CHARTS UPDATED")
print("Final records:", len(master_df))
print("Final columns:", len(master_df.columns))
