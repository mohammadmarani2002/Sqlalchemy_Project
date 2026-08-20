from models import session, Student, Course

#================================

def add_student(name):
    student = Student(name=name)
    session.add(student)
    session.commit()
    print(f"✅ Student '{name}' added with ID: {student.id}")
    return student

def get_all_students():
    students = session.query(Student).all()
    if not students:
        print("📭 No students found.")
    else:
        print("\n📋 List of all students:")
        for s in students:
            print(s)

def update_student(student_id, new_name):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return
    session.delete(student)
    session.commit()
    print(f"✅ Student ID {student_id} updated to '{new_name}'.")

#================================

def add_course(title, unit, student_id):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found. Course not added.")
        return

    course = Course(title=title, unit=unit, student_id=student_id)
    session.add(course)
    session.commit()
    print(f"✅ Course '{title}' added for student '{student.name}' (ID: {course.id})")

def get_courses_by_student(student_id):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return

    print(f"\n📚 Courses for student '{student.name}':")
    for course in student.courses:
        print(f"   - {course.title} (unit: {course.unit})")

def apdate_course(course_id, new_title=None, new_unit=None):
    course = session.query(Course).filter_by(id=course_id).first()
    if not course:
        print(f"❌ Course with ID {course_id} not found.")
        return

    if new_title:
        course.title = new_title
    if new_unit is not None:
        course.unit = new_unit

    session.commit()
    print(f"✅ Course ID {course_id} updated successfully!")

def delete_course(course_id):
    course = session.query(Course).filter_by(id=course_id).first()
    if not course:
        print(f"❌ Course with ID {course_id} not found.")
        return
    session.delete(course)
    session.commit()
    print(f"✅ Course ID {course_id} deleted successfully!")


from models import session, Student, Course

# ===== توابع CRUD برای Student =====

def add_student(name):
    student = Student(name=name)
    session.add(student)
    session.commit()
    print(f"✅ Student '{name}' added with ID: {student.id}")
    return student

def get_all_students():
    students = session.query(Student).all()
    if not students:
        print("📭 No students found.")
    else:
        print("\n📋 List of all students:")
        for s in students:
            print(s)

def update_student(student_id, new_name):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return
    student.name = new_name
    session.commit()
    print(f"✅ Student ID {student_id} updated to '{new_name}'.")

def delete_student(student_id):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return
    session.delete(student)
    session.commit()
    print(f"✅ Student ID {student_id} and all their courses deleted.")

# ===== توابع CRUD برای Course =====

def add_course(title, unit, student_id):
    # بررسی وجود دانشجو
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found. Course not added.")
        return

    course = Course(title=title, unit=unit, student_id=student_id)
    session.add(course)
    session.commit()
    print(f"✅ Course '{title}' added for student '{student.name}' (ID: {course.id})")

def get_courses_by_student(student_id):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return

    print(f"\n📚 Courses for student '{student.name}':")
    for course in student.courses:
        print(f"   - {course.title} (unit: {course.unit})")

def update_course(course_id, new_title=None, new_unit=None):
    course = session.query(Course).filter_by(id=course_id).first()
    if not course:
        print(f"❌ Course with ID {course_id} not found.")
        return

    if new_title:
        course.title = new_title
    if new_unit is not None:
        course.unit = new_unit

    session.commit()
    print(f"✅ Course ID {course_id} updated successfully!")

def delete_course(course_id):
    course = session.query(Course).filter_by(id=course_id).first()
    if not course:
        print(f"❌ Course with ID {course_id} not found.")
        return

    session.delete(course)
    session.commit()
    print(f"✅ Course ID {course_id} deleted successfully!")

# ==================================
if __name__ == "__main__":
    while True:
        print("\n" + "=" * 50)
        print("🏫 STUDENT & COURSE MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Add Course for Student")
        print("6. Show Courses of a Student")
        print("7. Update Course")
        print("8. Delete Course")
        print("9. Exit")
        choice = input("Enter your choice (1-9): ")

        if choice == "1":
            name = input("Enter student name: ")
            add_student(name)

        elif choice == "2":
            get_all_students()

        elif choice == "3":
            sid = int(input("Enter student ID to update: "))
            new_name = input("Enter new name: ")
            update_student(sid, new_name)

        elif choice == "4":
            sid = int(input("Enter student ID to delete: "))
            delete_student(sid)

        elif choice == "5":
            student_id = int(input("Enter student ID: "))
            title = input("Enter course title: ")
            unit = int(input("Enter course unit: "))
            add_course(title, unit, student_id)

        elif choice == "6":
            student_id = int(input("Enter student ID: "))
            get_courses_by_student(student_id)
        elif choice == "7":
            cid = int(input("Enter course ID to update: "))
            new_title = input("Enter new title (or press Enter to skip): ")
            new_unit_input = input("Enter new unit (or press Enter to skip): ")
            new_unit = int(new_unit_input) if new_unit_input.strip() else None
            update_course(cid, new_title if new_title.strip() else None, new_unit)

        elif choice == "8":
            cid = int(input("Enter course ID to delete: "))
            delete_course(cid)

        elif choice == "9":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")