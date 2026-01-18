from datetime import datetime
from collections import defaultdict

def generate_sales_report(transactions, enriched_transactions, output_file='output/sales_report.txt'):

    total_transactions = len(transactions)
    total_revenue = sum(t['Quantity'] * t['UnitPrice'] for t in transactions)
    avg_order_value = total_revenue / total_transactions if total_transactions else 0

    dates = [t['Date'] for t in transactions]
    start_date, end_date = min(dates), max(dates)

    region_data = defaultdict(lambda: {'sales': 0, 'count': 0})
    product_data = defaultdict(lambda: {'qty': 0, 'revenue': 0})
    customer_data = defaultdict(lambda: {'spent': 0, 'orders': 0})
    daily_data = defaultdict(lambda: {'revenue': 0, 'transactions': 0, 'customers': set()})

    for t in transactions:
        revenue = t['Quantity'] * t['UnitPrice']

        region_data[t['Region']]['sales'] += revenue
        region_data[t['Region']]['count'] += 1

        product_data[t['ProductName']]['qty'] += t['Quantity']
        product_data[t['ProductName']]['revenue'] += revenue

        customer_data[t['CustomerID']]['spent'] += revenue
        customer_data[t['CustomerID']]['orders'] += 1

        daily_data[t['Date']]['revenue'] += revenue
        daily_data[t['Date']]['transactions'] += 1
        daily_data[t['Date']]['customers'].add(t['CustomerID'])

    enriched = [t for t in enriched_transactions if t.get('API_Match')]
    failed = list(set(t['ProductID'] for t in enriched_transactions if not t.get('API_Match')))
    success_rate = (len(enriched) / len(enriched_transactions)) * 100 if enriched_transactions else 0

    with open(output_file, 'w', encoding='utf-8') as f:

        f.write("=" * 44 + "\n")
        f.write("        SALES ANALYTICS REPORT\n")
        f.write(f"      Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"      Records Processed: {total_transactions}\n")
        f.write("=" * 44 + "\n\n")

        f.write("OVERALL SUMMARY\n")
        f.write("-" * 44 + "\n")
        f.write(f"Total Revenue:        ₹{total_revenue:,.2f}\n")
        f.write(f"Total Transactions:   {total_transactions}\n")
        f.write(f"Average Order Value:  ₹{avg_order_value:,.2f}\n")
        f.write(f"Date Range:           {start_date} to {end_date}\n\n")

        f.write("REGION-WISE PERFORMANCE\n")
        f.write("-" * 44 + "\n")
        f.write("Region     Sales Amount     % of Total   Transactions\n")

        for r, d in sorted(region_data.items(), key=lambda x: x[1]['sales'], reverse=True):
            percent = (d['sales'] / total_revenue) * 100
            f.write(f"{r:<10} ₹{d['sales']:>10,.2f}     {percent:>6.2f}%       {d['count']}\n")

        f.write("\nTOP 5 PRODUCTS\n")
        f.write("-" * 44 + "\n")
        f.write("Rank   Product Name        Quantity Sold   Revenue\n")

        for i, (p, d) in enumerate(sorted(product_data.items(),
                                          key=lambda x: x[1]['qty'], reverse=True)[:5], 1):
            f.write(f"{i:<6} {p:<18} {d['qty']:<15} ₹{d['revenue']:,.2f}\n")

        f.write("\nTOP 5 CUSTOMERS\n")
        f.write("-" * 44 + "\n")
        f.write("Rank   Customer ID   Total Spent     Orders\n")

        for i, (c, d) in enumerate(sorted(customer_data.items(),
                                          key=lambda x: x[1]['spent'], reverse=True)[:5], 1):
            f.write(f"{i:<6} {c:<12} ₹{d['spent']:,.2f}     {d['orders']}\n")

        f.write("\nDAILY SALES TREND\n")
        f.write("-" * 44 + "\n")
        f.write("Date         Revenue        Transactions   Unique Customers\n")

        for date in sorted(daily_data):
            d = daily_data[date]
            f.write(f"{date}   ₹{d['revenue']:>10,.2f}     {d['transactions']:<12} {len(d['customers'])}\n")

        best_day = max(daily_data.items(), key=lambda x: x[1]['revenue'])

        f.write("\nPRODUCT PERFORMANCE ANALYSIS\n")
        f.write("-" * 44 + "\n")
        f.write(f"Best Selling Day: {best_day[0]} (₹{best_day[1]['revenue']:,.2f})\n\n")

        f.write("API ENRICHMENT SUMMARY\n")
        f.write("-" * 44 + "\n")
        f.write(f"Total Products Enriched: {len(enriched_transactions)}\n")
        f.write(f"Successful Enrichments: {len(enriched)}\n")
        f.write(f"Success Rate: {success_rate:.2f}%\n\n")

        if failed:
            f.write("Products Not Enriched:\n")
            for p in failed:
                f.write(f"- {p}\n")
