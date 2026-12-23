
import pandas as pd

forest_path = "Dataset/raw/Bird_Monitoring_Data_FOREST.XLSX"
grassland_path = "Dataset/raw/Bird_Monitoring_Data_GRASSLAND.XLSX"

def load_workbook(file_path, habitat):

    excel = pd.ExcelFile(file_path)
    data = []

    for sheet in excel.sheet_names:

        df = pd.read_excel(file_path, sheet_name=sheet)

        if not df.empty:
            df["Habitat"] = habitat
            df["Admin_Unit_Code"] = sheet
            data.append(df)

    return pd.concat(data, ignore_index=True)


# Load both datasets
forest_df = load_workbook(forest_path, "Forest")
grassland_df = load_workbook(grassland_path, "Grassland")

print("\n========== DATASET SIZE ==========")
print("Forest records:", len(forest_df))
print("Grassland records:", len(grassland_df))

# Compare columns
forest_columns = set(forest_df.columns)
grassland_columns = set(grassland_df.columns)

print("\n========== COLUMN COMPARISON ==========")
print("Common columns:", len(forest_columns & grassland_columns))

print("\nForest-only columns:")
print(sorted(forest_columns - grassland_columns))

print("\nGrassland-only columns:")
print(sorted(grassland_columns - forest_columns))

# Combine datasets without dropping columns
combined_df = pd.concat(
    [forest_df, grassland_df],
    ignore_index=True,
    sort=False
)

print("\n========== COMBINED DATA ==========")
print("Total records:", len(combined_df))
print("Total columns:", len(combined_df.columns))

# Missing value analysis
print("\n========== MISSING VALUES ==========")

missing = combined_df.isnull().sum()
missing_percentage = (missing / len(combined_df)) * 100

missing_report = pd.DataFrame({
    "Missing_Count": missing,
    "Missing_Percentage": missing_percentage.round(2)
})

print(missing_report[missing_report["Missing_Count"] > 0])

# Duplicate check
print("\n========== DUPLICATE CHECK ==========")
print("Duplicate rows:", combined_df.duplicated().sum())

# Habitat distribution
print("\n========== HABITAT DISTRIBUTION ==========")
print(combined_df["Habitat"].value_counts())

# Save the quality report
missing_report.to_csv(
    "reports/missing_values_report.csv"
)

print("\nQuality assessment completed!")
