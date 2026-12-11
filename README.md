# Student Grades

A Python project for reading and analyzing student grades from a CSV file.

## Features
- Read student grades from CSV.
- Validate input data.
- Calculate student averages.
- Find the highest and lowest grades in a subject.
- Handle invalid and duplicate student records.

## CSV Format

The CSV file must contain these columns:

`نام, ریاضی, علوم, ادبیات`

Example:

```csv
نام,ریاضی,علوم,ادبیات
رضا,16,17,18
علی,14,15,16
```

The file should be saved using UTF-8 encoding.

## Run

```bash
python student_grades.py
```

## Tests

```bash
pytest -v
```

## Tools
- Python
- pytest
- Ruff
- Git