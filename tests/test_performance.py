import sys
import time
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

print("\nDATABASE PERFORMANCE EVALUATION")
print("================================")

results = []

for database in databases:

    connection = connect_db(database)

    if connection:
        try:
            cursor = connection.cursor()

            start_time = time.perf_counter()

            if database == "bank_central":
                cursor.execute(
                    "SELECT COUNT(*) FROM replicated_customers"
                )
            else:
                cursor.execute(
                    "SELECT COUNT(*) FROM customers"
                )

            record_count = cursor.fetchone()[0]

            end_time = time.perf_counter()

            execution_time = (end_time - start_time) * 1000

            results.append(
                (database, record_count, execution_time)
            )

            cursor.close()

        except Exception as error:
            print("Error:", error)

        finally:
            connection.close()

print("\nPERFORMANCE RESULTS")
print("----------------------------------------------")
print(f"{'Database':<20} {'Records':<12} {'Time (ms)':<12}")
print("----------------------------------------------")

for database, records, execution_time in results:

    print(
        f"{database:<20} "
        f"{records:<12} "
        f"{execution_time:.3f}"
    )

print("----------------------------------------------")
print("Performance evaluation completed!")