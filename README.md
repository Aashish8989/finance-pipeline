# 📈 Financial Pipeline – Stock Price Tracker

A lightweight financial ETL pipeline that fetches stock prices after market close, stores historical records, and lets users compare past vs current values using a local database.

Built as a hackathon project to demonstrate real-world data engineering workflows.

---

## 🚀 What This Project Does

This project automatically:

✔ Fetches stock price data  
✔ Cleans and formats it  
✔ Saves it into a SQLite database  
✔ Maintains historical records  
✔ Lets you review past vs current prices  

Each run adds a new entry, creating a timeline of market history.

---

## 🧠 Core Concept – ETL Pipeline

Extract → Transform → Load

Extract: Pull stock data from Yahoo Finance  
Transform: Clean, round, format timestamps  
Load: Store into local SQLite database

This is the same architecture used in financial data systems.

---

## 🛠 Tech Stack

- Python 3.9+
- yFinance API
- Pandas
- SQLite
- Local executable pipeline

- ----

## ✅ Requirements

- Python 3.9 or newer
- Internet connection (for stock API)
- pip package manager


---

## ▶ Running the Pipeline

Run the ETL pipeline:


This will:

- fetch latest stock data
- clean it
- store it into database

---

## 📊 View Stored Data

To see saved history:


This prints all stored records from SQLite.



## 🧪 Troubleshooting

If install fails:

Upgrade pip:

Reinstall packages:

If database errors occur:

Delete the file and re-run:








---

## 📂 Project Structure

