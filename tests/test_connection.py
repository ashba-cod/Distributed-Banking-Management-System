import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

databases = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi",
    "bank_central"
]

print("\nDATABASE CONNECTION TESTING")
print("============================")

passed = 0
failed = 0

for database in databases:

    connection = connect_db(database)

    if connection:
        print(f"PASS: {database}")
        passed += 1
        connection.close()

    else:
        print(f"FAIL: {database}")
        failed += 1

print("\nTEST SUMMARY")
print("============================")
print("Passed:", passed)
print("Failed:", failed)
print("Total:", len(databases))