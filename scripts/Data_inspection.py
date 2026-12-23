
import pandas as pd

# Dataset file paths
forest_path = "Dataset/raw/Bird_Monitoring_Data_FOREST.XLSX"
grassland_path = "Dataset/raw/Bird_Monitoring_Data_GRASSLAND.XLSX"

# Load Excel workbooks
forest_excel = pd.ExcelFile(forest_path)
grassland_excel = pd.ExcelFile(grassland_path)

# Function to inspect each workbook
def inspect_dataset(file_path, habitat):

    print("\n" + "=" * 60)
    print(f"{habitat.upper()} DATASET INSPECTION")
    print("=" * 60)

    excel = pd.ExcelFile(file_path)
    total_records = 0

    for sheet in excel.sheet_names:

        df = pd.read_excel(file_path, sheet_name=sheet)

        # Skip empty sheets
        if df.empty:
            continue

        total_records += len(df)

        print(f"\nAdministrative Unit: {sheet}")
        print("-" * 40)

        print("Number of records:", len(df))
        print("Number of columns:", len(df.columns))

        print("\nColumn names:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum()[df.isnull().sum() > 0])

        print("\nFirst 3 records:")
        print(df.head(3))

    print("\nTotal records in", habitat, ":", total_records)


# Inspect both datasets
inspect_dataset(forest_path, "Forest")
inspect_dataset(grassland_path, "Grassland")
