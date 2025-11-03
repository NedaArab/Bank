from ttkbootstrap import Frame ,Entry ,Label ,Button
from ttkbootstrap.dialogs import Messagebox
from BusinessLogicLayer.account_business_logic import AccountBusinessLogic
from BusinessLogicLayer.turnover_business_logic import TurnoverBusinessLogic

class TurnoverFrame(Frame):
    def __init__(self,window,main_view):
        super().__init__(window)

        self.main_view=main_view
        self.account_business_logic=AccountBusinessLogic()
        self.turnover_business_logic=TurnoverBusinessLogic()

        self.grid_columnconfigure(0,weight=1)

        self.user_info_label=Label(self)
        self.user_info_label.grid(row=0,column=0,padx=2,pady=0,sticky="w")

        self.label_frame=Label(self,text="Turn over frame")
        self.label_frame.grid(row=1,column=0,padx=2,pady=10)

        self.account_info_label=Label(self)
        self.account_info_label.grid(row=2,column=0,padx=10,pady=5)

        self.amount_entry=Entry(self,width=50)
        self.amount_entry.grid(row=3,column=0,padx=10,pady=5)

        self.deposit_button=Button(self,text="Deposit",bootstyle="warning",command=self.deposit)
        self.deposit_button.grid(row=4,column=0,padx=10,pady=5,sticky="w")

        self.withdraw_button = Button(self, text="Withdraw",bootstyle="warning",command=self.withdraw)
        self.withdraw_button.grid(row=4, column=0, padx=10, pady=5, sticky="e")

        self.back_button = Button(self, text="Back",bootstyle="warning", command=self.back)
        self.back_button.grid(row=5, column=0, padx=5, pady=5, sticky="ne")

    def set_current_user(self,current_user):
        self.current_user=current_user
        self.user_info_label.config(text=self.current_user.get_full_name())

    def set_current_account(self,account_id):
        self.account_id=account_id
        result=self.account_business_logic.get_account_with_id(self.current_user,account_id)
        self.account_info_label.config(text=result.data.get_information())

    def deposit(self):
        amount = self.amount_entry.get()
        result = self.turnover_business_logic.deposit(self.current_user, self.account_id, amount)
        if result.success:

            home_frame=self.main_view.switch_frame("home")
            home_frame.get_account_list()

        else:
            Messagebox.show_error( result.message,"Error")
        self.amount_entry.delete(0, "end")

    def withdraw(self):
        amount=self.amount_entry.get()
        result=self.turnover_business_logic.withdraw(self.current_user,self.account_id,amount)
        if result.success:

            home_frame=self.main_view.switch_frame("home")
            home_frame.get_account_list()

        else:
            Messagebox.show_error( result.message,"Error")
        self.amount_entry.delete(0, "end")

    def back(self):
        home_frame=self.main_view.switch_frame("home")

