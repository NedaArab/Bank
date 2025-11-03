from ttkbootstrap import Frame,Label,Button,Entry
from ttkbootstrap.dialogs import Messagebox
from datetime import datetime
from BusinessLogicLayer.account_business_logic import AccountBusinessLogic

class UpdateAccountFrame(Frame):
    def __init__(self,window,main_view):
        super().__init__(window)

        self.main_view=main_view

        self.account_business_logic=AccountBusinessLogic()

        self.grid_columnconfigure(1,weight=1)

        self.new_account_label = Label(self, text="Update Account Frame",bootstyle="inverse_primary",anchor="center")
        self.new_account_label.grid(row=0, column=0,columnspan=2, padx=(10, 5), pady=(10,5))

        self.firstname_label=Label(self,text="Firstname")
        self.firstname_label.grid(row=1,column=0,padx=(10,5),pady=5,sticky="e")

        self.firstname_entry=Entry(self)
        self.firstname_entry.grid(row=1,column=1,padx=(0,10),pady=5,sticky="ew")

        self.lastname_label = Label(self, text="Lastname")
        self.lastname_label.grid(row=2, column=0, padx=(10, 5), pady=5, sticky="e")

        self.lastname_entry = Entry(self)
        self.lastname_entry.grid(row=2, column=1, padx=(0, 10), pady=5, sticky="ew")

        self.national_code_label = Label(self, text="National Code")
        self.national_code_label.grid(row=3, column=0, padx=(10, 5), pady=5, sticky="e")

        self.national_code_entry = Entry(self)
        self.national_code_entry.grid(row=3, column=1, padx=(0, 10), pady=5, sticky="ew")

        self.phone_number_label = Label(self, text="Phone Number")
        self.phone_number_label.grid(row=4, column=0, padx=(10, 5), pady=5, sticky="e")

        self.phone_number_entry = Entry(self)
        self.phone_number_entry.grid(row=4, column=1, padx=(0, 10), pady=5, sticky="ew")

        self.submit_button=Button(self,text="Submit",bootstyle="primary",command=self.submit)
        self.submit_button.grid(row=5, column=1, padx=(0, 10), pady=5, sticky="w")

    def set_current_user(self,current_user):
        self.current_user=current_user

    def set_account_id(self,account_id):
        self.account_id=account_id
        result=self.account_business_logic.get_account_with_id(self.current_user,self.account_id)
        if not result.success:
            Messagebox.show_error(result.message,"Error")
        account=result.data
        self.firstname_entry.insert(0,account.firstname)
        self.lastname_entry.insert(0, account.lastname)
        self.national_code_entry.insert(0, account.national_code)
        self.phone_number_entry.insert(0, account.phone_number)

    def submit(self):
        new_firstname=self.firstname_entry.get()
        new_lastname=self.lastname_entry.get()
        new_national_code=self.national_code_entry.get()
        new_phone_number=self.phone_number_entry.get()

        result=self.account_business_logic.update(self.current_user,self.account_id,
                                                  new_firstname, new_lastname, new_national_code, new_phone_number)
        if not result.success:
            Messagebox.show_error(result.message,"Error",)

        self.firstname_entry.delete(0,"end")
        self.lastname_entry.delete(0, "end")
        self.national_code_entry.delete(0, "end")
        self.phone_number_entry.delete(0, "end")
        home_frame=self.main_view.switch_frame("home")
        home_frame.get_account_list()