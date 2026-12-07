import csv
import json
from customer import PrivateCustomer, CompanyCustomer

COLUMNS = ["customer_type", "customer_id", "name", "email", "city", "personal_id", "org_number"]

class DuplicateCustomerError(Exception):
    pass

def create_customer(row):
    if row ["customer type"] == "privat":
        return PrivateCustomer(row["Customer_id"], row["name"], row["email"], row["city"], row["personal_number"])
    elif row ["customer type"] == "företag":
        return CompanyCustomer(row["Customer_id"], row["name"], row["email"], row["city"], row["organisation_number"])
    else:
        raise ValueError(f"Okänd kundtyp: {row['customer_type']}")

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
        """Läser in kunder. Ogiltiga rader hoppas över med ett felmeddelande."""
        self.customers = []
        for number, row in enumerate(rows, start=1):
            try:
                self.add(create_customer(row))
            except (ValueError, KeyError, DuplicateCustomerError) as error:
                print(f"Ogiltig rad {number}: {error}")

    def save_csv(self, filename):
        with open(filename, "w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=COLUMNS)
            writer.writeheader()
            for customer in self.customers:
                writer.writerow(customer.to_dict())

    def load_csv(self, filename):
        with open(filename, "r", encoding="utf-8", newline="") as file:
            self.load_rows(csv.DictReader(file))

    def save_json(self, filename):
        with open(filename, "w", encoding="utf-8") as file:
            json.dump([c.to_dict() for c in self.customers], file, ensure_ascii=False, indent=2)

    def load_json(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            self.load_rows(json.load(file))

    
    

    