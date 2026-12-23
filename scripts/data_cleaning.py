
import pandas as pd
import os

# 1. File paths
forest_path = "Dataset/raw/Bird_Monitoring_Data_FOREST.XLSX"
grassland_path = "Dataset/raw/Bird_Monitoring_Data_GRASSLAND.XLSX"

# Create cleaned folder if it does not exist
os.makedirs("Dataset/cleaned", exist_ok=True)


# 2. Function to load all populated sheets
def load_dataset(file_path, habitat):

    excel = pd.ExcelFile(file_path)
    all_data = []

    for sheet in excel.sheet_names:

        df = pd.read_excel(file_path, sheet_name=sheet)

        if df.empty:
            continue

        # Keep track of the original workbook and sheet
        df["Habitat"] = habitat
        df["Source_Sheet"] = sheet

        # Fill missing administrative codes using the sheet name.
        # Preserve existing non-missing codes.
        if "Admin_Unit_Code" in df.columns:
            df["Admin_Unit_Code"] = df["Admin_Unit_Code"].fillna(sheet)
        else:
            df["Admin_Unit_Code"] = sheet

        all_data.append(df)

    return pd.concat(all_data, ignore_index=True, sort=False)


# 3. Load both datasets
forest_df = load_dataset(forest_path, "Forest")
grassland_df = load_dataset(grassland_path, "Grassland")

# 4. Combine datasets
combined_df = pd.concat(
    [forest_df, grassland_df],
    ignore_index=True,
    sort=False
)

print("Total records before cleaning:", len(combined_df))


# 5. Clean column names
combined_df.columns = (
    combined_df.columns
    .str.strip()
    .str.replace(" ", "_")
)


# 6. Remove unnecessary spaces from text values
for column in combined_df.select_dtypes(include="object").columns:

    combined_df[column] = combined_df[column].apply(
        lambda value: value.strip() if isinstance(value, str) else value
    )

    combined_df[column] = combined_df[column].replace(
        r"^\s*$", pd.NA, regex=True
    )


# 7. Convert Date column
if "Date" in combined_df.columns:

    combined_df["Date"] = pd.to_datetime(
        combined_df["Date"],
        errors="coerce"
    )

    print(
        "Missing or invalid dates:",
        combined_df["Date"].isna().sum()
    )


# 8. Check duplicate records
duplicate_count = combined_df.duplicated().sum()

print("Exact duplicate rows found:", duplicate_count)

# Do not automatically delete duplicates.
# We will investigate them before deciding.


# 9. Display cleaning summary
print("\n========== CLEANING SUMMARY ==========")

print("Total records:", len(combined_df))
print("Total columns:", len(combined_df.columns))

print("\nHabitat distribution:")
print(combined_df["Habitat"].value_counts())

print("\nMissing values:")
print(
    combined_df.isnull().sum()
    .sort_values(ascending=False)
    .head(15)
)

print("\nSample cleaned records:")
print(combined_df.head())


# 10. Save cleaned dataset
output_path = "Dataset/cleaned/bird_observations_cleaned.csv"

combined_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Location:", output_path)
