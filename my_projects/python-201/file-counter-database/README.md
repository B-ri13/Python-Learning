# File Counter Database

A Python project that tracks file statistics and stores
historical data in a MySQL database using SQLAlchemy.

## Features

- Counts files by extension.
- Records file counts and timestamps.
- Stores historical data in MySQL.
- Calculates total files counted.
- Identifies the busiest day and most common file types.
- Automatically refreshes database analysis results.

## Technologies

- Python
- MySQL
- SQLAlchemy
- PyMySQL
- pathlib
- datetime

## Setup

Install the required packages:

```bash
pip install sqlalchemy pymysql
```

Configure the MySQL connection settings and execute
setup.sql in the python_learning database.

## Usage

Collect file statistics:

```bash
python3 file_counter_database.py
```

Analyze collected statistics:

```bash
python3 analyze_files.py
```

The program securely prompts for the database password.

## About

Created as part of the CodingNomads Python 201 course.