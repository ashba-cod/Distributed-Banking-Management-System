from connection import connect_db

branch_data = {
    "bank_faisalabad": ("Faisalabad Main Branch", "Faisalabad"),
    "bank_lahore": ("Lahore Main Branch", "Lahore"),
    "bank_karachi": ("Karachi Main Branch", "Karachi")
}

for database, branch in branch_data.items():

    connection = connect_db(database)

    if connection:
        try:
            cursor = connection.cursor()

            branch_name, city = branch

            cursor.execute("""
                INSERT INTO branches
                (branch_name, city, database_node)
                SELECT %s, %s, %s
                WHERE NOT EXISTS (
                    SELECT 1 FROM branches WHERE database_node = %s
                )
            """, (branch_name, city, database, database))

            cursor.execute("""
                INSERT INTO customers
                (full_name, email, phone, branch_name)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (email) DO NOTHING
            """, (
                "Test Customer",
                f"{city.lower()}@example.test",
                "03000000000",
                branch_name
            ))

            cursor.execute("""
                SELECT customer_id FROM customers
                WHERE email = %s
            """, (f"{city.lower()}@example.test",))

            customer_id = cursor.fetchone()[0]

            cursor.execute("""
                INSERT INTO accounts
                (customer_id, account_number, account_type, balance)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (account_number) DO NOTHING
            """, (
                customer_id,
                f"ACC-{city.upper()}-001",
                "Savings",
                10000.00
            ))

            connection.commit()

            print(f"Sample data inserted in {database}")

            cursor.close()
            connection.close()

        except Exception as error:
            connection.rollback()
            print("Error:", error)
            connection.close()