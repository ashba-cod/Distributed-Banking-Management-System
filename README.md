# Distributed Banking Management System

## Project Overview
The Distributed Banking Management System is a database project developed using Python and PostgreSQL. It demonstrates distributed database concepts through multiple logical branch databases and a central database.

The system focuses on database fragmentation, customer data replication, distributed queries, transaction management, security, backup, and recovery.

## Technologies Used
- Python
- PostgreSQL 18
- psycopg2
- pgAdmin 4

## Project Features

1. **Database Connectivity:** Connects Python applications with PostgreSQL databases.
2. **Fragmentation:** Routes branch-related data to the appropriate branch database.
3. **Data Replication:** Copies customer records from branch databases to the central database on demand.
4. **Distributed Queries:** Collects and combines information from multiple databases.
5. **Transaction Management:** Performs same-branch fund transfers using database transactions and row locking.
6. **Security:** Uses password hashing and verification.
7. **Backup and Recovery:** Supports database backup and restoration.
8. **Testing:** Includes tests for connectivity, fragmentation, replication, transactions, security, and performance.

## Database Structure

The project uses four main logical databases:

- bank_faisalabad
- bank_lahore
- bank_karachi
- bank_central

These databases are hosted on one PostgreSQL server.

## Project Folder Structure

```text
Distributed-Banking-Management-System/
│
├── database/
│   ├── connection.py
│   ├── create_tables.py
│   ├── schema.sql
│   ├── backup.py
│   ├── restore.py
│   └── other database files
│
├── distributed/
│   ├── fragmentation.py
│   ├── replication.py
│   ├── synchronization.py
│   ├── distributed_queries.py
│   └── transactions.py
│
├── security/
│   ├── authentication.py
│   └── user_manager.py
│
├── tests/
│   └── Project test files
│
├── documentation/
│   └── Project report
│
├── screenshots/
│   └── Project diagrams
│
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Install Python
Install Python on your computer.

### 2. Install PostgreSQL
Install PostgreSQL and create the required databases.

### 3. Install Required Package

Run:

```bash
pip install -r requirements.txt
```

### 4. Configure Database Password

Set the PostgreSQL password as an environment variable named `DB_PASSWORD`.

For Windows PowerShell:

```powershell
$env:DB_PASSWORD = "your_postgresql_password"
```

Replace the example value with your own PostgreSQL password. Do not upload your password to GitHub.

### 5. Run the Project

Run the required Python modules from the project root directory.

Example:

```bash
py database/connection.py
```

## Testing

The project includes test files for:

- Database connectivity
- Fragmentation
- Replication
- Distributed queries
- Transactions
- Authentication
- Backup and recovery
- Performance

Tests can be executed individually from the project root directory.

## Important Note

This is an academic database project. It demonstrates distributed database concepts using multiple logical databases hosted on a single PostgreSQL server. Replication is performed on demand, and fund transfers are implemented within the same branch database.

## Documentation

The detailed project report and diagrams are available in the `documentation` and `screenshots` folders.

## Developed For

Database Management System – Semester 5  
BS Computer Science  
Government College University Faisalabad