# Student Record Management System

A Python desktop application for maintaining student records using Tkinter and SQLite.

**Student:** Harshita Agarwal  
**Course:** B.Tech  
**Institution:** Greater Noida Institute of Technology (GNIOT)  
**Lab:** Innovation & Design Thinking Lab (AID 151)

## Features
- Add, view, search, update and delete student records (CRUD)
- Unique roll-number validation
- Required-field validation and basic email/phone checks
- Local persistent storage using SQLite
- Export records to CSV

## Technology stack
- Python 3.9+
- Tkinter for the desktop graphical interface
- SQLite via Python's built-in `sqlite3` module

## Run on Windows
1. Install Python 3.9 or later. During installation, enable **Add Python to PATH**.
2. Download or clone this repository.
3. Open the project folder.
4. Double-click `run_windows.bat`, or run:

   ```bash
   python student_record_system.py
   ```

The application creates its SQLite database (`students.db`) locally when first launched.

## Run from a terminal on macOS/Linux

```bash
python3 student_record_system.py
```

Tkinter must be installed with your Python distribution. On some Linux distributions it is provided by a separate `python3-tk` package.

## Project files
- `student_record_system.py` — application source code
- `requirements.txt` — dependency note (no third-party packages required)
- `run_windows.bat` — Windows launch helper
- `Student_Record_Management_Project_Report.pdf` — project report
- `Student_Record_Management_System_Presentation.pptx` — presentation

## Demo checklist
1. Add a fictional student with a unique roll number.
2. Search by roll number, name or department.
3. Select a record and update a field.
4. Delete the test record after confirmation.
5. Export the records to CSV.

## Important note
This is an educational, single-computer prototype, not a production student information system. Use fictional data for demonstrations. Do not store sensitive real student information without institutional approval, appropriate access controls and backups.
