
import pandas as pd
import os

print("Current project directory:")
print(os.getcwd())

forest_path = "dataset/raw/Bird_Monitoring_Data_FOREST.XLSX"
grassland_path = "dataset/raw/Bird_Monitoring_Data_GRASSLAND.XLSX"

print("\nForest file exists:", os.path.exists(forest_path))
print("Grassland file exists:", os.path.exists(grassland_path))

if os.path.exists(forest_path) and os.path.exists(grassland_path):

    forest = pd.ExcelFile(forest_path)
    grassland = pd.ExcelFile(grassland_path)

    print("\nForest sheets:", forest.sheet_names)
    print("\nGrassland sheets:", grassland.sheet_names)

else:
    print("Please check your Excel file locations.")


import pandas as pd
import os

print("=" * 50)
print("BIRD SPECIES OBSERVATION ANALYSIS")
print("=" * 50)

# Dataset paths
forest_path = "Dataset/raw/Bird_Monitoring_Data_FOREST.XLSX"
grassland_path = "Dataset/raw/Bird_Monitoring_Data_GRASSLAND.XLSX"

# Check files
print("\nChecking dataset files...")

print("Forest file:", os.path.exists(forest_path))
print("Grassland file:", os.path.exists(grassland_path))

# Read Excel workbooks
if os.path.exists(forest_path) and os.path.exists(grassland_path):

    forest_excel = pd.ExcelFile(forest_path)
    grassland_excel = pd.ExcelFile(grassland_path)

    print("\nFOREST DATASET SHEETS:")
    for sheet in forest_excel.sheet_names:
        print(sheet)

    print("\nGRASSLAND DATASET SHEETS:")
    for sheet in grassland_excel.sheet_names:
        print(sheet)

    print("\nBoth datasets loaded successfully!")

else:
    print("\nERROR: Check your Dataset/raw folder.")

print("\n" + "=" * 50)
