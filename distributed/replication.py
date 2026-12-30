from database.connection import connect_db

BRANCH_DATABASES = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi"
]


def replicate_customers():

    central = connect_db("bank_central")

    if not central:
        return

    try:
        central_cursor = central.cursor()

        with open("database/replication.sql", "r", encoding="utf-8") as file:
            central_cursor.execute(file.read())

        for database in BRANCH_DATABASES:

            branch_connection = connect_db(database)

            if not branch_connection:
                continue

            branch_cursor = branch_connection.cursor()

            branch_cursor.execute("""
                SELECT customer_id, full_name, email,
                       phone, branch_name
                FROM customers
            """)

            customers = branch_cursor.fetchall()

            for customer in customers:

                central_cursor.execute("""
                    INSERT INTO replicated_customers
                    (customer_id, full_name, email,
                     phone, branch_name, source_database)
                    VALUES (%s, %s, %s, %s, %s, %s)

                    ON CONFLICT (source_database, customer_id)
                    DO UPDATE SET
                        full_name = EXCLUDED.full_name,
                        email = EXCLUDED.email,
                        phone = EXCLUDED.phone,
                        branch_name = EXCLUDED.branch_name,
                        replicated_at = CURRENT_TIMESTAMP
                """, (*customer, database))

            branch_cursor.close()
            branch_connection.close()

        central.commit()

        print("Customer replication completed successfully!")

        central_cursor.close()

    except Exception as error:
        central.rollback()
        print("Replication error:", error)

    finally:
        central.close()


if __name__ == "__main__":
    replicate_customers()