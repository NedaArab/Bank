class Account:
    def __init__(self,id,firstname,lastname,national_code,balance,opening_date,phone,status):
        self.id=id
        self.firstname=firstname
        self.lastname=lastname
        self.national_code=national_code
        self.balance=balance
        self.opening_date=opening_date
        self.phone_number=phone
        self.status=status

    def get_information(self):
        return f"{self.id}-{self.firstname} {self.lastname}"
