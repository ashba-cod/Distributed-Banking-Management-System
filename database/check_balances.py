from connection import connect_db

connection = connect_db("bank_faisalabad")

if connection:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT account_number, balance
        FROM accounts
        ORDER BY account_number
    """)

    for account in cursor.fetchall():
        print("Account:", account[0])
        print("Balance: Rs.", account[1])
        print("----------------------")

    cursor.close()
    connection.close()