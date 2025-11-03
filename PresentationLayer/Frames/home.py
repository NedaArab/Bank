from tkinter.constants import VERTICAL, HORIZONTAL

from ttkbootstrap import Frame, Label, Button, Entry,Treeview,Scrollbar
from ttkbootstrap.dialogs import Messagebox
from BusinessLogicLayer.account_business_logic import AccountBusinessLogic



class HomeFrame(Frame):
    def __init__(self, window, main_view):
        super().__init__(window)
        self.row_list = []
        self.current_user = None
        self.account_business_logic = AccountBusinessLogic()
        self.main_view = main_view
        self.grid_rowconfigure(4, weight=1)
        self.grid_columnconfigure(0, weight=1)

        self.user_info_label = Label(self,bootstyle="inverse_primary")
        self.user_info_label.grid(row=0, column=0, padx=0, pady=(0, 5), sticky="ew")

        self.new_account_button = Button(self, text="New Account",bootstyle="success", command=self.new_account)
        self.new_account_button.grid(row=2, column=0, padx=(10, 5), pady=(10, 5), sticky="w")

        self.search_entry = Entry(self)
        self.search_entry.grid(row=2, column=0, padx=(140, 85), pady=(10, 5), sticky="ew")

        self.search_button = Button(self, text="Search",bootstyle="info",command=self.search)
        self.search_button.grid(row=2, column=0, padx=(5, 10), pady=(10, 5), sticky="e")

        self.active_button = Button(self, text="Active",bootstyle="warning",command=self.active,state="disabled")
        self.active_button.grid(row=3, column=0, padx=(10, 5), pady=(0, 5), sticky="w")

        self.deactivate_button = Button(self, text="Deactivate",bootstyle="warning",command=self.deactive,state="disabled")
        self.deactivate_button.grid(row=3, column=0, padx=(80, 5), pady=(0, 5), sticky="w")

        self.turnover_button = Button(self, text="Turnover",state="disabled",command=self.turnover)
        self.turnover_button.grid(row=3, column=0, padx=(5, 5), pady=(0, 5))

        self.delete_button = Button(self, text="Delete",bootstyle="danger",command=self.delete,state="disabled")
        self.delete_button.grid(row=3, column=0, padx=(5, 10), pady=(0, 5), sticky="e")

        self.update_button = Button(self, text="Update",bootstyle="warning" ,command=self.update_button,state="disabled")
        self.update_button.grid(row=3, column=0, padx=(5, 85), pady=(0, 5), sticky="e")

        self.logout_button = Button(self, text="Logout",bootstyle="dark", command=self.logout)
        self.logout_button.grid(row=6, column=0, padx=(5, 10), pady=(5, 5), sticky="e")

        self.user_management_button = None

        self.y_scrollbar=Scrollbar(self,orient=VERTICAL)
        self.y_scrollbar.grid(row=4,column=1,sticky="ns")

        self.x_scrollbar = Scrollbar(self, orient=HORIZONTAL)
        self.x_scrollbar.grid(row=5, column=0, sticky="ew")


        self.account_treeview = Treeview(self,bootstyle="success",yscrollcommand=self.y_scrollbar.set,
                                         xscrollcommand=self.x_scrollbar.set,columns=(
            "firstname", "lastname", "national_code", "account_number", "balance", "opening_date", "phone_number",
            "status"))
        self.account_treeview.grid(row=4, column=0, padx=(5,5), pady=(5,5), sticky="nsew")
        self.y_scrollbar.config(command=self.account_treeview.yview)
        self.x_scrollbar.config(command=self.account_treeview.xview)
        self.account_tabel_header()

        self.account_treeview.bind("<<TreeviewSelect>>",self.change_button_state)

    def set_current_user(self, current_user):
        self.current_user = current_user
        self.user_info_label.config(text=current_user.get_full_name())
        if current_user.show_role_title() == "Admin":
            self.user_management_button = Button(self, text="User Management",bootstyle="info",command=self.user_management)
            self.user_management_button.grid(row=1, column=0, padx=(5, 10), pady=(5, 5), sticky="e")
        else:
            if self.user_management_button:
                self.user_management_button.destroy()
        self.get_account_list()

    def logout(self):
        self.main_view.switch_frame("login")

    def account_tabel_header(self):
        self.account_treeview.heading("#0", text="NO")
        self.account_treeview.column("#0", width=50)
        self.account_treeview.heading("#1", text="Firstname")
        self.account_treeview.heading("#2", text="Lastname")
        self.account_treeview.heading("#3", text="National Code")
        self.account_treeview.heading("#4", text="Account number")
        self.account_treeview.heading("#5", text="Balance")
        self.account_treeview.heading("#6", text="Opening Date")
        self.account_treeview.heading("#7", text="Phone Number")
        self.account_treeview.heading("#8", text="Status")

    def account_tabel_body(self, account_list):
        for row in self.row_list:
            self.account_treeview.delete(row)
        self.row_list.clear()

        row_number = 1
        for account in account_list:
            row = self.account_treeview.insert("", "end", iid=account.id, text=str(row_number),
                                               values=(
                                               account.firstname, account.lastname, account.national_code, account.id,
                                               account.balance, account.opening_date, account.phone_number,
                                               "Active" if account.status else "Deactivate"))
            self.row_list.append(row)
            row_number += 1

    def get_account_list(self):
        result = self.account_business_logic.get_account_list(self.current_user)
        if not result.success:
            Messagebox.show_error( result.message,"Error")
        else:
            self.account_tabel_body(result.data)

    def new_account(self):
        new_account_frame=self.main_view.switch_frame("new_account")
        new_account_frame.set_current_user(self.current_user)

    def search(self):
        text=self.search_entry.get()
        result=self.account_business_logic.search(self.current_user,text)
        if not result.success:
            Messagebox.show_error(result.message,"Error")

        if result.success:
            self.account_tabel_body(result.data)

    def active(self):
        account_list=self.account_treeview.selection()
        result=self.account_business_logic.active(self.current_user,account_list)
        if result.success:
            self.get_account_list()

    def deactive(self):
        account_list = self.account_treeview.selection()
        result = self.account_business_logic.deactive(self.current_user, account_list)
        if result.success:
            self.get_account_list()

    def turnover(self):
        account_id=self.account_treeview.selection()[0]
        turnover_frame=self.main_view.switch_frame("turnover")
        turnover_frame.set_current_user(self.current_user)
        turnover_frame.set_current_account(account_id)


    def update_button(self):
        account_id=self.account_treeview.selection()[0]
        update_account_frame=self.main_view.switch_frame("update_account")
        update_account_frame.set_current_user(self.current_user)
        update_account_frame.set_account_id(account_id)

    def delete(self):
        account_list=self.account_treeview.selection()
        result=self.account_business_logic.delete(self.current_user,account_list)
        if result.success:
            self.get_account_list()


    def change_button_state(self,event):
        if len(self.account_treeview.selection())>0:
            self.active_button.config(state="normal")
            self.deactivate_button.config(state="normal")
            self.delete_button.config(state="normal")

            if len(self.account_treeview.selection())==1:
                self.turnover_button.config(state="normal")
                self.update_button.config(state="normal")
            else:
                self.turnover_button.config(state="disabled")
                self.update_button.config(state="disabled")
        else:
            self.active_button.config(state="disabled")
            self.deactivate_button.config(state="disabled")
            self.delete_button.config(state="disabled")
            self.turnover_button.config(state="disabled")
            self.update_button.config(state="disabled")

    def user_management(self):
        user_management_frame=self.main_view.switch_frame("user_management")
        user_management_frame.set_current_user(self.current_user)
