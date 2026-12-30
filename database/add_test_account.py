from connection import connect_db

connection = connect_db("bank_faisalabad")

if connection:
    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT customer_id
            FROM customers
            WHERE email = 'faisalabad@example.test'
        """)

        customer = cursor.fetchone()

        if customer:
            cursor.execute("""
                INSERT INTO accounts
                (customer_id, account_number, account_type, balance)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (account_number) DO NOTHING
            """, (customer[0], "ACC-FAISALABAD-002", "Savings", 5000))

            connection.commit()
            print("Second test account created successfully!")

        else:
            print("Customer not found!")

        cursor.close()

    except Exception as error:
        connection.rollback()
        print("Error:", error)

    finally:
        connection.close()