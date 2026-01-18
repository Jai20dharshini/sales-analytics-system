# utils/api_handler.py

import requests


def fetch_all_products():
    """
    Fetches all products from DummyJSON API

    Returns:
        list of product dictionaries
    """
    url = "https://dummyjson.com/products?limit=100"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        data = response.json()
        products = []

        for item in data.get('products', []):
            products.append({
                'id': item.get('id'),
                'title': item.get('title'),
                'category': item.get('category'),
                'brand': item.get('brand'),
                'price': item.get('price'),
                'rating': item.get('rating')
            })

        print(f"API fetch successful. Total products fetched: {len(products)}")
        return products

    except requests.exceptions.RequestException as e:
        print("API fetch failed.")
        print("Error:", e)
        return []


def create_product_mapping(api_products):
    """
    Creates mapping of product ID to product info

    Parameters:
        api_products (list)

    Returns:
        dict
    """
    mapping = {}

    for product in api_products:
        pid = product.get('id')
        if pid is not None:
            mapping[pid] = {
                'title': product.get('title'),
                'category': product.get('category'),
                'brand': product.get('brand'),
                'rating': product.get('rating')
            }

    return mapping


def enrich_sales_data(transactions, product_mapping):
    """
    Enriches transaction data using API product mapping

    Saves enriched data to file and returns list
    """
    enriched_transactions = []

    for tx in transactions:
        enriched_tx = tx.copy()

        # Default API fields
        enriched_tx['API_Category'] = None
        enriched_tx['API_Brand'] = None
        enriched_tx['API_Rating'] = None
        enriched_tx['API_Match'] = False

        try:
            product_id = tx.get('ProductID', '')

            # Extract numeric ID (P101 -> 101, P5 -> 5)
            numeric_id = int(''.join(filter(str.isdigit, product_id)))

            if numeric_id in product_mapping:
                api_info = product_mapping[numeric_id]

                enriched_tx['API_Category'] = api_info.get('category')
                enriched_tx['API_Brand'] = api_info.get('brand')
                enriched_tx['API_Rating'] = api_info.get('rating')
                enriched_tx['API_Match'] = True

        except Exception:
            # Keep default values if any error occurs
            pass

        enriched_transactions.append(enriched_tx)

    save_enriched_data(enriched_transactions)
    return enriched_transactions


def save_enriched_data(enriched_transactions, filename='data/enriched_sales_data.txt'):
    """
    Saves enriched transactions back to file
    """
    headers = [
        'TransactionID', 'Date', 'ProductID', 'ProductName',
        'Quantity', 'UnitPrice', 'CustomerID', 'Region',
        'API_Category', 'API_Brand', 'API_Rating', 'API_Match'
    ]

    with open(filename, 'w', encoding='utf-8') as file:
        file.write('|'.join(headers) + '\n')

        for tx in enriched_transactions:
            row = []
            for field in headers:
                value = tx.get(field)
                row.append("" if value is None else str(value))
            file.write('|'.join(row) + '\n')

    print(f"Enriched data saved to: {filename}")
