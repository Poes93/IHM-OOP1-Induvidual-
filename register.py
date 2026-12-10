import csv
import json
import os
from customer import PrivateCustomer, CompanyCustomer

COLUMNS = ["customer_type", "customer_id", "name", "email", "city", "personal_id", "org_number"]

class DuplicateCustomerError(Exception):
    pass

def create_customer(row):
    customer_type = row["customer_type"].strip().lower()
    if customer_type == "privat":
        return PrivateCustomer(row["customer_id"], row["name"], row["email"], row["city"], row["personal_id"])
    elif customer_type == "företag":
        return CompanyCustomer(row["customer_id"], row["name"], row["email"], row["city"], row["org_number"])
    else:
        raise ValueError(f"Okänd kundtyp: {customer_type}")

def write_atomic(filename, write_fn):
    # Write to a temp file first, so a failed export never truncates the old file.
    tmp = filename + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as file:
        write_fn(file)
    os.replace(tmp, filename)

class CustomerRegister:
    def __init__(self):
        self.customers = []

    def find(self, customer_id):
        for customer in self.customers:
            if customer.customer_id == customer_id:
                return customer
        return None

    def add(self, customer):
        if self.find(customer.customer_id):
            raise DuplicateCustomerError(f"Kund-id {customer.customer_id} finns redan.")
        self.customers.append(customer)

    def remove(self, customer_id):
        customer = self.find(customer_id)
        if customer:
            self.customers.remove(customer)
            return True
        return False

    def search(self, text):
        return [c for c in self.customers if text.lower() in c.name.lower()]

    def filter(self, city, customer_type):
        result = []
        for c in self.customers:
            if city and c.city.lower() != city.lower():
                continue
            if customer_type and c.label() != customer_type:
                continue
            result.append(c)
        return result

    def load_rows(self, rows):
        # Build the new list first; the current register is replaced only at the end.
        new_register = CustomerRegister()
        errors = 0
        for number, row in enumerate(rows, start=1):
            try:
                new_register.add(create_customer(row))
            except (ValueError, KeyError, DuplicateCustomerError) as error:
                errors += 1
                print(f"Ogiltig rad {number}: {error}")
        self.customers = new_register.customers
        return len(self.customers), errors

    def save_csv(self, filename):
        rows = [c.to_dict() for c in self.customers]
        def write(file):
            writer = csv.DictWriter(file, fieldnames=COLUMNS)
            writer.writeheader()
            writer.writerows(rows)
        write_atomic(filename, write)

    def load_csv(self, filename):
        with open(filename, "r", encoding="utf-8-sig", newline="") as file:
            return self.load_rows(csv.DictReader(file))

    def save_json(self, filename):
        rows = [c.to_dict() for c in self.customers]
        write_atomic(filename, lambda file: json.dump(rows, file, ensure_ascii=False, indent=2))

    def load_json(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            return self.load_rows(json.load(file))
