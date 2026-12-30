from database.connection import connect_db

DATABASES = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi"
]


def get_all_customers():

    all_customers = []

    for database in DATABASES:

        connection = connect_db(database)

        if connection:

            try:
                cursor = connection.cursor()

                cursor.execute("""
                    SELECT customer_id, full_name,
                           email, branch_name
                    FROM customers
                """)

                customers = cursor.fetchall()

                for customer in customers:

                    all_customers.append({
                        "customer_id": customer[0],
                        "name": customer[1],
                        "email": customer[2],
                        "branch": customer[3],
                        "database": database
                    })

                cursor.close()
                connection.close()

            except Exception as error:
                print(f"Error in {database}: {error}")
                connection.close()

    return all_customers


if __name__ == "__main__":

    customers = get_all_customers()

    print("\n========== DISTRIBUTED CUSTOMER REPORT ==========\n")

    for customer in customers:

        print("Customer ID:", customer["customer_id"])
        print("Name:", customer["name"])
        print("Email:", customer["email"])
        print("Branch:", customer["branch"])
        print("Database:", customer["database"])
        print("------------------------------------------")

    print("\nTotal Customers:", len(customers))