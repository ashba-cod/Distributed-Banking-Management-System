import subprocess
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKUP_FOLDER = PROJECT_ROOT / "backups"

def restore_database(database, backup_file):

    backup_path = BACKUP_FOLDER / backup_file

    if not backup_path.exists():
        print("Backup file not found!")
        return

    print(f"Starting recovery for {database}...")

    command = [
        r"C:\Program Files\PostgreSQL\18\bin\pg_restore.exe",
        "-U", "postgres",
        "-h", "127.0.0.1",
        "-p", "5432",
        "--clean",
        "--if-exists",
        "-d", database,
        str(backup_path)
    ]

    try:
        subprocess.run(command, check=True)
        print("Database recovery completed successfully!")

    except subprocess.CalledProcessError:
        print("Database recovery failed!")


if __name__ == "__main__":

    print("DATABASE RECOVERY SYSTEM")
    print("------------------------")

    print("Available backup files:")

    files = list(BACKUP_FOLDER.glob("*.backup"))

    for index, file in enumerate(files, start=1):
        print(f"{index}. {file.name}")

    if files:
        print("\nRestore testing abhi perform nahi karenge.")
        print("Recovery function is ready for controlled use.")
    else:
        print("No backup files available!")