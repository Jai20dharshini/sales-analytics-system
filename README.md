1️⃣ Project Overview

The Sales Analytics System is a Python-based application designed to:

- Read raw sales data from files

- Clean and validate transactions

- Perform detailed sales analytics

- Enrich sales data using an external REST API     (DummyJSON)

- Generate structured business reports

- Save enriched datasets and final reports to files

The project follows modular programming principles, separating concerns into reusable utility modules.

2️⃣ Project Architecture & Folder Structure

sales-analytics-system/
│
├── main.py                         # Main application controller
│
├── utils/
│   ├── __init__.py                 # Enables package imports
│   ├── file_handler.py             # File reading logic
│   ├── data_processor.py           # Cleaning, validation & analytics
│   ├── api_handler.py              # API integration & enrichment
│   └── report_generator.py         # Report generation
│
├── data/
│   ├── sales_data.txt              # Input sales data
│   └── enriched_sales_data.txt     # Auto-generated enriched output
│
├── output/
│   └── sales_report.txt            # Auto-generated analytics report
│
└── requirements.txt                # Python dependencies

3️⃣ Functional Explanation (Module-wise)

🔹 3.1 file_handler.py – Data Ingestion

Purpose:

- Reads raw sales data from text files
- Handles encoding issues safely

Why it is needed:

- Raw data may contain invalid characters
- Prevents application crashes due to file errors

🔹 3.2 data_processor.py – Data Cleaning & Analytics

Responsibilities:

- Parse raw text lines into dictionaries
- Validate records (missing values, invalid numbers)
- Filter data by region or amount
- Perform analytics:
- Total revenue
- Region-wise sales
- Top products
- Customer analysis
- Daily sales trends
- Peak sales day
- Low performing products

Business Value:
Transforms raw transactional data into actionable insights.

🔹 3.3 api_handler.py – API Integration & Data Enrichment

API Used:
- DummyJSON Product API
  https://dummyjson.com/products

What it does:
- Fetches product details (category, brand, rating)
- Matches products using numeric ProductID
- Enriches sales data with API attributes
- Flags unmatched products
- Saves enriched data back to file

Why enrichment matters:
- Adds business context to transactions
- Enables better reporting and segmentation

🔹 3.4 report_generator.py – Business Report Creation

Generates a structured report containing:
1. Header & metadata
2. Overall summary
3. Region-wise performance
4. Top products
5. Top customers
6. Daily sales trends
7. Product performance analysis
8. API enrichment 

🔹 3.5 main.py – Application Orchestrator

Role:
- Controls program execution
- Calls all utility functions in correct order
- Handles user interaction
- Displays progress logs
- Handles errors gracefully

Workflow Executed:
- Reads data
- Cleans & validates
- Filters (optional)
- Analyzes data
- Fetches API products
- Enriches transactions
- Saves outputs
- Generates report
- Displays completion message

4️⃣ Error Handling Strategy

- All critical operations are wrapped in try-except
- API failures return empty data (no crash)
- File issues show friendly messages
- Ensures uninterrupted execution

