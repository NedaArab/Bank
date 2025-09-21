from tkinter import Tk,Button,Entry,Label,messagebox
from tkinter.ttk import Combobox
import sqlite3
from data.data_account import get_account_list, insert_account, get_account_with_id, update_account_info, delete_account, \
    search_account, update_balance_account
from data.user_data import check_user_pass, insert_user, get_user_list, get_user_with_id, update_user
from data.turnover_data import insert_turnover

#This function is for the accounts table
def accounts_form(user_id,user_role):
    window_accounts=Tk()
    window_accounts.title("Accounts")
    user_manage_id=user_id
    if user_role=="admin":#Admin access to user managment
        def user_manage_page(id):
            window_user_manage=Tk()
            window_user_manage.title("User management")

            def user_tabel_header():
                no_label = Label(window_user_manage, text="NO")
                no_label.grid(row=1, column=0, padx=(5, 1), pady=5)

                firstname_label = Label(window_user_manage, text="Firstname")
                firstname_label.grid(row=1, column=1, padx=1, pady=5)

                lastname_label = Label(window_user_manage, text="Lastname")
                lastname_label.grid(row=1, column=2, padx=1, pady=5)

                username_label = Label(window_user_manage, text="Username")
                username_label.grid(row=1, column=3, padx=1, pady=5)

                password_label = Label(window_user_manage, text="Password")
                password_label.grid(row=1, column=4, padx=(5, 1), pady=5)

                status_label = Label(window_user_manage, text="Status")
                status_label.grid(row=1, column=5, padx=1, pady=5)

                role_label = Label(window_user_manage, text="Role")
                role_label.grid(row=1, column=6, padx=1, pady=5)

            user_tabel_header()
            user_entry_list=[]
            def user_tabel_body(user_m_id):

                user_entry_list.clear()

                user_list=get_user_list(user_m_id)
                row_number=1
                for user in user_list:
                    no_entry = Entry(window_user_manage, width=5)
                    no_entry.grid(row=row_number + 1, column=0, padx=1, pady=1)
                    no_entry.insert(0, str(row_number))
                    no_entry.config(state="readonly")

                    firstname_entry = Entry(window_user_manage, width=20)
                    firstname_entry.grid(row=row_number + 1, column=1, padx=1, pady=1)
                    firstname_entry.insert(0, user.firstname)
                    firstname_entry.config(state="readonly")

                    lastname_entry = Entry(window_user_manage, width=20)
                    lastname_entry.grid(row=row_number + 1, column=2, padx=1, pady=1)
                    lastname_entry.insert(0, user.lastname)
                    lastname_entry.config(state="readonly")

                    username_entry = Entry(window_user_manage, width=20)
                    username_entry.grid(row=row_number + 1, column=3, padx=1, pady=1)
                    username_entry.insert(0, user.username)
                    username_entry.config(state="readonly")

                    password_entry = Entry(window_user_manage, width=20)
                    password_entry.grid(row=row_number + 1, column=4, padx=1, pady=1)
                    password_entry.insert(0, user.password)
                    password_entry.config(state="readonly")

                    status_entry = Entry(window_user_manage, width=10)
                    status_entry.grid(row=row_number + 1, column=5, padx=1, pady=1)
                    if user.status==1:
                        status_entry.insert(0, "Active")
                    elif user.status==0:
                        status_entry.insert(0, "Deactive")
                    status_entry.config(state="readonly")

                    role_entry = Entry(window_user_manage, width=10)
                    role_entry.grid(row=row_number + 1, column=6, padx=1, pady=1)
                    role_entry.insert(0, user.role)
                    role_entry.config(state="readonly")

                    def edit_user(user_id):
                        edit_user_form=Tk()
                        edit_user_form.title("User management")

                        user=get_user_with_id(user_id)
                        name_label=Label(edit_user_form,text="Name")
                        name_label.grid(row=0, column=0, padx=1, pady=1)

                        name_entry=Entry(edit_user_form,width=30)
                        name_entry.grid(row=0, column=1, padx=1, pady=1)
                        name_entry.insert(0,user.get_full_name())
                        name_entry.config(state="readonly")

                        username_label = Label(edit_user_form, text="Username")
                        username_label.grid(row=1, column=0, padx=1, pady=1)

                        username_entry = Entry(edit_user_form, width=30)
                        username_entry.grid(row=1, column=1, padx=1, pady=1)
                        username_entry.insert(0, user.username)
                        username_entry.config(state="readonly")

                        status_label = Label(edit_user_form, text="Status")
                        status_label.grid(row=2, column=0, padx=1, pady=1)

                        status_combobox= Combobox(edit_user_form, values=["Active","Deactive"])
                        status_combobox.grid(row=2, column=1, padx=1, pady=1)
                        if user.status==1:
                            status_combobox.insert(0,"Active")
                        elif user.status==0:
                            status_combobox.insert(0, "Deactive")
                        status_combobox.config(state="readonly")
                        user_entry_list.append(status_combobox)

                        role_label = Label(edit_user_form, text="Role")
                        role_label.grid(row=3, column=0, padx=1, pady=1)

                        role_combobox = Combobox(edit_user_form, values=["Admin", "User"])
                        role_combobox.grid(row=3, column=1, padx=1, pady=1)
                        role_combobox.insert(0,user.role)
                        role_combobox.config(state="readonly")
                        user_entry_list.append(role_combobox)

                        def submit_user(id_user):

                            status=status_combobox.get()

                            if status=="Active":
                                new_status=1

                            elif status=="Deactive":
                                new_status=0

                            role=role_combobox.get()
                            update_user(id_user,new_status,role)

                            user_tabel_body(user_m_id)
                            edit_user_form.destroy()


                        submit_button=Button(edit_user_form,text="Submit",command=lambda id_user=user.id:submit_user(id_user) )
                        submit_button.grid(row=5, column=1, padx=1, pady=1)


                    edit_button = Button(window_user_manage, text="Edit",command=lambda user_id=user.id:edit_user(user_id))
                    edit_button.grid(row=row_number + 1, column=7, padx=1, pady=1)
                    user_entry_list.append(edit_button)


                    row_number+=1
            user_tabel_body(id)
        user_manage_button=Button(window_accounts,text="User manage",command=lambda user_id=user_manage_id:user_manage_page(user_id))
        user_manage_button.grid(row=0,column=8,padx=5 ,pady=5)

    def show_account_form(account_id=None):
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
                print("other")


        submit_button=Button(account_form,text="Submit",command=submit)
        submit_button.grid(row=6, column=1, padx=5, pady=(5,10))

        account_form.mainloop()


    new_contact_button=Button(window_accounts,text="New Account",command=show_account_form)
    new_contact_button.grid(row=0,column=1,padx=5 ,pady=5)

    search_entry=Entry(window_accounts,width=30)
    search_entry.grid(row=0,column=2 ,pady=5,columnspan=2,sticky="e")

    def search():
        text = search_entry.get()
        account_list=search_account(text)
        creat_tabel_body(account_list)



    search_button=Button(window_accounts,text='search',
                         command=search)
    search_button.grid(row=0,column=4,padx=5 ,pady=5,sticky="w")


    def creat_tabel_header():
        no_label=Label(window_accounts,text="NO")
        no_label.grid(row=1,column=0,padx=(5,1) ,pady=5)

        firstname_label=Label(window_accounts,text="Firstname")
        firstname_label.grid(row=1,column=1,padx=1 ,pady=5)

        lastname_label=Label(window_accounts,text="Lastname")
        lastname_label.grid(row=1,column=2,padx=1 ,pady=5)

        national_code_label=Label(window_accounts,text="National Code")
        national_code_label.grid(row=1,column=3,padx=1 ,pady=5)

        account_number_label = Label(window_accounts, text="Account Number")
        account_number_label.grid(row=1, column=4, padx=(5, 1), pady=5)

        balence_label=Label(window_accounts,text="Balence")
        balence_label.grid(row=1,column=5,padx=1 ,pady=5)

        phone_label = Label(window_accounts, text="Phone Number")
        phone_label.grid(row=1, column=6, padx=1, pady=5)

        statuse_label = Label(window_accounts, text="Statuse")
        statuse_label.grid(row=1, column=7, padx=1, pady=5)

        opening_date_label = Label(window_accounts, text="Opening Date")
        opening_date_label.grid(row=1, column=8, padx=1, pady=5)


    creat_tabel_header()

    entry_list=[]

    account_list=get_account_list()
    def creat_tabel_body(account_list):
        for entry in entry_list:
            entry.destroy()
        entry_list.clear()

        row_number=1
        for account in account_list:
            no_entry=Entry(window_accounts,width=5)
            no_entry.grid(row=row_number+1, column=0, padx=1, pady=1)
            no_entry.insert(0,str(row_number))
            no_entry.config(state="readonly")
            entry_list.append(no_entry)

            firstname_entry=Entry(window_accounts,width=20)
            firstname_entry.grid(row=row_number+1, column=1, padx=1, pady=1)
            firstname_entry.insert(0,account.firstname)
            firstname_entry.config(state="readonly")
            entry_list.append(firstname_entry)

            lastname_entry = Entry(window_accounts, width=20)
            lastname_entry.grid(row=row_number + 1, column=2, padx=1, pady=1)
            lastname_entry.insert(0, account.lastname)
            lastname_entry.config(state="readonly")
            entry_list.append(lastname_entry)

            national_code_entry = Entry(window_accounts, width=10)
            national_code_entry.grid(row=row_number + 1, column=3, padx=1, pady=1)
            national_code_entry.insert(0, account.national_code)
            national_code_entry.config(state="readonly")
            entry_list.append(national_code_entry)

            account_number_entry = Entry(window_accounts, width=10)
            account_number_entry.grid(row=row_number + 1, column=4, padx=1, pady=1)
            account_number_entry.insert(0, account.id)
            account_number_entry.config(state="readonly")
            entry_list.append(account_number_entry)

            balance_entry = Entry(window_accounts, width=25)
            balance_entry.grid(row=row_number + 1, column=5, padx=1, pady=1)
            balance_entry.insert(0, account.balance)
            balance_entry.config(state="readonly")
            entry_list.append(balance_entry)

            phone_number_entry = Entry(window_accounts, width=11)
            phone_number_entry.grid(row=row_number + 1, column=6, padx=1, pady=1)
            phone_number_entry.insert(0, account.phone_number)
            phone_number_entry.config(state="readonly")
            entry_list.append(phone_number_entry)

            status_entry = Entry(window_accounts, width=10)
            status_entry.grid(row=row_number + 1, column=7, padx=1, pady=1)
            if account.status==1:
                status_entry.insert(0,"Active")
            else:
                status_entry.insert(0, "Deactive")
            status_entry.config(state="readonly")
            entry_list.append(status_entry)

            opening_date_entry = Entry(window_accounts, width=20)
            opening_date_entry.grid(row=row_number + 1, column=8, padx=1, pady=1)
            opening_date_entry.insert(0, account.opening_date)
            opening_date_entry.config(state="readonly")
            entry_list.append(opening_date_entry)

            def deposit_withdraw(id,balance,status):
                if status==0:
                    messagebox.showinfo(title="Error",message="Account is deactive")
                elif status==1:
                    turnover_window=Tk()
                    turnover_window.title("Turnover")

                    amount_label=Label(turnover_window,text="Amount")
                    amount_label.grid(row=0,column=1)

                    amount_entry=Entry(turnover_window,width=20)
                    amount_entry.grid(row=1,column=1)


                    def deposit():
                        try:
                            amount = float(amount_entry.get())

                            new_balance=balance+amount
                            insert_turnover(id,amount,0)
                            update_balance_account(id,new_balance)
                            turnover_window.destroy()
                            account_list = get_account_list()
                            creat_tabel_body(account_list)
                        except ValueError:
                            error_label=Label(turnover_window,text="Invalid amount",fg="red")
                            error_label.grid(row=2,column=1,padx=10,pady=10)

                            amount_entry.delete(0,"end")

                    deposit_button=Button(turnover_window,text="Deposit",command=deposit)
                    deposit_button.grid(row=3,column=0,padx=10,pady=10)

                    def withdraw():
                        try:
                            amount = float(amount_entry.get())
                            if balance<=amount:
                                messagebox.showinfo(title="Error",message="Insufficient Balance")
                            else:
                                new_balance=balance-amount
                                insert_turnover(id,0,amount)
                                update_balance_account(id,new_balance)
                                turnover_window.destroy()
                                account_list=get_account_list()
                                creat_tabel_body(account_list)
                        except ValueError:
                            error_label=Label(turnover_window,text="Invalid amount",fg="red")
                            error_label.grid(row=2,column=1,padx=10,pady=10)

                            amount_entry.delete(0,"end")


                    withdraw_button = Button(turnover_window, text="Withdraw",command=withdraw)
                    withdraw_button.grid(row=3, column=2, padx=10, pady=10)

                    turnover_window.mainloop()

            deposit_withdraw_button = Button(window_accounts, text="Deposit/Withdraw",
                                             command=lambda account_id=account.id,
                                                            account_balance=account.balance,
                                                            account_status=account.status:deposit_withdraw(account_id,account_balance,account_status))
            deposit_withdraw_button.grid(row=row_number + 1, column=9, padx=1, pady=1)
            entry_list.append(deposit_withdraw_button)

            def delete(account_id):
                delete_account(account_id)
                account_list=get_account_list()
                creat_tabel_body(account_list)

            delete_button = Button(window_accounts, text="Delete",
                                   command=lambda account_id=account.id:delete(account_id))
            delete_button.grid(row=row_number + 1, column=10, padx=1, pady=1)
            entry_list.append(delete_button)

            update_button = Button(window_accounts, text="Update",
                                   command=lambda account_id=account.id:show_account_form(account_id))
            update_button.grid(row=row_number + 1, column=11, padx=1, pady=1)
            entry_list.append(update_button)


            row_number+=1

    creat_tabel_body(account_list)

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

