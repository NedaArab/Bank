from Common.Entity.account import Account
import sqlite3


class AccountDataAccess:
    def get_account_list(self):
        account_list = []
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            data = cursor.execute("""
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
                account = Account(*item)
                account_list.append(account)

        return account_list

    def insert_account(self, firstname, lastname, national_code, opening_date, phone):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
            INSERT INTO accounts (
                             firstname,
                             lastname,
                             national_code,
                             balance,
                             opening_date,   
                             phone_number
                         )
            VALUES (
                    ?,
                    ?,
                    ?,
                    ?,
                    ?,
                    ?
                         );
    """, (firstname, lastname, national_code, 0, opening_date, phone))
        connection.commit()

    def get_account_with_id(self, account_id):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            item = cursor.execute(f"""
            SELECT account_number,
                   firstname,
                   lastname,
                   national_code,
                   balance,
                   opening_date,
                   phone_number,
                   status
            FROM accounts
    
            WHERE account_number = ? 
           ;
    
    
    """, (account_id,)).fetchone()
            account = Account(*item)

            return account

    def update_account_info(self, account_id, new_firstname, new_lastname, new_national_code, new_phone):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
            UPDATE accounts
            SET 
               firstname =?,
               lastname = ?,
               national_code = ?,
               phone_number =?
            WHERE account_number = ? ;
            """, ( new_firstname, new_lastname, new_national_code, new_phone,account_id))
            connection.commit()

    def update_account_status(self, account_id, new_status):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
            UPDATE accounts
            SET 
            status=?            
            WHERE account_number = ? ;
            """, (new_status,account_id))
            connection.commit()

    def update_balance_account(self, account_id, balance):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
            UPDATE accounts
            SET 
               balance=?
            WHERE account_number = ? ;
            """, ( balance,account_id))
            connection.commit()

    def delete_account(self, account_id_list):
        if len(account_id_list) == 1:
            account_id = str(*account_id_list)
            with sqlite3.connect("Bank_G.db") as connection:
                cursor = connection.cursor()
                cursor.execute(f"""
                DELETE FROM accounts
                WHERE account_number = {account_id} ;
    
        """)
        else:
            with sqlite3.connect("Bank_G.db") as connection:
                cursor = connection.cursor()
                cursor.execute(f"""
                    DELETE FROM accounts
                    WHERE account_number in {account_id_list} ;
    
            """)

    def search_account(self, text):
        account_list = []
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            data = cursor.execute("""
    SELECT account_number,
           firstname,
           lastname,
           national_code,
           balance,
           opening_date,
           phone_number,
           status
    FROM accounts
    WHERE   firstname LIKE "%" || ? ||"%" OR lastname LIKE "%" || ? ||"%" OR national_code LIKE "%" || ? ||"%" OR phone_number LIKE "%" || ? ||"%" ;
    """, (text, text, text, text)).fetchall()

            for item in data:
                account = Account(*item)
                account_list.append(account)

        return account_list
