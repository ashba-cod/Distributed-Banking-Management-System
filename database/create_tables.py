from pathlib import Path
from connection import connect_db

BASE_DIR = Path(__file__).resolve().parent
SCHEMA_FILE = BASE_DIR / "schema.sql"

with open(SCHEMA_FILE, "r", encoding="utf-8") as file:
    sql_script = file.read()

databases = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi"
]

for database in databases:

    connection = connect_db(database)

    if connection:
        try:
            cursor = connection.cursor()
            cursor.execute(sql_script)
            connection.commit()

            print(f"Tables created successfully in {database}")

            cursor.close()
            connection.close()

        except Exception as error:
            connection.rollback()
            print(f"Error in {database}: {error}")
            connection.close()