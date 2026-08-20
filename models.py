from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship


#================================
engine = create_engine('sqlite:///university.db', echo=False)
engine.connect()


Base = declarative_base()


#================================
class Student(Base):
    __tablename__ = 'students'

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)


    courses = relationship('Course', back_populates='student', cascade='all, delete-orphan')

    def __repr__(self):
        return f"<Student(id={self.id}, name='{self.name}')>"


#================================
class Course(Base):
    __tablename__ = 'courses'

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    unit = Column(Integer)


    student_id = Column(Integer, ForeignKey('students.id', ondelete='CASCADE'))


    student = relationship('Student', back_populates='courses')

    def __repr__(self):
        return f"<Course(id={self.id}, title='{self.title}', unit={self.unit}, student_id={self.student_id})>"
    

#================================
Base.metadata.create_all(engine)

#================================
Session = sessionmaker(bind=engine)
session = Session()
