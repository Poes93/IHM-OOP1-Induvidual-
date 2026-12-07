class Customer:
    def __init__(self, customer_id, name, email, city):
        self.customer_id = customer_id
        self.name = name
        self.email = email
        self.city = city

    @property
    def mail(self):
        return self._email

    @ email.setter
    def email (self, value):
        if not value or value.count("@") !=1 or value.startswith("@") or value.endswith("@"):
            raise ValueError(f"Ogiltig Email: {value}. Försök igen")
        self._email = value

    def label(self):
        return "kund"

    def to_dict(self):
        return {
            "customer_type": self.label(),
            "customer_id": self.customer_id(),
            "name": self.name(),
            "email": self.email(), 
            "city": self.city(), 
            "personal_number": "",
            "organisation_number": "",
        }
    
    def __str__ (self):
        return f"{self.customer_id} {self.name} {self.city} {self.email} [{self.label()}]"


class PrivateCustomer(Customer):
    def __init__(self, customer_id, name, email, city, personal_number):
        super().__init__(customer_id, name, email, city)    
        self.personal_number = personal_number

    def label(self):
        return "Privat"

    def to_dict(self):
        data = super().to_dict()
        data["Personal Number"] = self.personal_number
        return data

class CompanyCustomer(Customer):
    def __init__(self, customer_id, name, email, city, organisation_number):
        super().__init__(customer_id, name, email, city)
        self.organisation_number = organisation_number

    def label(self):
        return "Företag"    

    def to_dict(self):
        data = super().to_dict() 
        data["Org_Nummber"] = self.organisation_number
        return data
 
    
 