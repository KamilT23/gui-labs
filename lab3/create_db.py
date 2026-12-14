import sqlite3
from pathlib import Path


path = Path(__file__).resolve().parent / 'example.db'
with sqlite3.connect(path) as connection:
    connection.executescript('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            group_name TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_students_group ON students(group_name);
        INSERT OR IGNORE INTO students VALUES
            (1, 'Иванов Иван', '101'),
            (2, 'Петров Петр', '101'),
            (3, 'Сидорова Анна', '102');
        INSERT OR IGNORE INTO subjects VALUES
            (1, 'Математика'),
            (2, 'Информатика');
    ''')
