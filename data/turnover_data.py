import sqlite3


def insert_turnover(account_id,deposit,withdraw):
    with sqlite3.connect("Bank_G.db") as connection:
        cursor=connection.cursor()
        cursor.execute(f"""
INSERT INTO turnover (
                         deposit,
                         withdraw,
                         account_id
                     )
VALUES (
                         {deposit},
                         {withdraw},
                         {account_id}
                     );""")
    connection.commit()