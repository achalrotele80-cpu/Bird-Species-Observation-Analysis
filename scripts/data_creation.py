
import pandas as pd
import sqlite3
import os

# File paths
csv_path = "Dataset/cleaned/bird_observations_cleaned.csv"
database_path = "database/bird_observations.db"

# Create database folder if needed
os.makedirs("database", exist_ok=True)

# Load cleaned data
df = pd.read_csv(csv_path)

print("Dataset loaded successfully!")
print("Total records:", len(df))

# Connect to SQLite database
connection = sqlite3.connect(database_path)

# Store data in SQL table
df.to_sql(
    "bird_observations",
    connection,
    if_exists="replace",
    index=False
)

print("\nData successfully stored in SQLite!")

# Verify database records
cursor = connection.cursor()

cursor.execute("SELECT COUNT(*) FROM bird_observations")

total_records = cursor.fetchone()[0]

print("Records stored in database:", total_records)

# Display first 5 records
print("\nFirst 5 records from SQL database:")

result = pd.read_sql_query(
    "SELECT * FROM bird_observations LIMIT 5",
    connection
)

print(result)

connection.close()

print("\nDatabase creation completed!")


