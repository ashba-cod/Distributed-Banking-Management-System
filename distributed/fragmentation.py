from database.connection import connect_db

BRANCH_DATABASES = {
    "Faisalabad": "bank_faisalabad",
    "Lahore": "bank_lahore",
    "Karachi": "bank_karachi"
}


def add_customer(name, email, phone, branch):

    if branch not in BRANCH_DATABASES:
        print("Invalid branch!")
        return

    database = BRANCH_DATABASES[branch]

    connection = connect_db(database)

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO customers
                (full_name, email, phone, branch_name)
                VALUES (%s, %s, %s, %s)
            """, (name, email, phone, branch))

            connection.commit()

            print(f"Customer added successfully to {branch} database!")

            cursor.close()
            connection.close()

        except Exception as error:
            connection.rollback()
            print("Error:", error)
            connection.close()


if __name__ == "__main__":

    add_customer(
        "Ali Ahmed",
        "ali@example.test",
        "03111111111",
        "Faisalabad"
    )

    add_customer(
        "Sara Khan",
        "sara@example.test",
        "03222222222",
        "Lahore"
    )

    add_customer(
        "Ahmed Raza",
        "ahmed@example.test",
        "03333333333",
        "Karachi"
    )