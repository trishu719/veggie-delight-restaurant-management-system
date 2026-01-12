import json
from pathlib import Path
from datetime import datetime, timedelta

tables_path = Path(r"D:\githubCode\Restaurant_Management_system\app\database\tables.json")

if tables_path.exists() and tables_path.stat().st_size > 0:
    with open(tables_path, "r") as file:
        try:
            tables_data = json.load(file)
        except json.JSONDecodeError:
            tables_data = {"tables": []}
else:

    tables_data = {
        "tables": [
            {"table_id": 1, "seats": 6, "bookings": []},
            {"table_id": 2, "seats": 4, "bookings": []},
            {"table_id": 3, "seats": 8, "bookings": []},
            {"table_id": 4, "seats": 2, "bookings": []},
            {"table_id": 5, "seats": 6, "bookings": []}
        ]
    }

def bookingtable():

    def is_table_available(table, date, start_time, duration_hours):
        requested_start = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
        requested_end = requested_start + timedelta(hours=duration_hours)
        
        for booking in table["bookings"]:
            booked_start = datetime.strptime(f"{booking['date']} {booking['time']}", "%Y-%m-%d %H:%M")
            booked_end = booked_start + timedelta(hours=booking["duration_hours"])
        
            if requested_start < booked_end and requested_end > booked_start:
                return False
        return True

    def show_available_tables(date, start_time, duration_hours, seats_required):
        return [table for table in tables_data["tables"]
                if table["seats"] >= seats_required and is_table_available(table, date, start_time, duration_hours)]

    def book_table():
        print("\n=== TABLE BOOKING ===\n")
        customer_name = input("Enter your name: ").strip()
        
        while True:
            mobile = input("Enter mobile number (10 digits): ").strip()
            if mobile.isdigit() and len(mobile) == 10:
                break
            print("Invalid mobile number. Enter 10 digits.")
        
        date = input("Enter booking date (YYYY-MM-DD): ").strip()
        start_time = input("Enter booking time (HH:MM, 24-hour): ").strip()
        duration_hours = float(input("Enter duration in hours: "))
        seats_required = int(input("Number of seats required: "))

        booking_datetime = datetime.strptime(f"{date} {start_time}", "%Y-%m-%d %H:%M")
        now = datetime.now()
        if booking_datetime < now:
            print("\nCannot book a table in the past. Please select a future date/time.\n")
            return

        available_tables = show_available_tables(date, start_time, duration_hours, seats_required)
        
        if not available_tables:
            print("\n No tables available for this time and seats requirement.\n")
            return
        
        print("\nAvailable Tables:")
        for t in available_tables:
            print(f"Table ID: {t['table_id']}, Seats: {t['seats']}")
        
        while True:
            table_id = int(input("\nEnter Table ID to book: "))
            table_to_book = next((t for t in available_tables if t["table_id"] == table_id), None)
            if table_to_book:
                break
            print("Invalid Table ID or table not available. Choose again.")
        
        table_to_book["bookings"].append({
            "customer_name": customer_name,
            "mobile": mobile,
            "date": date,
            "time": start_time,
            "duration_hours": duration_hours,
            "seats": seats_required
        })

        with open(tables_path, "w") as file:
            json.dump(tables_data, file, indent=4)
        
        print(f"\nTable {table_id} booked successfully for {customer_name} ({mobile})!\n")

    

