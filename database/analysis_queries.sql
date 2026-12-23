
import sqlite3
import pandas as pd

# Connect to SQLite database
connection = sqlite3.connect("database/bird_observations.db")

queries = {
    "Total Observations": """
        SELECT COUNT(*) AS total_observations
        FROM bird_observations;
    """,

    "Observations by Habitat": """
        SELECT Habitat, COUNT(*) AS total_observations
        FROM bird_observations
        GROUP BY Habitat;
    """,

    "Top 10 Species": """
        SELECT Common_Name, COUNT(*) AS observation_records
        FROM bird_observations
        WHERE Common_Name IS NOT NULL
        GROUP BY Common_Name
        ORDER BY observation_records DESC
        LIMIT 10;
    """,

    "Administrative Unit Analysis": """
        SELECT Admin_Unit_Code, COUNT(*) AS total_observations
        FROM bird_observations
        GROUP BY Admin_Unit_Code
        ORDER BY total_observations DESC;
    """,

    "Species in Both Habitats": """
        SELECT Common_Name,
               COUNT(DISTINCT Habitat) AS habitat_count
        FROM bird_observations
        WHERE Common_Name IS NOT NULL
        GROUP BY Common_Name
        HAVING COUNT(DISTINCT Habitat) = 2;
    """
}

for title, query in queries.items():
    print("\n", "=" * 45)
    print(title)
    print("=" * 45)

    try:
        result = pd.read_sql_query(query, connection)
        print(result.head(10))
        print("Query executed successfully!")

    except Exception as error:
        print("Query error:", error)

connection.close()

print("\nAll SQL tests completed!")


