import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

branches = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi"
]

print("\nREPLICATION TESTING")
print("===================")

central = connect_db("bank_central")

if central:
    cursor = central.cursor()

    for database in branches:

        cursor.execute("""
            SELECT COUNT(*)
            FROM replicated_customers
            WHERE source_database = %s
        """, (database,))

        count = cursor.fetchone()[0]

        if count > 0:
            print(f"PASS: {database} records replicated ({count})")
        else:
            print(f"FAIL: No replicated records from {database}")

    cursor.close()
    central.close()

else:
    print("FAIL: Central database connection failed")