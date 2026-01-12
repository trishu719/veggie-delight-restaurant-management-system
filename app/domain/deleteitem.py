import json
from pathlib import Path

menu_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\food.json")

# Load menu JSON
with open(menu_path, "r") as file:
    data = json.load(file)

sections = data["restaurant"]["sections"]

def deleteitem():
    print("\n=== DELETE FOOD ITEM ===\n")
    
    # Show sections
    print("Available Sections:")
    for idx, sec in enumerate(sections, 1):
        print(f"{idx}. {sec['section_name']}")

    # Choose section
    while True:
        try:
            choice = int(input("\nSelect section number: "))
            if 1 <= choice <= len(sections):
                section = sections[choice - 1]
                break
            else:
                print("❌ Invalid choice. Enter a valid section number.")
        except ValueError:
            print("❌ Please enter a number.")

    # Show items in section
    if not section["items"]:
        print(f"\n❌ No items in {section['section_name']} section to delete.\n")
        return

    print(f"\nItems in {section['section_name']}:")
    print("ID\tName\tHalf\tFull")
    print("-"*30)
    for item in section["items"]:
        print(f"{item['fid']}\t{item['name']}\t{item['half']}\t{item['full']}")

    # Enter Item ID to delete
    fid_to_delete = input("\nEnter Item ID to delete: ").strip()

    # Find and delete item
    for idx, item in enumerate(section["items"]):
        if item["fid"] == fid_to_delete:
            deleted_item = section["items"].pop(idx)
            with open(menu_path, "w") as file:
                json.dump(data, file, indent=4)
            print(f"\n✅ '{deleted_item['name']}' has been deleted from {section['section_name']}.\n")
            return

    print(f"\n❌ Item ID '{fid_to_delete}' not found in {section['section_name']} section.\n")
