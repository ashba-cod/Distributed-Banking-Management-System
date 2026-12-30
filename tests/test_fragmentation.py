import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

BRANCHES = {
    "Faisalabad": "bank_faisalabad",
    "Lahore": "bank_lahore",
    "Karachi": "bank_karachi"
}

print("\nFRAGMENTATION TESTING")
print("=====================")

for branch, database in BRANCHES.items():

    connection = connect_db(database)

    if connection:
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM customers WHERE branch_name = %s",
            (branch,)
        )

        count = cursor.fetchone()[0]

        print(f"PASS: {branch} database contains {count} customer(s)")

        cursor.close()
        connection.close()

    else:
        print(f"FAIL: Could not connect to {branch}")