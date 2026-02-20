from app.services import (
    add_student,
    get_all_students,
    delete_student,
    update_student,
    search_student
)

def is_valid_email(email):
    return "@" in email and "." in email

def is_valid_age(age):
    return 0 < age < 120


def show_menu():
    while True:
        print("\n====== Student Management System ======")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Delete Student")
        print("4. Update Student")
        print("5. Search Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        # ADD STUDENT
        if choice == "1":
            try:
                name = input("Enter name: ").strip()
                age = int(input("Enter age: "))
                course = input("Enter course: ").strip()
                email = input("Enter email: ").strip()

                if not name:
                    print("❌ Name cannot be empty")
                    continue

                if not is_valid_age(age):
                    print("❌ Age must be between 1 and 120")
                    continue

                if not is_valid_email(email):
                    print("❌ Invalid email format")
                    continue

                add_student(name, age, course, email)
                print("✅ Student added successfully!")

            except ValueError:
                print("❌ Age must be a number")

        # VIEW STUDENTS
        elif choice == "2":
            students = get_all_students()
            if not students:
                print("❌ No students found")
            else:
                print("\nID | Name | Age | Course | Email")
                print("-" * 50)
                for s in students:
                    print(f"{s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]}")

        # DELETE STUDENT
        elif choice == "3":
            try:
                student_id = int(input("Enter student ID to delete: "))
                delete_student(student_id)
                print("🗑️ Student deleted successfully!")
            except ValueError:
                print("❌ Student ID must be a number")

        # UPDATE STUDENT
        elif choice == "4":
            try:
                student_id = int(input("Enter student ID to update: "))
                name = input("Enter new name: ").strip()
                age = int(input("Enter new age: "))
                course = input("Enter new course: ").strip()
                email = input("Enter new email: ").strip()

                if not is_valid_age(age):
                    print("❌ Invalid age")
                    continue

                if not is_valid_email(email):
                    print("❌ Invalid email")
                    continue

                update_student(student_id, name, age, course, email)
                print("✏️ Student updated successfully!")

            except ValueError:
                print("❌ ID and Age must be numbers")

        # SEARCH STUDENT
        elif choice == "5":
            name = input("Enter name to search: ")
            results = search_student(name)

            if not results:
                print("❌ No matching students found")
            else:
                for s in results:
                    print(s)

        # EXIT
        elif choice == "6":
            print("👋 Exiting Student Management System")
            break

        else:
            print("⚠️ Invalid choice. Try again.")