# University Management System

A Python-based university management system for managing student records with CRUD operations.

## Features

- **Student Records Management**: Store and manage student information including:
  - Name
  - Roll Number
  - Degree Name
  - CGPA
  - Date of Birth (DOB)

- **Full CRUD Operations**:
  - **Create**: Add new student records
  - **Read**: View all students or search by roll number
  - **Update**: Modify existing student information
  - **Delete**: Remove student records

- **Data Persistence**: Automatically saves student data to a JSON file for long-term storage

## Prerequisites

- Python 3.6 or higher
- Git (for pushing to GitHub)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/RiddhikaR/uni_management.git
```

2. Navigate to the project directory:
```bash
cd uni_management
```

3. No additional dependencies required! Just Python.

## Usage

1. Run the application:
```bash
python university_management_system.py
```

2. Use the menu to interact with the system:
   - Press `1` to add a new student
   - Press `2` to view all students
   - Press `3` to view a student by roll number
   - Press `4` to update student information
   - Press `5` to delete a student
   - Press `6` to exit

## Data Format

Student data is stored in `university_data.json` with the following structure:

```json
[
  {
    "name": "John Doe",
    "roll_no": "CS001",
    "degree": "Computer Science",
    "cgpa": "3.8",
    "dob": "2000-05-15"
  }
]
```

## Notes

- Date of Birth must be in YYYY-MM-DD format
- Roll numbers should be unique for each student
- Data is automatically saved after each modification

## License

This project is open source and available for educational purposes.