from logging import warning

from ttkbootstrap import Frame,Label,Button,Entry,Treeview,Combobox
from ttkbootstrap.dialogs import Messagebox
from BusinessLogicLayer.user_business_logic import UserBusinessLogic
from BusinessLogicLayer.role_business_logic import RoleBusinessLogic

class UserManagementFrame(Frame):
    def __init__(self,window,main_view):
        super().__init__(window)

        self.main_view=main_view
        self.user_business_logic=UserBusinessLogic()
        self.role_business_logic=RoleBusinessLogic()

        self.grid_columnconfigure(0,weight=1)
        self.grid_rowconfigure(3,weight=1)

        self.row_list=[]
        self.role_list=[]

        self.user_name_label=Label(self,bootstyle="inverse_primary")
        self.user_name_label.grid(row=0,column=0,padx=2,pady=(0,5),sticky="ew")

        self.active_button=Button(self,text="Active",bootstyle="warning",state="disabled",command=self.active)
        self.active_button.grid(row=1,column=0,padx=(10,3),pady=5,sticky="w")

        self.deactivate_button = Button(self, text="Deactivate",bootstyle="warning",state="disabled",command=self.deactivate)
        self.deactivate_button.grid(row=1, column=0, padx=(80, 3), pady=5,sticky="w")

        self.change_role_button = Button(self, text="Change role",bootstyle="warning",state="disabled",command=self.change_role)
        self.change_role_button.grid(row=1, column=0, padx=(5,10), pady=5,sticky="e")

        self.user_tabel=Treeview(self,bootstyle="success",columns=("firstname","lastname","username","role","status"))
        self.user_tabel.grid(row=3, column=0, padx=10, pady=(5,10) ,sticky="nsew")

        self.user_tabel_header()

        self.home_button=Button(self,text="Account page",bootstyle="dark",command=self.account_page)
        self.home_button.grid(row=4,column=0, padx=5, pady=(0,5) ,sticky="e")

        self.user_tabel.bind("<<TreeviewSelect>>",self.change_role_button_state)

    def set_current_user(self,current_user):
        self.current_user=current_user
        self.user_name_label.config(text=self.current_user.get_full_name())
        self.get_user_list(self.current_user)

    def user_tabel_header(self):
        self.user_tabel.heading("#0",text="No")
        self.user_tabel.column("#0",width=50)
        self.user_tabel.heading("#1", text="Firstname")
        self.user_tabel.heading("#2", text="Lastname")
        self.user_tabel.heading("#3", text="Username")
        self.user_tabel.heading("#4", text="Role")
        self.user_tabel.heading("#5", text="Status")

    def user_tabel_body(self,user_list):
        for row in self.row_list:
            self.user_tabel.delete(row)
        self.row_list.clear()

        row_number=1
        for user in user_list:
            row=self.user_tabel.insert("","end",iid=user.id ,text=str(row_number),
                                   values=(user.firstname,user.lastname,user.username,user.show_role_title(),
                                           "Active" if user.status==1 else "Deactivate"))
            self.row_list.append(row)
            row_number+=1


    def get_user_list(self,current_user):
        result=self.user_business_logic.get_user_list(current_user)
        if not result.success:
            Messagebox.show_error(result.message,"Error")
        self.user_tabel_body(result.data)

    def active(self):
        user_list=self.user_tabel.selection()
        result=self.user_business_logic.active(self.current_user,user_list)
        if not result.success:
            Messagebox.show_error(result.message,"Error")
        else:
            self.get_user_list(self.current_user)

    def deactivate(self):
        user_list=self.user_tabel.selection()
        result=self.user_business_logic.deactivate(self.current_user,user_list)
        if not result.success:
            Messagebox.show_error(result.message,"Error")
        else:
            self.get_user_list(self.current_user)


    def change_role(self):
        self.user_id=self.user_tabel.selection()[0]
        self.change_button=Button(self,text="Change",state="disabled",command=self.submit_role)
        self.change_button.grid(row=2,column=0, padx=(5,10), pady=0 ,sticky="e")


        result=self.role_business_logic.get_role_list()

        if result.success:
            for role in self.role_list:
                self.role_list.remove(role)
            self.role_list.clear()
            for item in result.data:
                self.role_list.append(item.get_information())

            self.role_combobox=Combobox(self,values=self.role_list,state="readonly")
            self.role_combobox.grid(row=2,column=0, padx=(5,90), pady=5 ,sticky="e")
            self.role_combobox.bind("<<ComboboxSelected>>",self.change_button_state)
        else:
            Messagebox.show_error(result.message,"Error")

    def submit_role(self):
        new_role=self.role_combobox.get().split("-")[0]
        result=self.user_business_logic.change_role(self.current_user,self.user_id,new_role)
        if result.success:
            self.get_user_list(self.current_user)

        else:
            Messagebox.show_error(result.message,"Error")
        self.change_button.destroy()
        self.role_combobox.destroy()


    def account_page(self):
        home_frame=self.main_view.switch_frame("home")
        home_frame.set_current_user(self.current_user)

    def change_role_button_state(self,event):
        if len(self.user_tabel.selection())>0:
            self.active_button.config(state="normal")
            self.deactivate_button.config(state="normal")
            if len(self.user_tabel.selection())==1:
                self.change_role_button.config(state="normal")

            else:
                self.change_role_button.config(state="disabled")
                self.change_button.destroy()
                self.role_combobox.destroy()
        else:
            self.active_button.config(state="disabled")
            self.deactivate_button.config(state="disabled")
            self.change_role_button.config(state="disabled")
            if self.change_button or self.role_combobox:
                self.change_button.destroy()
                self.role_combobox.destroy()


    def change_button_state(self,event):
        if self.role_combobox.get() != "":
            self.change_button.config(state="normal")