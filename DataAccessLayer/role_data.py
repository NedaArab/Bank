import sqlite3
from Common.Entity.role import Role

from DataAccessLayer import databasename


class RoleDataAccess:
    def get_role(self):
        role_list=[]
        with sqlite3.connect(databasename) as connection:
            cursor=connection.cursor()
            data=cursor.execute(f"""
            SELECT  id,
                    title
            FROM role;

""").fetchall()
            for item in data:
                role=Role(*item)
                role_list.append(role)
        return role_list
