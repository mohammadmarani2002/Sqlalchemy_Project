from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker

#=================================
engine = create_engine('sqlite:///students.db', echo=False)
engine.connect()

Base = declarative_base()

#=================================
class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    score = Column(Float)

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}', score={self.score})>"

#=================================
Base.metadata.create_all(engine)

#=================================
Session = sessionmaker(bind=engine)
session = Session()

#=================================
def add_student(name, score):
    new_student = Student(name=name, score=score)
    session.add(new_student)
    session.commit()
    print(f"✅ Student '{name}' added with ID: {new_student.id}")

#=================================
def get_all_students():
    students = session.query(Student).all()
    if not students:
        print("📭 No students found.")
    else:
        print("\n📋 List of all students:")
        for s in students:
            print(s)

#=================================
def update_student(student_id, new_name=None, new_score=None):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return

    if new_name:
        student.name = new_name
    if new_score is not None:
        student.score = new_score

    session.commit()
    print(f"✅ Student ID {student_id} updated successfully!")


#=================================
def delete_student(student_id):
    student = session.query(Student).filter_by(id=student_id).first()
    if not student:
        print(f"❌ Student with ID {student_id} not found.")
        return

    session.delete(student)
    session.commit()
    print(f"✅ Student ID {student_id} deleted successfully!")

#=================================
if __name__ == "__main__":
    while True:
        print("\n" + "=" * 40)
        print("📘 STUDENT MANAGEMENT SYSTEM")
        print("1. Add Student")
        print("2. Show All Students")
        print("3. Update student")
        print("4. Delete Student")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            name = input("Enter student name: ")
            score = float(input("Enter student score: "))
            add_student(name, score)

        elif choice == "2":
            get_all_students()

        elif choice == "3":
            sid = int(input("Enter student ID to update: "))
            new_name = input("Enter new name (or press Enter to skip): ")
            new_score_input = input("Enter new score (or press Enter to skip): ")
            new_score = float(new_score_input) if new_score_input.strip() else None
            update_student(sid, new_name if new_name.strip() else None, new_score)

        elif choice == "4":
            sid = int(input("Enter student ID to delete: "))
            delete_student(sid)

        elif choice == "5":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice. Please try again.")            