
import sqlite3
import pandas as pd

# Connect to database
connection = sqlite3.connect("database/bird_observations.db")

print("=" * 60)
print("BIRD OBSERVATION - SQL ANALYSIS")
print("=" * 60)

# Query 1: Total observations
query1 = """
SELECT COUNT(*) AS Total_Observations
FROM bird_observations;
"""

print("\n1. TOTAL OBSERVATIONS")
print(pd.read_sql_query(query1, connection))


# Query 2: Observations by habitat
query2 = """
SELECT
    Habitat,
    COUNT(*) AS Total_Observations
FROM bird_observations
GROUP BY Habitat;
"""

print("\n2. OBSERVATIONS BY HABITAT")
print(pd.read_sql_query(query2, connection))


# Query 3: Top 10 bird species
query3 = """
SELECT
    Common_Name,
    COUNT(*) AS Observation_Records
FROM bird_observations
WHERE Common_Name IS NOT NULL
GROUP BY Common_Name
ORDER BY Observation_Records DESC
LIMIT 10;
"""

print("\n3. TOP 10 BIRD SPECIES")
print(pd.read_sql_query(query3, connection))


# Query 4: Administrative unit analysis
query4 = """
SELECT
    Admin_Unit_Code,
    COUNT(*) AS Total_Observations
FROM bird_observations
GROUP BY Admin_Unit_Code
ORDER BY Total_Observations DESC;
"""

print("\n4. ADMINISTRATIVE UNIT ANALYSIS")
print(pd.read_sql_query(query4, connection))


# Query 5: Species found in both habitats
query5 = """
SELECT
    Common_Name,
    COUNT(DISTINCT Habitat) AS Habitat_Count
FROM bird_observations
WHERE Common_Name IS NOT NULL
GROUP BY Common_Name
HAVING COUNT(DISTINCT Habitat) = 2
ORDER BY Common_Name;
"""

print("\n5. SPECIES RECORDED IN BOTH HABITATS")
print(pd.read_sql_query(query5, connection))


connection.close()

print("\nSQL analysis completed successfully!")
