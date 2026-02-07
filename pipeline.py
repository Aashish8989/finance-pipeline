import yfinance as yf
import pandas as pd
import datetime
import sqlite3

# --- STEP 1: EXTRACTION ---
ticker_symbol = 'MSFT' 
print(f"Fetching data for {ticker_symbol}...")

ticker_data = yf.Ticker(ticker_symbol)
df = ticker_data.history(period="1d", interval="1d")

# --- STEP 2: TRANSFORMATION ---
# We only keep what we need
df = df[['Close', 'Volume']]

# Resetting the index moves the Date from the 'label' to an actual column
df.reset_index(inplace=True)

# Formatting for the database
df['Close'] = df['Close'].round(2)
df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')

# Adding a timestamp so we know when the "Waiter" brought the data
df['Fetched_At'] = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

print("\n--- Success! Here is your cleaned data: ---")
print(df)

# --- STEP 3: LOADING ---

# 1. Connect to (or create) a database file named 'financial_data.db'
connection = sqlite3.connect('financial_data.db')

# 2. Load the data into a table named 'prices'
# If the table already exists, we 'append' the new data to it
df.to_sql('prices', connection, if_exists='append', index=False)

# 3. Close the connection
connection.close()

print("\n--- Data successfully loaded into the Database! ---")