import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKUP_FOLDER = PROJECT_ROOT / "backups"

print("\nBACKUP TESTING")
print("======================")

databases = [
    "bank_faisalabad",
    "bank_lahore",
    "bank_karachi",
    "bank_central"
]

passed = 0

for database in databases:

    files = list(BACKUP_FOLDER.glob(f"{database}_*.backup"))

    valid_files = [
        file for file in files
        if file.is_file() and file.stat().st_size > 0
    ]

    if valid_files:
        print(f"PASS: {database} backup exists")
        passed += 1
    else:
        print(f"FAIL: {database} backup missing or empty")

print("\nBACKUP TEST SUMMARY")
print("Passed:", passed)
print("Total:", len(databases))