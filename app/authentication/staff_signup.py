import json
import re
from pathlib import Path
from app.logs.logger import write_logs

class StaffSignup:
    def __init__(self):
        self.staff_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\staff.json")
        self.staff_list = self.load_staff()

    def load_staff(self):
        if self.staff_path.exists() and self.staff_path.stat().st_size > 0:
            with open(self.staff_path, "r") as file:
                try:
                    return json.load(file)
                except json.JSONDecodeError:
                    return []
        return []

    def save_staff(self):
        with open(self.staff_path, "w") as file:
            json.dump(self.staff_list, file, indent=4)

    def get_name(self):
        while True:
            try:
                name = input("Enter Name: ").strip()
                if name.isalpha():
                    return name
            except Exception as e:
                write_logs(e)
                print("Invalid name. Only alphabets allowed.")

    def get_email(self):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        while True:
            email = input("Enter Email: ").strip()
            if re.match(pattern, email):
                if any(s["email"] == email for s in self.staff_list):
                    print("Email already registered.")
                else:
                    return email
            else:
                print("Invalid email format.")

    def get_password(self):
        while True:
            password = input("Enter Password (8 digits): ").strip()
            if password.isdigit() and len(password) == 8:
                return password
            print(" Password must be exactly 8 digits.")

    def get_phone(self):
        while True:
            phone = input("Enter Phone Number (Start with 91): ").strip()
            if phone.isdigit() and phone.startswith("91") and len(phone) == 12:
                return phone
            print(" Phone number must start with 91 and contain 12 digits.")

    def get_qualifications(self):
        qualifications = []
        while True:
            qual = input("Enter Qualification: ").strip()
            qualifications.append(qual)
            more = input("Add more qualification? (y/n): ").lower()
            if more != "y":
                return qualifications

    def signup(self):
        print("\n===== STAFF SIGNUP =====\n")

        staff_data = {
            "name": self.get_name(),
            "email": self.get_email(),
            "password": self.get_password(),
            "phone": self.get_phone(),
            "qualifications": self.get_qualifications(),
            "role": "staff"
        }

        self.staff_list.append(staff_data)
        self.save_staff()

        print(f"\nStaff {staff_data['name']} registered successfully!\n")
