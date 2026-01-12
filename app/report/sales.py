import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

ORDER_FILE = Path(r"D:\githubCode\Restaurant_Management_system/app/database/orders.json") 

def load_orders():
    if not ORDER_FILE.exists():
        return []

    with open(ORDER_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def generate_revenue_report(orders):
    
    total_revenue = 0
    daily_revenue = defaultdict(int)
    item_summary = defaultdict(int)

    for order in orders:
        total = order.get("total", 0)
        total_revenue += total

        date = order.get("order_time", "").split(" ")[0] 
        daily_revenue[date] += total

        item_name = order.get("item_name", "Unknown")
        item_summary[item_name] += order.get("quantity", 0)

    report = {
        "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_orders": len(orders),
        "total_revenue": total_revenue,
        "daily_revenue": dict(daily_revenue),
        "item_summary": dict(item_summary)
    }
    return report


def print_report(report):
    print("\n===== Revenue Report =====")
    print(f"Report generated at: {report['generated_at']}")
    print(f"Total Orders: {report['total_orders']}")
    print(f"Total Revenue: ₹{report['total_revenue']}\n")

    print("Revenue by Date:")
    for date, revenue in sorted(report['daily_revenue'].items()):
        print(f"  {date}: ₹{revenue}")

    print("\nItems Sold:")
    for item, qty in report['item_summary'].items():
        print(f"  {item}: {qty} pcs")
    print("===========================\n")

