from database.connection import connect_db


def transfer_money(source_database, source_account,
                   destination_database, destination_account,
                   amount):

    if amount <= 0:
        print("Invalid transfer amount!")
        return

    if source_database == destination_database:

        connection = connect_db(source_database)

        if not connection:
            return

        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT balance FROM accounts
                WHERE account_number = %s
                FOR UPDATE
            """, (source_account,))

            source = cursor.fetchone()

            cursor.execute("""
                SELECT balance FROM accounts
                WHERE account_number = %s
                FOR UPDATE
            """, (destination_account,))

            destination = cursor.fetchone()

            if not source or not destination:
                raise ValueError("Account not found!")

            if source[0] < amount:
                raise ValueError("Insufficient balance!")

            cursor.execute("""
                UPDATE accounts
                SET balance = balance - %s
                WHERE account_number = %s
            """, (amount, source_account))

            cursor.execute("""
                UPDATE accounts
                SET balance = balance + %s
                WHERE account_number = %s
            """, (amount, destination_account))

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, description)
                SELECT account_id, 'Transfer', %s, %s
                FROM accounts
                WHERE account_number = %s
            """, (amount, "Money transferred out", source_account))

            cursor.execute("""
                INSERT INTO transactions
                (account_id, transaction_type, amount, description)
                SELECT account_id, 'Transfer', %s, %s
                FROM accounts
                WHERE account_number = %s
            """, (amount, "Money received", destination_account))

            connection.commit()
            print("Transaction completed successfully!")

        except Exception as error:
            connection.rollback()
            print("Transaction failed:", error)

        finally:
            connection.close()

        return

    print("Cross-branch transfer requires distributed transaction coordination.")
    print("Use a two-phase commit coordinator before transferring money.")


if __name__ == "__main__":

    transfer_money(
        "bank_faisalabad",
        "ACC-FAISALABAD-001",
        "bank_faisalabad",
        "ACC-FAISALABAD-002",
        1000
    )