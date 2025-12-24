# MySQL-Python Data Automation Pipeline

## Project Overview
This project automates the extraction, transformation, and loading (ETL) of sales data from a MySQL database. It replaces manual SQL queries and Excel exports with a streamlined Python pipeline.

## Key Features
* **Secure Connection:** Uses a .env file to protect database credentials.
* **Dynamic Extraction:** SQL Alchemy & Pandas extract data without hard-coded queries.
* **Automated Transformation:** Python scripts calculate Tax and Net Revenue automatically.
* **Power BI Ready:** Exports processed data to CSV for visualization.

## Technologies Used
* Python 3.x
* MySQL Server
* Pandas
* SQLAlchemy

## How to Run
1. Install dependencies: `pip install -r requirements.txt`
2. Create a `.env` file with your MySQL credentials.
3. Run the pipeline: `python main.py`