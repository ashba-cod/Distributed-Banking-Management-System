import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

connection = connect_db("bank_faisalabad")

print("\nTRANSACTION TESTING")
print("===================")

if connection:
    cursor = connection.cursor()

    accounts = [
        "ACC-FAISALABAD-001",
        "ACC-FAISALABAD-002"
    ]

    for account in accounts:
        cursor.execute("""
            SELECT account_number, balance
            FROM accounts
            WHERE account_number = %s
        """, (account,))

        result = cursor.fetchone()

        if result:
            print(f"PASS: Account {result[0]} | Balance: {result[1]}")
        else:
            print(f"FAIL: Account {account} not found")

    cursor.close()
    connection.close()