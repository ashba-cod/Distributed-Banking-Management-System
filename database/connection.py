import os
import psycopg2
from psycopg2 import OperationalError

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 5432,
    "user": "postgres",
    "password": os.getenv("DB_PASSWORD"),
}

def connect_db(database_name):
    try:
        if not DB_CONFIG["password"]:
            print("Database password not found. Set DB_PASSWORD first.")
            return None

        connection = psycopg2.connect(
            dbname=database_name,
            **DB_CONFIG
        )

        print(f"Connected successfully to {database_name}")
        return connection

    except OperationalError as error:
        print(f"Database connection failed: {error}")
        return None


if __name__ == "__main__":

    databases = [
        "bank_faisalabad",
        "bank_lahore",
        "bank_karachi",
        "bank_central"
    ]

    for database in databases:
        connection = connect_db(database)

        if connection:
            connection.close()