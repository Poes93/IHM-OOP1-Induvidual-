class Customer:
    def __init__(self, customer_id, name, email, city):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.city = city

    def label(self):
        return "Kund"

    def __str__(self):
        return f"{self.label()}: {self.name} ({self.city})"

class PrivateCustomer(Customer):
    def __init__(self, customer_id, name, email, city, personal_id):
        super().__init__(customer_id, name, email, city)
        self.personal_id = personal_id

    def label(self):
        return "Privatkund"

class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, org_number):
        super().__init__(customer_id, name, email, city)
        self.org_number = org_number

    def label(self):
        return "Företagskund"

maja = PrivateCustomer("C41902", "Maja Lindqvist", "maja.lindqvist@mail.se", "Malmö", "19920415-2842")
oskar = PrivateCustomer("C73215", "Oskar Bergström", "oskar.b@example.com", "Uppsala", "19881103-4191")
nadia = PrivateCustomer("C19488", "Nadia Al-Mansoor", "nadia.almansoor@mail.io", "Västerås", "19950722-6520")
hugo = PrivateCustomer("C64821", "Hugo Nyström", "hugo.nystrom@mail.com", "Örebro", "19830219-1075")
ebba = PrivateCustomer("C82049", "Ebba Ekström", "ebba@ekstrom.org", "Helsingborg", "19990930-8364")

nordvik = CompanyCustomer("C51204", "Nordvik Logistik AB", "kontakt@nordviklogistik.se", "Göteborg", "556842-1920")
solberg = CompanyCustomer("C28941", "Solberg Arkitektur", "hello@solbergarkitektur.se", "Stockholm", "559104-7731")
kronholm = CompanyCustomer("C90417", "Kronholm Energi AB", "info@kronholmenergi.se", "Luleå", "556719-4082")
dalen = CompanyCustomer("C67352", "Dalen Bryggeri & Co", "order@dalenbryggeri.se", "Falun", "969745-3109")
skandia = CompanyCustomer("C14890", "Skandia Medtech AB", "team@skandiamedtech.io", "Uppsala", "559283-6415")

customers = [
    maja, oskar, nadia, hugo, ebba,
    nordvik, solberg, kronholm, dalen, skandia,
]

for customer in customers:
    print(customer)