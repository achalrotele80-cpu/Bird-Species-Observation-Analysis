
import pandas as pd
import sqlite3
import os

# Connect to database
connection = sqlite3.connect("database/bird_observations.db")

# Load observations
df = pd.read_sql_query(
    "SELECT * FROM bird_observations",
    connection
)

connection.close()

os.makedirs("reports", exist_ok=True)

print("=" * 60)
print("CONSERVATION INSIGHTS")
print("=" * 60)

# 1. Species recorded in each habitat
species_habitat = (
    df.dropna(subset=["Common_Name"])
    .groupby(["Common_Name", "Habitat"])
    .size()
    .reset_index(name="Observation_Records")
)

print("\n1. SPECIES OBSERVATIONS BY HABITAT")
print(species_habitat.head(10))


# 2. Species recorded in only one habitat
habitat_count = (
    species_habitat.groupby("Common_Name")["Habitat"]
    .nunique()
    .reset_index(name="Number_of_Habitats")
)

single_habitat_species = habitat_count[
    habitat_count["Number_of_Habitats"] == 1
]

print("\n2. SPECIES RECORDED IN ONLY ONE HABITAT")
print("Number of species:", len(single_habitat_species))

print(single_habitat_species.head(20))


# 3. Species recorded in both habitats
shared_species = habitat_count[
    habitat_count["Number_of_Habitats"] == 2
]

print("\n3. SPECIES RECORDED IN BOTH HABITATS")
print("Number of shared species:", len(shared_species))


# 4. Habitat-wise observation summary
habitat_summary = (
    df.groupby("Habitat")
    .agg(
        Total_Observations=("Common_Name", "count"),
        Unique_Species=("Common_Name", "nunique")
    )
    .reset_index()
)

print("\n4. HABITAT SUMMARY")
print(habitat_summary)


# 5. Save results
species_habitat.to_csv(
    "reports/species_habitat_analysis.csv",
    index=False
)

single_habitat_species.to_csv(
    "reports/single_habitat_species.csv",
    index=False
)

shared_species.to_csv(
    "reports/shared_species.csv",
    index=False
)

habitat_summary.to_csv(
    "reports/habitat_summary.csv",
    index=False
)

print("\nConservation analysis completed!")
print("Results saved in reports folder.")
