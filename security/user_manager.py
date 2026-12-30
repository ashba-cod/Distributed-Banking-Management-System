import sys
from pathlib import Path
from getpass import getpass

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db
from security.authentication import hash_password, verify_password


def register_user(username, password, role):

    if role not in ["admin", "customer", "teller"]:
        print("Invalid role!")
        return

    salt, password_hash = hash_password(password)

    connection = connect_db("bank_central")

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO users
                (username, password_hash, salt, role)
                VALUES (%s, %s, %s, %s)
            """, (username, password_hash, salt, role))

            connection.commit()
            print("User registered successfully!")

        except Exception as error:
            connection.rollback()
            print("Registration failed:", error)

        finally:
            cursor.close()
            connection.close()


def login_user(username, password):

    connection = connect_db("bank_central")

    if connection:
        try:
            cursor = connection.cursor()

            cursor.execute("""
                SELECT password_hash, salt, role
                FROM users
                WHERE username = %s
            """, (username,))

            user = cursor.fetchone()

            if user:
                stored_hash, salt, role = user

                if verify_password(password, salt, stored_hash):
                    print("Login successful!")
                    print("Welcome:", username)
                    print("Role:", role)
                else:
                    print("Incorrect password!")
            else:
                print("User not found!")

            cursor.close()

        except Exception as error:
            print("Login error:", error)

        finally:
            connection.close()


if __name__ == "__main__":

    print("DISTRIBUTED BANKING SYSTEM")
    print("1. Register")
    print("2. Login")

    choice = input("Select option: ")

    if choice == "1":
        username = input("Enter username: ")
        password = getpass("Enter password: ")
        role = input("Enter role (admin/customer/teller): ")

        register_user(username, password, role)

    elif choice == "2":
        username = input("Enter username: ")
        password = getpass("Enter password: ")

        login_user(username, password)

    else:
        print("Invalid choice!")