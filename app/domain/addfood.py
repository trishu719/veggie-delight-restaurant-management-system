import json
from pathlib import Path

menu_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\food.json")

# Load menu JSON
with open(menu_path, "r") as file:
    data = json.load(file)

sections = data["restaurant"]["sections"]

def additem():
    print("\n=== ADD NEW FOOD ITEM ===\n")
    
    # Show sections
    print("Available Sections:")
    for idx, sec in enumerate(sections, 1):
        print(f"{idx}. {sec['section_name']}")
    
    # Choose section
    while True:
        try:
            choice = int(input("\nSelect section number to add food: "))
            if 1 <= choice <= len(sections):
                section = sections[choice - 1]
                break
            else:
                print("❌ Invalid choice. Enter a valid section number.")
        except ValueError:
            print("❌ Please enter a number.")

    # Food ID
    fid = input("Enter Item ID (e.g., S11, M11): ").strip()
    if not fid:
        print("❌ Invalid ID! Cannot be empty.")
        return

    # Food Name
    name = input("Enter Item Name: ").strip()
    if not name.replace(" ", "").isalpha():
        print("❌ Invalid Name! Only alphabetic characters allowed.")
        return

    # Half Price
    half = input("Enter Half Price (Rs): ").strip()
    if not half.isdigit() or int(half) <= 0 or half.startswith("0"):
        print("❌ Invalid Half Price! Must be a number greater than 0 and not start with 0.")
        return

    # Full Price
    full = input("Enter Full Price (Rs): ").strip()
    if not full.isdigit() or int(full) <= 0 or full.startswith("0"):
        print("❌ Invalid Full Price! Must be a number greater than 0 and not start with 0.")
        return

    # Add new item to section
    new_item = {
        "fid": fid,
        "name": name,
        "half": half,
        "full": full
    }

    section["items"].append(new_item)

    # Save back to JSON
    with open(menu_path, "w") as file:
        json.dump(data, file, indent=4)

    print(f"\n✅ '{name}' added successfully to {section['section_name']} section!\n")
