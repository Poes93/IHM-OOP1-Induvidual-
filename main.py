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

def delete_client(register):
    customer_id = input("ID: ")
    if not register.remove(customer_id)
        print("Ingen kund med det ID:t")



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
        # lägg till en list meny här samt jag ska göra en funktion 
    elif menu_choice == "4":
        # lägg till en fil meny med import och export val
    elif menu_choice == "5":
        break
    