import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from database.connection import connect_db

SQL_FILE = Path(__file__).parent / "security.sql"

with open(SQL_FILE, "r", encoding="utf-8") as file:
    sql = file.read()

databases = [
    "bank_central"
]

for database in databases:
    connection = connect_db(database)

    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(sql)
            connection.commit()

            print(f"Users table created in {database}")

            cursor.close()

        except Exception as error:
            connection.rollback()
            print("Error:", error)

        finally:
            connection.close()