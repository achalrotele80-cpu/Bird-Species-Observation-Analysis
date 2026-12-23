
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
file_path = "Dataset/cleaned/bird_observations_cleaned.csv"

df = pd.read_csv(file_path)

os.makedirs("reports/eda_charts", exist_ok=True)

print("=" * 55)
print("BIRD SPECIES OBSERVATION - EXPLORATORY DATA ANALYSIS")
print("=" * 55)

# 1. Dataset overview
print("\n1. DATASET OVERVIEW")
print("Total observations:", len(df))
print("Total columns:", len(df.columns))

# 2. Habitat distribution
print("\n2. HABITAT DISTRIBUTION")

habitat_counts = df["Habitat"].value_counts()
print(habitat_counts)

habitat_counts.plot(kind="bar", title="Bird Observations by Habitat")
plt.xlabel("Habitat")
plt.ylabel("Number of Observations")
plt.tight_layout()
plt.savefig("reports/eda_charts/habitat_distribution.png")
plt.close()

# 3. Top 10 observed species
print("\n3. TOP 10 OBSERVED BIRD SPECIES")

if "Common_Name" in df.columns:

    species_counts = df["Common_Name"].dropna().value_counts().head(10)
    print(species_counts)

    species_counts.sort_values().plot(
        kind="barh",
        title="Top 10 Observed Bird Species"
    )

    plt.xlabel("Number of Observation Records")
    plt.tight_layout()
    plt.savefig("reports/eda_charts/top_10_species.png")
    plt.close()

# 4. Administrative unit distribution
print("\n4. ADMINISTRATIVE UNIT DISTRIBUTION")

if "Admin_Unit_Code" in df.columns:

    admin_counts = df["Admin_Unit_Code"].value_counts()
    print(admin_counts)

    admin_counts.plot(
        kind="bar",
        title="Observations by Administrative Unit"
    )

    plt.xlabel("Administrative Unit")
    plt.ylabel("Observation Records")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("reports/eda_charts/admin_unit_distribution.png")
    plt.close()

# 5. Yearly observations
print("\n5. YEARLY OBSERVATION TREND")

if "Date" in df.columns:

    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df["Year"] = df["Date"].dt.year

    yearly_counts = df["Year"].value_counts().sort_index()
    print(yearly_counts)

    yearly_counts.plot(
        kind="line",
        marker="o",
        title="Bird Observation Trend by Year"
    )

    plt.xlabel("Year")
    plt.ylabel("Observation Records")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("reports/eda_charts/yearly_trend.png")
    plt.close()

# 6. Habitat-wise species comparison
print("\n6. TOP SPECIES BY HABITAT")

if "Common_Name" in df.columns:

    habitat_species = (
        df.groupby(["Habitat", "Common_Name"])
        .size()
        .reset_index(name="Observation_Records")
        .sort_values(
            ["Habitat", "Observation_Records"],
            ascending=[True, False]
        )
    )

    print(
        habitat_species.groupby("Habitat").head(5).to_string(index=False)
    )

    habitat_species.to_csv(
        "reports/habitat_species_analysis.csv",
        index=False
    )

print("\nEDA completed successfully!")
print("Charts saved inside reports/eda_charts/")
