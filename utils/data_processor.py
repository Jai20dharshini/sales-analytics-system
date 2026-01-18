# utils/data_processor.py

def parse_transactions(raw_lines):
    """
    Parses raw lines into clean list of dictionaries
    """

    transactions = []

    for line in raw_lines:
        parts = line.split('|')

        # Skip rows with incorrect number of fields
        if len(parts) != 8:
            continue

        try:
            transaction_id = parts[0].strip()
            date = parts[1].strip()
            product_id = parts[2].strip()

            # Handle commas in ProductName
            product_name = parts[3].replace(',', ' ').strip()

            # Remove commas from numeric values
            quantity = int(parts[4].replace(',', '').strip())
            unit_price = float(parts[5].replace(',', '').strip())

            customer_id = parts[6].strip()
            region = parts[7].strip()

            transactions.append({
                'TransactionID': transaction_id,
                'Date': date,
                'ProductID': product_id,
                'ProductName': product_name,
                'Quantity': quantity,
                'UnitPrice': unit_price,
                'CustomerID': customer_id,
                'Region': region
            })

        except ValueError:
            # Skip records with conversion errors
            continue

    return transactions


def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    """
    Validates transactions and applies optional filters
    """

    valid_transactions = []
    invalid_count = 0

    total_input = len(transactions)

    regions = set()
    amounts = []

    for tx in transactions:
        # Required field check
        if not all(tx.values()):
            invalid_count += 1
            continue

        # ID validation
        if not (
            tx['TransactionID'].startswith('T') and
            tx['ProductID'].startswith('P') and
            tx['CustomerID'].startswith('C')
        ):
            invalid_count += 1
            continue

        # Quantity & price validation
        if tx['Quantity'] <= 0 or tx['UnitPrice'] <= 0:
            invalid_count += 1
            continue

        amount = tx['Quantity'] * tx['UnitPrice']
        tx['Amount'] = amount

        regions.add(tx['Region'])
        amounts.append(amount)

        valid_transactions.append(tx)

    print("Available Regions:", sorted(regions))
    if amounts:
        print("Transaction Amount Range:",
              f"{min(amounts):.2f} - {max(amounts):.2f}")

    filtered = valid_transactions
    filtered_by_region = 0
    filtered_by_amount = 0

    if region:
        before = len(filtered)
        filtered = [tx for tx in filtered if tx['Region'] == region]
        filtered_by_region = before - len(filtered)
        print(f"Records after region filter ({region}): {len(filtered)}")

    if min_amount is not None:
        before = len(filtered)
        filtered = [tx for tx in filtered if tx['Amount'] >= min_amount]
        filtered_by_amount += before - len(filtered)

    if max_amount is not None:
        before = len(filtered)
        filtered = [tx for tx in filtered if tx['Amount'] <= max_amount]
        filtered_by_amount += before - len(filtered)

    print(f"Records after amount filter: {len(filtered)}")

    summary = {
        'total_input': total_input,
        'invalid': invalid_count,
        'filtered_by_region': filtered_by_region,
        'filtered_by_amount': filtered_by_amount,
        'final_count': len(filtered)
    }

    return filtered, invalid_count, summary
def calculate_total_revenue(transactions):
    """
    Calculates total revenue from all transactions
    """
    total_revenue = 0.0

    for tx in transactions:
        total_revenue += tx['Quantity'] * tx['UnitPrice']

    return total_revenue
def region_wise_sales(transactions):
    region_data = {}
    grand_total = calculate_total_revenue(transactions)

    for tx in transactions:
        region = tx['Region']
        revenue = tx['Quantity'] * tx['UnitPrice']

        if region not in region_data:
            region_data[region] = {
                'total_sales': 0.0,
                'transaction_count': 0
            }

        region_data[region]['total_sales'] += revenue
        region_data[region]['transaction_count'] += 1

    # Calculate percentage
    for region in region_data:
        region_data[region]['percentage'] = round(
            (region_data[region]['total_sales'] / grand_total) * 100, 2
        )

    # Sort by total_sales descending
    sorted_regions = dict(
        sorted(
            region_data.items(),
            key=lambda x: x[1]['total_sales'],
            reverse=True
        )
    )

    return sorted_regions
def top_selling_products(transactions, n=5):
    product_data = {}

    for tx in transactions:
        product = tx['ProductName']
        qty = tx['Quantity']
        revenue = qty * tx['UnitPrice']

        if product not in product_data:
            product_data[product] = {
                'quantity': 0,
                'revenue': 0.0
            }

        product_data[product]['quantity'] += qty
        product_data[product]['revenue'] += revenue

    product_list = [
        (product, data['quantity'], data['revenue'])
        for product, data in product_data.items()
    ]

    product_list.sort(key=lambda x: x[1], reverse=True)

    return product_list[:n]
def customer_analysis(transactions):
    customers = {}

    for tx in transactions:
        customer = tx['CustomerID']
        amount = tx['Quantity'] * tx['UnitPrice']
        product = tx['ProductName']

        if customer not in customers:
            customers[customer] = {
                'total_spent': 0.0,
                'purchase_count': 0,
                'products_bought': set()
            }

        customers[customer]['total_spent'] += amount
        customers[customer]['purchase_count'] += 1
        customers[customer]['products_bought'].add(product)

    # Calculate average order value
    for customer in customers:
        total = customers[customer]['total_spent']
        count = customers[customer]['purchase_count']
        customers[customer]['avg_order_value'] = round(total / count, 2)
        customers[customer]['products_bought'] = list(
            customers[customer]['products_bought']
        )

    # Sort by total_spent descending
    sorted_customers = dict(
        sorted(
            customers.items(),
            key=lambda x: x[1]['total_spent'],
            reverse=True
        )
    )

    return sorted_customers
def daily_sales_trend(transactions):
    daily_data = {}

    for tx in transactions:
        date = tx['Date']
        revenue = tx['Quantity'] * tx['UnitPrice']
        customer = tx['CustomerID']

        if date not in daily_data:
            daily_data[date] = {
                'revenue': 0.0,
                'transaction_count': 0,
                'unique_customers': set()
            }

        daily_data[date]['revenue'] += revenue
        daily_data[date]['transaction_count'] += 1
        daily_data[date]['unique_customers'].add(customer)

    # Convert sets to counts
    for date in daily_data:
        daily_data[date]['unique_customers'] = len(
            daily_data[date]['unique_customers']
        )

    # Sort chronologically
    return dict(sorted(daily_data.items()))
def find_peak_sales_day(transactions):
    daily = daily_sales_trend(transactions)

    peak_date = None
    max_revenue = 0
    tx_count = 0

    for date, data in daily.items():
        if data['revenue'] > max_revenue:
            max_revenue = data['revenue']
            peak_date = date
            tx_count = data['transaction_count']

    return (peak_date, max_revenue, tx_count)
def low_performing_products(transactions, threshold=10):
    product_data = {}

    for tx in transactions:
        product = tx['ProductName']
        qty = tx['Quantity']
        revenue = qty * tx['UnitPrice']

        if product not in product_data:
            product_data[product] = {
                'quantity': 0,
                'revenue': 0.0
            }

        product_data[product]['quantity'] += qty
        product_data[product]['revenue'] += revenue

    low_products = [
        (product, data['quantity'], data['revenue'])
        for product, data in product_data.items()
        if data['quantity'] < threshold
    ]

    low_products.sort(key=lambda x: x[1])

    return low_products
