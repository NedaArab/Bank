from models.user import User
import sqlite3


def get_user_list(id):
    user_list=[]
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        data=cursor.execute(f"""
        SELECT id,
               firstname,
               lastname,
               username,
               password,
               status,
               role
        FROM   users
        WHERE  id != {id};

        """).fetchall()

        for item in data:
            user=User(*item)
            user_list.append(user)

    return user_list

def insert_user(firstname,lastname,username,password):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        cursor.execute(f"""
INSERT INTO users (
                      firstname,
                      lastname,
                      username,
                      password
                  )
                  VALUES (
                      '{firstname}',
                      '{lastname}',
                      '{username}',
                      '{password}'
                  );

""")
        connection.commit()

def check_user_pass(username,password):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        item=cursor.execute(f"""
        SELECT id,
               firstname,
               lastname,
               username,
               password,
               status,
               role
        FROM   users
        where  username is "{username}" and password is "{password}"
        
        """).fetchone()
        if item:
            user=User(*item)
        else:
            user=None
        return user



def update_user(id,new_status,new_role):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        cursor.execute(f"""
UPDATE users
SET    status = '{new_status}',
       role = '{new_role}'
WHERE  id = {id} ;

""")
        connection.commit()

def get_user_with_id(id):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor = connection.cursor()
        item = cursor.execute(f"""
        SELECT id,
               firstname,
               lastname,
               username,
               password,
               status,
               role
        FROM   users
        where  id is {id};
        """).fetchone()
        user=User(*item)

        return user



