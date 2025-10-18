from Common.Entity.user import User
import sqlite3

class UserDataAccess:
    def get_user_list(self,id):
        user_list = []
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            data = cursor.execute(f"""
            SELECT id,
                   firstname,
                   lastname,
                   username,
                   password,
                   status,
                   role_id
            FROM   users
            WHERE  id != ?;""",(id,)).fetchall()

            for item in data:
                user = User(*item)
                user_list.append(user)

        return user_list


    def insert_user(self,firstname, lastname, username, password):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
    INSERT INTO users (
                          firstname,
                          lastname,
                          username,
                          password
                      )
                      VALUES (
                                ?,
                                ?,
                                ?,
                                ?
                                
                      );""",(firstname,lastname,username,password))
            connection.commit()


    def check_user_pass(self,username, password):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            item = cursor.execute(f"""
            SELECT id,
                   firstname,
                   lastname,
                   username,
                   password,
                   status,
                   role_id
            FROM   users
            where  username is ? and password is ?
    
            """,(username,password)).fetchone()
            if item:
                user = User(*item)
                user.password=None
            else:
                user = None
            return user


    def update_role(self,id,  new_role):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
    UPDATE users
    SET    role_id = {new_role}
    WHERE  id = {id} ;
    
    """)
            connection.commit()

    def update_status(self,id ,new_status):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            cursor.execute(f"""
        UPDATE users
        SET      status = '{new_status}'
        WHERE  id = {id} ;

        """)
            connection.commit()



    def get_user_with_id(self,id):
        with sqlite3.connect("Bank_G.db") as connection:
            cursor = connection.cursor()
            item = cursor.execute(f"""
            SELECT id,
                   firstname,
                   lastname,
                   username,
                   password,
                   status,
                   role_id
            FROM   users
            where  id is ?;
            """,(id,)).fetchone()
            user = User(*item)
            user.password=None

            return user



