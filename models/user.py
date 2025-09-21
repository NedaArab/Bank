class User:
    def __init__(self,id,firstname,lastname,username,password,status,role):
        self.id=id
        self.firstname=firstname
        self.lastname=lastname
        self.username=username
        self.password=password
        self.status=status
        self.role=role

    def get_full_name(self):
        return f"{self.firstname} {self.lastname}"

