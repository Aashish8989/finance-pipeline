import sqlite3
import pandas as pd

# Connect to the file we created
connection = sqlite3.connect('financial_data.db')

# Write a SQL query to see everything in the table
query = "SELECT * FROM prices"

# Use Pandas to read the SQL result
stored_data = pd.read_sql(query, connection)

print("--- Data stored in your Local Database ---")
print(stored_data)

connection.close()