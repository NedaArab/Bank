class User:
    def __init__(self,id,firstname,lastname,username,password,status,role_id):
        self.id=id
        self.firstname=firstname
        self.lastname=lastname
        self.username=username
        self.password=password
        self.status=bool(status)
        self.role_id=role_id

    def get_full_name(self):
        return f"{self.firstname} {self.lastname}"

    def show_role_title(self):
        match self.role_id:
            case 1:
                return "Admin"
            case 2:
                return "User"
            case _:
                raise ValueError("Invalid value for role_id")

