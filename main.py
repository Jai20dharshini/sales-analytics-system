from utils.file_handler import read_sales_data
from utils.report_generator import generate_sales_report
from utils.data_processor import (
    parse_transactions,
    validate_and_filter,
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data
)

DATA_FILE = "data/sales_data.txt"


def main():
    print(" MAIN FUNCTION STARTED")

    # -------------------------------
    # STEP 1: Read raw sales data
    # -------------------------------
    raw_lines = read_sales_data(DATA_FILE)
    print(f"Total records parsed: {len(raw_lines)}")

    # -------------------------------
    # STEP 2: Parse transactions
    # -------------------------------
    transactions = parse_transactions(raw_lines)
    print(f"Transactions after parsing: {len(transactions)}")

    # -------------------------------
    # STEP 3: Validate & filter
    # -------------------------------
    valid_tx, invalid_count, summary = validate_and_filter(
        transactions,
        region=None,
        min_amount=None
    )

    print("\n Validation Summary")
    print("Invalid records removed:", invalid_count)
    print("Valid records after cleaning:", summary['final_count'])

    # -------------------------------
    # STEP 4: Data Analytics (Part 2)
    # -------------------------------
    total_revenue = calculate_total_revenue(valid_tx)
    print("\n Total Revenue:", total_revenue)

    print("\n Region-wise Sales:")
    print(region_wise_sales(valid_tx))

    print("\n Top Selling Products:")
    print(top_selling_products(valid_tx))

    print("\n Customer Analysis (Top 3):")
    customers = customer_analysis(valid_tx)
    for k in list(customers.keys())[:3]:
        print(k, customers[k])

    print("\n Daily Sales Trend:")
    print(daily_sales_trend(valid_tx))

    print("\n Peak Sales Day:")
    print(find_peak_sales_day(valid_tx))

    print("\n Low Performing Products:")
    print(low_performing_products(valid_tx))

    # -------------------------------
    # STEP 5: API Integration (Part 3)
    # -------------------------------
    print("\n Fetching API Products...")
    api_products = fetch_all_products()

    product_mapping = create_product_mapping(api_products)

    print("\n Enriching sales data...")
    enriched = enrich_sales_data(valid_tx, product_mapping)

    print(" Enriched records:", len(enriched))
    print("Check file: data/enriched_sales_data.txt")

    generate_sales_report(valid_tx, enriched)
    print("Sales report generated successfully.")

#  THIS IS MANDATORY
if __name__ == "__main__":
    main()
