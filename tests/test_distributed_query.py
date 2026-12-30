import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

databases = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi"
]

print("\nDISTRIBUTED QUERY TESTING")
print("=========================")

total_customers = 0

for database in databases:

    connection = connect_db(database)

    if connection:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT customer_id, full_name, branch_name
            FROM customers
        """)

        records = cursor.fetchall()

        print(f"\nDatabase: {database}")

        for record in records:
            print(record)

        total_customers += len(records)

        cursor.close()
        connection.close()

    else:
        print(f"FAIL: {database}")

print("\nTotal customers retrieved:", total_customers)

if total_customers > 0:
    print("PASS: Distributed query test successful!")
else:
    print("FAIL: No customer records found!")