# Student Grades Management System

A simple Python project for managing and analyzing student grades using CSV files.

## Features

- Load student information from a CSV file.
- Validate student names, subject columns, and grades.
- Calculate the average grade for each student.
- Find the students with the highest and lowest grades in each subject.
- Display student grades and statistics.
- Handle invalid data with clear error messages.

## Project Structure

```text
student-grades/
├── students.csv
├── student_grades.py
├── test_student_grades.py
├── main.py
├── README.md
└── .gitignore
```

## Requirements

- Python 3.10+
- pytest
- ruff

## Installation

```bash
python -m pip install pytest ruff
```

## Run the Project

```bash
python main.py
```

## Run Tests

```bash
pytest -v
```

## Code Quality

```bash
ruff check .
ruff format .
```

## Technologies

- Python
- CSV
- pytest
- Git
- Ruff

## Author

Reza Haj 