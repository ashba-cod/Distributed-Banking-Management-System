import subprocess
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKUP_FOLDER = PROJECT_ROOT / "backups"

BACKUP_FOLDER.mkdir(exist_ok=True)

DATABASES = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi",
    "bank_central"
]


def create_backup(database):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    backup_file = BACKUP_FOLDER / f"{database}_{timestamp}.backup"

    command = [
        r"C:\Program Files\PostgreSQL\18\bin\pg_dump.exe",
        "-U", "postgres",
        "-h", "127.0.0.1",
        "-p", "5432",
        "-F", "c",
        "-f", str(backup_file),
        database
    ]

    try:
        subprocess.run(command, check=True)
        print(f"Backup created successfully: {backup_file.name}")

    except subprocess.CalledProcessError:
        print(f"Backup failed for {database}")


if __name__ == "__main__":

    print("DATABASE BACKUP SYSTEM")
    print("---------------------")

    for database in DATABASES:
        create_backup(database)

    print("\nBackup process completed!")