import json
from pathlib import Path
from app.dashboards.adminmenu import AdminMenu
from app.dashboards.staffmenu import StaffMenu
from app.authentication.staff_signup import StaffSignup

class Dashboard:
    def __init__(self):
        self.staff_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\staff.json")
        self.admin_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\admin.json")

    def load_json(self, path):
        if path.exists() and path.stat().st_size > 0:
            with open(path, "r") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return []
        return []

    # --------------------- Login ---------------------
    def login(self):
        staff_list = self.load_json(self.staff_path)
        admin_list = self.load_json(self.admin_path)

        users = admin_list + staff_list  

        if not users:
            print(" No users found. Please add users to JSON files")
            return None

        print("\n=== LOGIN ===\n")
        email = input("Enter Email: ").strip()
        password = input("Enter Password: ").strip()

        user = next((u for u in users if u["email"] == email and u["password"] == password), None)

        if not user:
            print("\nInvalid email or password.\n")
            return None

        print(f"\nWelcome {user['name']}! You are signed in as {user['role']}.\n")

        if user["role"].lower() == "admin":
            AdminMenu.restaurant_menu()
        elif user["role"].lower() == "staff":
            StaffMenu.restaurant_menu()
        else:
            print("Unknown role. Contact administrator.")

        return user

    # --------------------- Run Dashboard ---------------------
    def run(self):
        while True:
            print("======== WELCOME TO VEGGIE DELIGHT ========")
            print("\n------------Dashboard----------------")
            print("1. Staff SignUp")
            print("2. SignIn")
            print("3. Exit")
            choice = input("Please enter your choice: ").strip()

            if choice == "1":
                signup = StaffSignup()
                signup.signup()
            elif choice == "2":
                self.login()
            elif choice == "3":
                print("Thank you for visiting!")
                break
            else:
                print("Invalid choice. Try again.")



