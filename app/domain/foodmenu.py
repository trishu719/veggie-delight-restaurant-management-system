import json
from pathlib import Path

MENU_FILE = Path(r"D:\githubCode\Restaurant_Management_system\app\database\food.json") 

def load_menu():
    """Load menu JSON from file."""
    if not MENU_FILE.exists():
        print(" Menu file not found!")
        return None

    with open(MENU_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            print(" Error decoding menu JSON!")
            return None

def display_menu(menu):
    """Print the menu nicely in terminal."""
    if not menu or "restaurant" not in menu or "sections" not in menu["restaurant"]:
        print(" Invalid menu structure!")
        return

    print(f"\n========== {menu['restaurant']['name']} MENU ==========\n")

    for section in menu["restaurant"]["sections"]:
        print(f"----- {section['section_name'].upper()} -----")
        print(f"{'ID':<6} {'Item Name':<25} {'Half':<6} {'Full':<6}")
        print("-" * 50)

        for item in section["items"]:
            print(f"{item['fid']:<6} {item['name']:<25} {item['half']:<6} {item['full']:<6}")

        print("\n")  

def main():
    menu = load_menu()
    if menu:
        display_menu(menu)

