import os
import json
from datetime import datetime

# File to store data
DATA_FILE = "university_data.json"

class Student:
    def __init__(self, name, roll_no, degree, cgpa, dob):
        self.name = name
        self.roll_no = roll_no
        self.degree = degree
        self.cgpa = cgpa
        self.dob = dob

    def to_dict(self):
        return {
            'name': self.name,
            'roll_no': self.roll_no,
            'degree': self.degree,
            'cgpa': self.cgpa,
            'dob': self.dob
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data['name'], data['roll_no'], data['degree'], data['cgpa'], data['dob'])

    def __str__(self):
        return f"Name: {self.name}, Roll No: {self.roll_no}, Degree: {self.degree}, CGPA: {self.cgpa}, DOB: {self.dob}"

class UniversityManagementSystem:
    def __init__(self):
        self.students = []
        self.load_data()

    def load_data(self):
        """Load student data from file"""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, 'r') as f:
                    data = json.load(f)
                    self.students = [Student.from_dict(student) for student in data]
            except Exception as e:
                print(f"Error loading data: {e}")
                self.students = []

    def save_data(self):
        """Save student data to file"""
        try:
            data = [student.to_dict() for student in self.students]
            with open(DATA_FILE, 'w') as f:
                json.dump(data, f, indent=4)
        except Exception as e:
            print(f"Error saving data: {e}")

    def add_student(self):
        """Add a new student"""
        print("\n=== Add New Student ===")
        name = input("Enter student name: ")
        roll_no = input("Enter roll number: ")
        degree = input("Enter degree name: ")
        cgpa = input("Enter CGPA: ")
        dob = input("Enter date of birth (YYYY-MM-DD): ")

        # Validate DOB format
        try:
            datetime.strptime(dob, '%Y-%m-%d')
        except ValueError:
            print("Invalid date format! Please use YYYY-MM-DD")
            return

        student = Student(name, roll_no, degree, cgpa, dob)
        self.students.append(student)
        self.save_data()
        print("\n✓ Student added successfully!")

    def view_all_students(self):
        """View all students"""
        print("\n=== All Students ===")
        if not self.students:
            print("No students found!")
            return

        print("-" * 80)
        print(f"{'Name':<30} {'Roll No':<15} {'Degree':<20} {'CGPA':<10} {'DOB':<12}")
        print("-" * 80)

        for student in self.students:
            print(f"{student.name:<30} {student.roll_no:<15} {student.degree:<20} "
                  f"{student.cgpa:<10} {student.dob:<12}")

    def view_student_by_roll(self):
        """View a student by roll number"""
        print("\n=== View Student by Roll Number ===")
        roll_no = input("Enter roll number to search: ").strip()

        found = False
        for student in self.students:
            if student.roll_no == roll_no:
                print("\n" + "=" * 60)
                print(student)
                print("=" * 60)
                found = True
                break

        if not found:
            print("Student with this roll number not found!")

    def update_student(self):
        """Update student information"""
        print("\n=== Update Student ===")
        roll_no = input("Enter roll number of student to update: ").strip()

        found = False
        for student in self.students:
            if student.roll_no == roll_no:
                print(f"\nCurrent details for {student.name}:")
                print(f"1. Name: {student.name}")
                print(f"2. CGPA: {student.cgpa}")
                print(f"3. Degree: {student.degree}")
                print(f"4. DOB: {student.dob}")
                print("\nEnter new values (leave blank to keep current)")

                name = input("Enter new name: ").strip()
                cgpa = input("Enter new CGPA: ").strip()
                degree = input("Enter new degree: ").strip()
                dob = input("Enter new DOB (YYYY-MM-DD): ").strip()

                if name:
                    student.name = name
                if cgpa:
                    student.cgpa = cgpa
                if degree:
                    student.degree = degree
                if dob:
                    try:
                        datetime.strptime(dob, '%Y-%m-%d')
                        student.dob = dob
                    except ValueError:
                        print("Invalid date format! Keeping current DOB.")

                self.save_data()
                print("\n✓ Student updated successfully!")
                found = True
                break

        if not found:
            print("Student with this roll number not found!")

    def delete_student(self):
        """Delete a student"""
        print("\n=== Delete Student ===")
        roll_no = input("Enter roll number to delete: ").strip()

        found = False
        for student in self.students:
            if student.roll_no == roll_no:
                print(f"\nStudent to delete:")
                print(student)
                confirm = input("\nAre you sure you want to delete this student? (yes/no): ").strip().lower()
                if confirm in ['yes', 'y']:
                    self.students.remove(student)
                    self.save_data()
                    print("\n✓ Student deleted successfully!")
                else:
                    print("Deletion cancelled.")
                found = True
                break

        if not found:
            print("Student with this roll number not found!")

    def show_menu(self):
        """Display main menu"""
        print("\n" + "=" * 50)
        print("      UNIVERSITY MANAGEMENT SYSTEM      ")
        print("=" * 50)
        print("1. Add Student")
        print("2. View All Students")
        print("3. View Student by Roll Number")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        print("=" * 50)

    def run(self):
        """Run the application"""
        while True:
            self.show_menu()
            choice = input("Enter your choice (1-6): ").strip()

            if choice == '1':
                self.add_student()
            elif choice == '2':
                self.view_all_students()
            elif choice == '3':
                self.view_student_by_roll()
            elif choice == '4':
                self.update_student()
            elif choice == '5':
                self.delete_student()
            elif choice == '6':
                print("\nThank you for using University Management System!")
                break
            else:
                print("Invalid choice! Please try again.")

if __name__ == "__main__":
    system = UniversityManagementSystem()
    system.run()