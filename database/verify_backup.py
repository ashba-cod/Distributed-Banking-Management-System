from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKUP_FOLDER = PROJECT_ROOT / "backups"

print("DATABASE BACKUP VERIFICATION")
print("----------------------------")

backup_files = list(BACKUP_FOLDER.glob("*.backup"))

if backup_files:
    for file in backup_files:
        size = file.stat().st_size / 1024

        print(f"File: {file.name}")
        print(f"Size: {size:.2f} KB")
        print("Status: Backup file exists")
        print("----------------------------")

    print("Backup verification completed!")

else:
    print("No backup files found!")