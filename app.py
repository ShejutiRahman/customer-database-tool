# ----------------------------
# Customer Database Tool
# Simple CRUD operations using CSV
# Created as part of data career practice
# ----------------------------

import csv

FILENAME = "customers.csv"

# Load customer records from CSV file into a list of dictionaries

def load_customers():
    customers = []
    try:
        with open(FILENAME, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                customers.append(row)
    except FileNotFoundError:
        print("customers.csv not found. Creating a new file.")
        with open(FILENAME, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "name", "email", "phone"])
            writer.writeheader()
    return customers

# Save the current customer list back into the CSV file

def save_customers(customers):
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["id", "name", "email", "phone"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for c in customers:
            writer.writerow(c)

# Display all customers in a clean, readable format

def list_customers(customers):
    if not customers:
        print("No customers found.")
        return
    print("\nCustomer list:")
    for c in customers:
        print(f'{c["id"]}: {c["name"]} | {c["email"]} | {c["phone"]}')
    print()

# Search for customers by name (case-insensitive match)

def search_customers(customers):
    term = input("Search name: ").strip().lower()
    results = [c for c in customers if term in c["name"].lower()]
    if not results:
        print("No matches.")
    else:
        print("\nSearch results:")
        for c in results:
            print(f'{c["id"]}: {c["name"]} | {c["email"]} | {c["phone"]}')
    print()

# Add a new customer with a unique auto-incremented ID

def add_customer(customers):
    name = input("Name: ").strip()
    email = input("Email: ").strip()
    phone = input("Phone: ").strip()
    new_id = 1
    if customers:
        max_id = max(int(c["id"]) for c in customers)
        new_id = max_id + 1
    new_customer = {
        "id": str(new_id),
        "name": name,
        "email": email,
        "phone": phone,
    }
    customers.append(new_customer)
    save_customers(customers)
    print("Customer added.\n")

# Main program loop: menu, user choices, and actions

def main():
    customers = load_customers()

    while True:
        print("=== Customer Database Tool ===")
        print("1. List customers")
        print("2. Search customers")
        print("3. Add customer")
        print("4. Exit")
        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            list_customers(customers)
        elif choice == "2":
            search_customers(customers)
        elif choice == "3":
            add_customer(customers)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()

