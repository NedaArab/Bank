from models.account import Account
import sqlite3

def get_account_list():
    account_list=[]
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        data=cursor.execute("""
        SELECT account_number,
               firstname,
               lastname,
               national_code,
               balance,
               opening_date,
               phone_number,
               status
        FROM accounts;

        """).fetchall()

        for item in data:
            account=Account(*item)
            account_list.append(account)

    return account_list

def insert_account(firstname,lastname,national_code,phone):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        cursor.execute(f"""
        INSERT INTO accounts (
                         firstname,
                         lastname,
                         national_code,
                         balance,
                         
                         phone_number
                     )
        VALUES (
                '{firstname}',
                '{lastname}',
                '{national_code}',
                {0},
                '{phone}'
                
                     );
""")
    connection.commit()


def get_account_with_id(account_id):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        item=cursor.execute(f"""
        SELECT account_number,
               firstname,
               lastname,
               national_code,
               balance,
               opening_date,
               phone_number,
               status
        FROM accounts

        WHERE account_number = {account_id} 
       ;


""").fetchone()
        account=Account(*item)

        return account




def update_account_info(account_id,new_firstname,new_lastname,new_national_code,new_phone,new_status):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor = connection.cursor()
        cursor.execute(f"""
        UPDATE accounts
        SET 
           firstname = '{new_firstname}',
           lastname = '{new_lastname}',
           national_code = '{new_national_code}',
           phone_number = '{new_phone}',
           status = {new_status}
        WHERE account_number = {account_id} ;
        """)
        connection.commit()

def update_balance_account(account_id,balance):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor = connection.cursor()
        cursor.execute(f"""
        UPDATE accounts
        SET 
           balance={balance}
        WHERE account_number = {account_id} ;
        """)
        connection.commit()


def delete_account(account_id_list):
    if len(account_id_list)==1:
        account_id_list=str(*account_id_list)
        with sqlite3.connect("Bank_G.db") as connection:
            cursor=connection.cursor()
            cursor.execute(f"""
            DELETE FROM accounts
            WHERE account_number = {account_id_list} ;
    
    """)
    else:
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
                DELETE FROM accounts
                WHERE account_number in {account_id_list} ;

        """)

def search_account(text):
    account_list=[]
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        data=cursor.execute(f"""
SELECT account_number,
       firstname,
       lastname,
       national_code,
       balance,
       opening_date,
       phone_number,
       status
FROM accounts
WHERE   firstname like "%{text}%" OR lastname like "%{text}%" OR national_code like "%{text}%" OR phone_number like "%{text}%" ;
""").fetchall()

        for item in data:
            account=Account(*item)
            account_list.append(account)

    return account_list

