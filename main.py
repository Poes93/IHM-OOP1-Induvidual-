from customer import PrivateCustomer, CompanyCustomer
from register import DuplicateCustomerError, CustomerRegister

def show(customer):
    if not in customers:
        print("Inga kunder finns")
    for customer in customers:
        print(customer)

def add_client(register):
    customer_type = input("P/F")
    customer_id = input("Kund-ID: ")
    name = input("Namn: ")
    email = input("Email: ")
    city = input("Stad: ")
    number = input("Person eller Organisationsnummer: ")

    try:
        if customer_type == "P":
            register.add(PrivateCustomer(customer_id, name, email, city, number))
        elif customer_type == "F";
            register.add(CompanyCustomer(customer_id, name, email, city, number))
        else:
            print("Välj P för Privat eller F för Företag")
    except (ValueError, DuplicateCustomerError) as error:
        print("Fel: ", error)

def delete_customer(register):
    customer_id = input("ID: ")
    if not register.remove(customer_id)
        print("Ingen kund med det ID:t")

        
