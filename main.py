from logging import disable
from tkinter import Tk,Button,Entry,Label,messagebox
from tkinter.ttk import Combobox,Treeview
import sqlite3
from data.data_account import get_account_list, insert_account, get_account_with_id, update_account_info, delete_account, \
    search_account, update_balance_account
from data.user_data import check_user_pass, insert_user, get_user_list, get_user_with_id, update_user
from data.turnover_data import insert_turnover

#This function is for the accounts table
def accounts_form(user_id,user_role):
    window_accounts=Tk()
    window_accounts.title("Accounts")

    window_accounts.grid_rowconfigure(1,weight=1)
    window_accounts.grid_columnconfigure(0,weight=1)

    user_manage_id=user_id
    if user_role=="admin":#Admin access to user managment
        def user_manage_page(id):
            window_user_manage=Tk()
            window_user_manage.title("User management")

            window_user_manage.grid_rowconfigure(1,weight=1)
            window_user_manage.grid_columnconfigure(0,weight=1)

            def edit_user(user_m_id):
                user_id = table.selection()
                edit_user_form = Tk()
                edit_user_form.title("User management")

                user = get_user_with_id(*user_id)
                name_label = Label(edit_user_form, text="Name")
                name_label.grid(row=0, column=0, padx=1, pady=1)

                name_entry = Entry(edit_user_form, width=30)
                name_entry.grid(row=0, column=1, padx=1, pady=1)
                name_entry.insert(0, user.get_full_name())
                name_entry.config(state="readonly")

                username_label = Label(edit_user_form, text="Username")
                username_label.grid(row=1, column=0, padx=1, pady=1)

                username_entry = Entry(edit_user_form, width=30)
                username_entry.grid(row=1, column=1, padx=1, pady=1)
                username_entry.insert(0, user.username)
                username_entry.config(state="readonly")

                status_label = Label(edit_user_form, text="Status")
                status_label.grid(row=2, column=0, padx=1, pady=1)

                status_combobox = Combobox(edit_user_form, values=["Active", "Deactive"])
                status_combobox.grid(row=2, column=1, padx=1, pady=1)
                if user.status == 1:
                    status_combobox.insert(0, "Active")
                elif user.status == 0:
                    status_combobox.insert(0, "Deactive")
                status_combobox.config(state="readonly")

                role_label = Label(edit_user_form, text="Role")
                role_label.grid(row=3, column=0, padx=1, pady=1)

                role_combobox = Combobox(edit_user_form, values=["Admin", "User"])
                role_combobox.grid(row=3, column=1, padx=1, pady=1)
                role_combobox.insert(0, user.role)
                role_combobox.config(state="readonly")

                def submit_user(id_user):

                    status = status_combobox.get()

                    if status == "Active":
                        new_status = 1

                    elif status == "Deactive":
                        new_status = 0

                    role = role_combobox.get()
                    update_user(id_user, new_status, role)

                    user_tabel_body(user_m_id)
                    edit_user_form.destroy()

                submit_button = Button(edit_user_form, text="Submit",
                                       command=lambda id_user=user.id: submit_user(id_user))
                submit_button.grid(row=4, column=1, padx=1, pady=1)


            edit_button = Button(window_user_manage, text="Edit", command=lambda user_m_id=id:edit_user(user_m_id), state="disabled")
            edit_button.grid(row=0, column=0, padx=1, pady=1)

            table=Treeview(window_user_manage,columns=("firstname","lastname","username","password","status","role"))
            table.grid(row=1,column=0,padx=5,pady=(0,5),sticky="nsew")

            def change_button_user_state(event):
                if len(table.selection()) > 0:
                    if len(table.selection()) == 1:
                        edit_button.config(state="normal")
                    else:
                        edit_button.config(state="disabled")
                else:
                    edit_button.config(state="disabled")

            table.bind("<<TreeviewSelect>>", change_button_user_state)

            def user_tabel_header():
                table.heading("#0",text="NO")
                table.column("#0",width=100)
                table.heading("#1", text="Firstname")
                table.heading("#2", text="Lastname")
                table.heading("#3", text="Username")
                table.heading("#4", text="Password")
                table.heading("#5", text="Status")
                table.heading("#6", text="Role")

            user_tabel_header()

            user_row_list=[]
            def user_tabel_body(user_m_id):
                for user_row in user_row_list:
                    table.delete(user_row)
                user_row_list.clear()

                user_list=get_user_list(user_m_id)
                row_number=1
                for user in user_list:
                    user_row=table.insert("","end",iid=user.id,text=str(row_number),
                                          values=(user.firstname,user.lastname,user.username,user.password,"Active" if user.status==1 else "Deactive",user.role))
                    user_row_list.append(user_row)

                    row_number += 1



            user_tabel_body(id)


        user_manage_button=Button(window_accounts,text="User manage",command=lambda user_id=user_manage_id:user_manage_page(user_id))
        user_manage_button.grid(row=0,column=0,padx=0 ,pady=5,sticky="e")

    def show_account_form():
        account_id = table.selection()
        account_id = str(*account_id)

        account_form=Tk()
        if account_id:
            account_form.title("Update account")

            status_label = Label(account_form, text="Status")
            status_label.grid(row=5, column=0, padx=5, pady=(10, 5))

            status_combobox=Combobox(account_form,values=("Active","Deactive"))
            status_combobox.grid(row=5, column=1, padx=5, pady=(10, 5))
            status_combobox.config(state="readonly")



        else:
            account_form.title("Create account")

        firstname_label=Label(account_form,text="Firstname")
        firstname_label.grid(row=0,column=0,padx=5,pady=(10,5))

        firstname_entry=Entry(account_form,width=30)
        firstname_entry.grid(row=0,column=1,padx=5,pady=(10,5))

        lastname_label = Label(account_form, text="Lastname")
        lastname_label.grid(row=1, column=0, padx=5, pady=5)

        lastname_entry = Entry(account_form, width=30)
        lastname_entry.grid(row=1, column=1, padx=5, pady=5)

        national_code_label = Label(account_form, text="National")
        national_code_label.grid(row=2, column=0, padx=5, pady=5)

        national_code_entry = Entry(account_form, width=11)
        national_code_entry.grid(row=2, column=1, padx=5, pady=5)

        phone_label = Label(account_form, text="Phone Number")
        phone_label.grid(row=3, column=0, padx=5, pady=5)

        phone_entry = Entry(account_form, width=11)
        phone_entry.grid(row=3, column=1, padx=5, pady=5)



        if account_id:
            account=get_account_with_id(account_id)
            firstname_entry.insert(0,account.firstname)
            lastname_entry.insert(0,account.lastname)
            national_code_entry.insert(0,account.national_code)
            phone_entry.insert(0,account.phone_number)

            if account.status==1:
                status_combobox.set("Active")
            else:
                status_combobox.set( "Deactive")


        def submit():
            firstname=firstname_entry.get()
            lastname=lastname_entry.get()
            try:
                national_code=int(national_code_entry.get())
                phone =int( phone_entry.get())

                if account_id:
                    status_word = status_combobox.get()
                    if status_word == "Active":
                        status = 1
                    else:
                        status = 0
                    update_account_info(account_id, firstname, lastname, national_code, phone, status)

                else:
                    insert_account(firstname, lastname, national_code, phone)

                account_form.destroy()

                account_list = get_account_list()
                creat_tabel_body(account_list)

            except ValueError:
                messagebox.showinfo(title="Error",message="Please enter the appropriate amount")
            except sqlite3.IntegrityError:
                messagebox.showinfo(title="Error", message="Duplicate national code")
            except:
                print("oooooother")


        submit_button=Button(account_form,text="Submit",command=submit)
        submit_button.grid(row=6, column=1, padx=5, pady=(5,10))

        account_form.mainloop()


    new_contact_button=Button(window_accounts,text="New Account",command=show_account_form)
    new_contact_button.grid(row=0,column=0,padx=5 ,pady=5,sticky="w")

    search_entry=Entry(window_accounts,width=30)
    search_entry.grid(row=0,column=0 ,padx=(0,150),pady=5,columnspan=2,sticky="e")

    def search():
        text = search_entry.get()
        account_list=search_account(text)
        creat_tabel_body(account_list)



    search_button=Button(window_accounts,text='search',
                         command=search)
    search_button.grid(row=0,column=0,padx=(0,100) ,pady=5,sticky="e")

    def deposit_withdraw():
        account_id=table.selection()
        account=get_account_with_id(*account_id)
        if account.status == 0:
            messagebox.showinfo(title="Error", message="Account is deactive")
        elif account.status == 1:
            turnover_window = Tk()
            turnover_window.title("Turnover")

            amount_label = Label(turnover_window, text="Amount")
            amount_label.grid(row=0, column=1)

            amount_entry = Entry(turnover_window, width=20)
            amount_entry.grid(row=1, column=1)

            def deposit():
                try:
                    amount = float(amount_entry.get())

                    new_balance = account.balance + amount
                    insert_turnover(account.id, amount, 0)
                    update_balance_account(account.id, new_balance)
                    turnover_window.destroy()
                    account_list = get_account_list()
                    creat_tabel_body(account_list)
                except ValueError:
                    error_label = Label(turnover_window, text="Invalid amount", fg="red")
                    error_label.grid(row=2, column=1, padx=10, pady=10)

                    amount_entry.delete(0, "end")

            deposit_button = Button(turnover_window, text="Deposit", command=deposit)
            deposit_button.grid(row=3, column=0, padx=10, pady=10)

            def withdraw():
                try:
                    amount = float(amount_entry.get())
                    if account.balance <= amount:
                        messagebox.showinfo(title="Error", message="Insufficient Balance")
                    else:
                        new_balance = account.balance - amount
                        insert_turnover(account.id, 0, amount)
                        update_balance_account(account.id, new_balance)
                        turnover_window.destroy()
                        account_list = get_account_list()
                        creat_tabel_body(account_list)
                except ValueError:
                    error_label = Label(turnover_window, text="Invalid amount", fg="red")
                    error_label.grid(row=2, column=1, padx=10, pady=10)

                    amount_entry.delete(0, "end")

            withdraw_button = Button(turnover_window, text="Withdraw", command=withdraw)
            withdraw_button.grid(row=3, column=2, padx=10, pady=10)

            turnover_window.mainloop()

    deposit_withdraw_button = Button(window_accounts, text="Deposit/Withdraw",command=deposit_withdraw,state="disable")
    deposit_withdraw_button.grid(row=1, column=0, padx=1, pady=1,sticky="e")

    def delete():
        account_id_list=table.selection()
        print(account_id_list)
        delete_account(account_id_list)
        account_list = get_account_list()
        creat_tabel_body(account_list)

    delete_button = Button(window_accounts, text="Delete",command=delete,state="disable")
    delete_button.grid(row=1, column=0, padx=1, pady=1,sticky="w")


    update_button = Button(window_accounts, text="Update",command=show_account_form,state="disable")
    update_button.grid(row=1, column=0, padx=1, pady=1)



    table = Treeview(window_accounts, columns=("firstname", "lastname", "national_code", "account_number", "balance", "phone", "status", "opening_date"))
    table.grid(row=2,column=0,padx=5,pady=5,sticky="nsew")

    def creat_tabel_header():
        table.heading("#0",text="NO")
        table.column("#0",width=50)
        table.heading("#1",text="Firstname")
        table.heading("#2", text="Lastname")
        table.heading("#3", text="National")
        table.heading("#4", text="Account number")
        table.heading("#5", text="Balance")
        table.heading("#6", text="Phone")
        table.heading("#7", text="Status")
        table.column("#7", width=100)
        table.heading("#8", text="Opening date")

    creat_tabel_header()

    row_list=[]

    account_list=get_account_list()
    def creat_tabel_body(account_list):
        for row in row_list:
            table.delete(row)
        row_list.clear()



        row_number=1
        for account in account_list:
            row=table.insert("","end",iid=account.id,text=str(row_number),
                         values=(account.firstname,account.lastname,account.national_code,account.id,account.balance,account.phone_number,"Active" if account.status==1 else "Deactive",account.opening_date))
            row_list.append(row)

            row_number+=1

    creat_tabel_body(account_list)

    def change_button_state(event):
        if len(table.selection())>0:
            delete_button.config(state="normal")
            if len(table.selection())==1:
                update_button.config(state="normal")
                deposit_withdraw_button.config(state="normal")
            else:
                update_button.config(state="disabled")
                deposit_withdraw_button.config(state="disabled")

        else:
            delete_button.config(state="disabled")


    table.bind("<<TreeviewSelect>>", change_button_state)

    window_accounts.mainloop()
#The first form is for login.
window_login=Tk()
window_login.title("Login")

username_label=Label(window_login,text="Username")
username_label.grid(row=0,column=0,padx=5,pady=5)

username_entry=Entry(window_login,width=30)
username_entry.grid(row=0,column=1,padx=5,pady=5)

password_label=Label(window_login,text="Password")
password_label.grid(row=1,column=0,padx=5,pady=5)

password_entry=Entry(window_login,width=30)
password_entry.grid(row=1,column=1,padx=5,pady=5)


#In this function,the entered username and password are checked.
def login():
    username=username_entry.get()
    password=password_entry.get()
    user=check_user_pass(username,password)
    if not user:

        messagebox.showinfo(title="Error",message="Invalid username or password")
    elif user.status==1:
        window_login.destroy()
        if user.role=="Admin":
            accounts_form(user.id,"admin")
        else:
            accounts_form(user.id,"user")
    else:
        messagebox.showinfo(title="Access denied",message="Your account is deactive")




login_button=Button(window_login,text="Login",command=login)
login_button.grid(row=2,column=1,padx=5,pady=5,sticky="w")

def sign_in():
    sign_in_form=Tk()
    sign_in_form.title("Sign in")

    firstname_label = Label(sign_in_form, text="Firstname")
    firstname_label.grid(row=0, column=0, padx=5, pady=(10, 5))

    firstname_entry = Entry(sign_in_form, width=30)
    firstname_entry.grid(row=0, column=1, padx=5, pady=(10, 5))

    lastname_label = Label(sign_in_form, text="Lastname")
    lastname_label.grid(row=1, column=0, padx=5, pady=5)

    lastname_entry = Entry(sign_in_form, width=30)
    lastname_entry.grid(row=1, column=1, padx=5, pady=5)

    username_label = Label(sign_in_form, text="Username")
    username_label.grid(row=2, column=0, padx=5, pady=5)

    username_entry = Entry(sign_in_form, width=11)
    username_entry.grid(row=2, column=1, padx=5, pady=5)

    pass_label = Label(sign_in_form, text="Password")
    pass_label.grid(row=3, column=0, padx=5, pady=5)

    password_entry = Entry(sign_in_form, width=11)
    password_entry.grid(row=3, column=1, padx=5, pady=5)

    def sign_in_submit():
        firstname=firstname_entry.get()
        lastname=lastname_entry.get()
        username=username_entry.get()
        password=password_entry.get()

        insert_user(firstname,lastname,username,password)
        sign_in_form.destroy()


    submit_button=Button(sign_in_form,text="Submit",command=sign_in_submit)
    submit_button.grid(row=4, column=1, padx=5, pady=5)

    sign_in_form.mainloop()


sign_in_button=Button(window_login,text="Sign in",command=sign_in)
sign_in_button.grid(row=2,column=1,padx=5,pady=5,sticky="e")


window_login.mainloop()

