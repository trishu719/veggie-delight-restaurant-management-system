import json
from pathlib import Path
from datetime import datetime

menu_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\food.json")
orders_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\orders.json")

# Load menu JSON
with open(menu_path, "r") as file:
    data = json.load(file)

sections = data["restaurant"]["sections"]

def placeorder():
    print("\n========== PLACE ORDER ==========\n")

    # Flatten all items with section info
    all_items = []
    for section in sections:
        for item in section["items"]:
            all_items.append({**item, "section": section["section_name"]})

    print("Order by:")
    print("1. Item ID")
    print("2. Item Name")

    choice = input("Enter choice (1 or 2): ").strip()

    selected_item = None

    if choice == "1":
        item_id = input("Enter Item ID: ").strip()
        for item in all_items:
            if item["fid"] == item_id:
                selected_item = item
                break
    elif choice == "2":
        item_name = input("Enter Item Name: ").strip().lower()
        for item in all_items:
            if item["name"].lower() == item_name:
                selected_item = item
                break
    else:
        print("❌ Invalid choice")
        return

    if not selected_item:
        print("❌ Item not found")
        return

    print("\nSelect Size:")
    print("1. Half")
    print("2. Full")

    size_choice = input("Enter choice (1 or 2): ").strip()

    if size_choice == "1":
        size = "Half"
        price = int(selected_item["half"])
    elif size_choice == "2":
        size = "Full"
        price = int(selected_item["full"])
    else:
        print("❌ Invalid size")
        return

    try:
        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("❌ Quantity must be greater than 0")
            return
    except ValueError:
        print("❌ Invalid quantity")
        return

    total = price * quantity

    bill = {
        "order_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "section": selected_item["section"],
        "item_id": selected_item["fid"],
        "item_name": selected_item["name"],
        "size": size,
        "price": price,
        "quantity": quantity,
        "total": total
    }

    # Load existing orders or create new list
    if orders_path.exists() and orders_path.stat().st_size > 0:
        with open(orders_path, "r") as file:
            try:
                orders = json.load(file)
            except json.JSONDecodeError:
                orders = []
    else:
        orders = []

    orders.append(bill)

    with open(orders_path, "w") as file:
        json.dump(orders, file, indent=4)

    # Display bill nicely
    print("\n========== BILL ==========")
    print(f"Section  : {bill['section']}")
    print(f"Item     : {bill['item_name']}")
    print(f"Size     : {bill['size']}")
    print(f"Price    : ₹{bill['price']}")
    print(f"Quantity : {bill['quantity']}")
    print(f"Total    : ₹{bill['total']}")
    print("==========================")
    print("✅ Order saved successfully!\n")
