# Student Management System (Python)

[![CI](https://github.com/Hemanthhemu7/student-management-system/actions/workflows/ci.yml/badge.svg)](https://github.com/Hemanthhemu7/student-management-system/actions/workflows/ci.yml)

A command-line Student Management System built with Python 3 to add, view, search, update, and delete student records with JSON file persistence.

## Features

- Add new student records with duplicate-name prevention (case-insensitive)
- View all saved student records in a clean numbered list
- Search students by full or partial name (case-insensitive)
- Update existing student marks with range validation (0–100)
- Delete student records with confirmation prompt
- Persistent JSON storage resolved relative to the script path (works from any working directory)
- Safe UTF-8 file handling and exception handling

## Technologies Used

- Python 3 (standard library: `json`, `pathlib`)
- JSON file storage

## Project Structure

```text
student-management-system/
├── .github/workflows/ci.yml
├── tests/test_student_management.py
├── Student_Management.py
├── students.json
├── LICENSE
└── README.md
```

## Run Locally

```bash
git clone https://github.com/Hemanthhemu7/student-management-system.git
cd student-management-system
python Student_Management.py
```

No external packages are required — Python 3.8 or newer is sufficient.

## Run Tests

```bash
pip install pytest
python -m pytest -v
```

## Concepts Practiced

- Functions and modular program structure
- Lists and dictionaries
- Loops and conditional logic
- File handling and JSON serialization
- Input validation and exception handling

## Author

**Hemanth M** — Final-year BCA Student, University of Mysore

- GitHub: [github.com/Hemanthhemu7](https://github.com/Hemanthhemu7)
- Portfolio: [hemanthhemu7.github.io](https://hemanthhemu7.github.io)

## License

This project is licensed under the [MIT License](LICENSE).
