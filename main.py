import os
from customer import PrivateCustomer, CompanyCustomer
from register import DuplicateCustomerError, CustomerRegister

def show(customers):
    if not customers:
        print("Inga kunder finns")
    for customer in customers:
        print(customer)

def add_client(register):
    customer_type = input("P / F: ")
    customer_id = input("Kund-ID: ")
    name = input("Namn: ")
    email = input("Email: ")
    city = input("Stad: ")
    number = input("Person eller Organisationsnummer: ")

    try:
        if customer_type == "P":
            register.add(PrivateCustomer(customer_id, name, email, city, number))
        elif customer_type == "F":
            register.add(CompanyCustomer(customer_id, name, email, city, number))
        else:
            print("Välj P för Privat eller F för Företag")
    except (ValueError, DuplicateCustomerError) as error:
        print("Fel: ", error)

def delete_client(register):
    customer_id = input("ID: ")
    if not register.remove(customer_id):
        print("Ingen kund med det ID:t")

def list_menu(register):
    print("1: Lista   2: Sök   3: Filtrera")
    choice = input("Tryck: ")
    if choice == "1":
        show(register.customers)
        print()
    elif choice == "2":
        show(register.search(input("Namn: ")))
    elif choice == "3":
        city = input("Stad: ")
        customer_type = input("Privat eller företag: ")
        show(register.filter(city, customer_type))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, "customers.csv")
JSON_FILE = os.path.join(BASE_DIR, "customers.json")

def file_menu(register):
    print("1. Exportera CSV  2. Importera CSV  3. Exportera JSON  4. Importera JSON")
    choice = input("Enter: ")
    try:
        if choice == "1":
            register.save_csv(CSV_FILE)
            print("Klart.")
        elif choice == "2":
            imported, errors = register.load_csv(CSV_FILE)
            print(f"Importerade {imported} kunder, {errors} ogiltiga rader.")
        elif choice == "3":
            register.save_json(JSON_FILE)
            print("Klart.")
        elif choice == "4":
            imported, errors = register.load_json(JSON_FILE)
            print(f"Importerade {imported} kunder, {errors} ogiltiga rader.")
        else:
            print("Välj 1-4.")
    except FileNotFoundError:
        print("Filen finns inte.")
    except (OSError, ValueError) as error:
        print("Fel:", error)

register = CustomerRegister()

try:
    imported, errors = register.load_csv(CSV_FILE)
    print(f"Läste in {imported} kunder från customers.csv.")
except FileNotFoundError:
    print("Ingen customers.csv hittades, startar med tomt register.")

while True:
    print("1: Lägg till")
    print("2: Ta bort")
    print("3: Lista, sök och filter")
    print("4: Import/ Export")
    print("5: Avsluta")
    menu_choice = input("Enter: ")

    if menu_choice == "1":
        add_client(register)
    elif menu_choice == "2":
        delete_client(register)
    elif menu_choice == "3":
        list_menu(register)
    elif menu_choice == "4":
        file_menu(register)
    elif menu_choice == "5":
        break





    # Directly load CSV as default on start
    # Save CSV