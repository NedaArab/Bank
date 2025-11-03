from ttkbootstrap import Frame, Label, Entry, Button,INFO
from ttkbootstrap.dialogs import Messagebox
from BusinessLogicLayer.user_business_logic import UserBusinessLogic

class UserLoginFrame(Frame):
    def __init__(self,window,main_view):
        super().__init__(window)

        self.main_view=main_view

        self.user_business_logic=UserBusinessLogic()
        self.grid_columnconfigure(1,weight=1)

        self.login_label = Label(self, text="Login Frame",bootstyle="inverse_primary",anchor="center")
        self.login_label.grid(row=0, column=0,columnspan=2, padx=0, pady=(0,5),sticky="ew")

        self.username_label=Label(self,text="Username")
        self.username_label.grid(row=1,column=0,padx=(10,5),pady=5, sticky="e")

        self.username_entry=Entry(self)
        self.username_entry.insert(0,"beta")
        self.username_entry.grid(row=1,column=1,padx=(5,10),pady=5,sticky="ew")

        self.password_label = Label(self, text="Password")
        self.password_label.grid(row=2, column=0, padx=(10, 5), pady=5, sticky="e")

        self.password_entry = Entry(self,show="*")
        self.password_entry.insert(0,"beta1234")
        self.password_entry.grid(row=2, column=1, padx=(5, 50), pady=5, sticky="ew")

        self.show_button=Button(self, text="@@",bootstyle=INFO,command=self.show)
        self.show_button.grid(row=2, column=1, padx=(5, 10), pady=5, sticky="e")

        self.login_button=Button(self,text="Login",bootstyle="primary",command=self.login)
        self.login_button.grid(row=3, column=1, padx=(5, 5), pady=5, sticky="w")

        self.register_button = Button(self, text="Register",bootstyle="success",command=self.register_button)
        self.register_button.grid(row=4, column=1, padx=(5, 5), pady=5, sticky="w")

    def login(self):
        username=self.username_entry.get()
        password=self.password_entry.get()

        result=self.user_business_logic.login(username, password)
        if result.success:
            home_frame=self.main_view.switch_frame("home")
            home_frame.set_current_user(result.data)

        else:
            Messagebox.show_error(result.message,"Error")

    def register_button(self):
        register_frame=self.main_view.switch_frame("register")

    def show(self):
        if self.password_entry.cget("show")=="*":
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")
