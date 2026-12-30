import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

connection = connect_db("bank_central")

print("\nAUTHENTICATION TESTING")
print("======================")

if connection:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT username, password_hash, salt, role
        FROM users
        WHERE username = %s
    """, ("admin",))

    user = cursor.fetchone()

    if user:
        username, password_hash, salt, role = user

        print("PASS: Admin user found")

        if password_hash and salt:
            print("PASS: Password hash and salt stored")

        if role == "admin":
            print("PASS: Admin role verified")
        else:
            print("FAIL: Incorrect role")

    else:
        print("FAIL: Admin user not found")

    cursor.close()
    connection.close()

else:
    print("FAIL: Central database connection failed")