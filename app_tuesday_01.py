from sqlalchemy import create_engine, Column, String, Integer, Float
from sqlalchemy.orm import declarative_base, sessionmaker

#==============================
engine = create_engine('sqlite:///goverment.db', echo=False)
engine.connect()

Base = declarative_base()

#========================
class Employee(Base):
    __tablename__ = 'employee'

    id - Column(Integer, primary_key=True)
    name = Column(String)
    personnel_id = Column(String)
    job_title = Column(String)

#===============================
Base.metadata.create_all(engine)

#==============================
Session = sessionmaker(bind=engine)
session_lacal = Session()

#=================================
emp1 = Employee(name='Ali Akbari', personnel_id='123645', job_title='IT_Admin')
session_lacal.add(emp1)
session_lacal.commit()

#================================
emp3 = Employee(name='mohammad marani', personnel_id='123645', job_title='IT_Admin')
emp4 = Employee(name='Farnoosh jahanbakhshi', personnel_id='253621', job_title='product manager')
emp5 = Employee(name='Zahra Ahmadi', personnel_id='253621', job_title='sponser')
session_lacal.add_all([emp3, emp4, emp5])
session_lacal.commit()

#================================
emp_list = session_lacal.query(Employee).all()
for item in emp_list:
    print(item.id, item.name, item.personnel_id, item.job_title)
    print('*' * 30)

#================================
emp_temp = session_lacal.query(Employee).filter_by(id=1).all()
print(emp_temp[0].id, emp_temp[0].name, emp_temp[0].job_title)

#================================
emp_temp = session_lacal.query(Employee).filter(Employee.id > 2).all()
print(emp_temp)

#================================
emp_list = session_lacal.query(Employee).filter(Employee.name.like('%0%')).all()
for item in emp_list:
    print(item.name)

#================================
emp_temp = session_lacal.query(Employee).filter_by(id=1).first()
emp_temp.job_title = 'Product CEO'
session_lacal.commit()

#================================
emp_temp = session_lacal.query(Employee).filter_by(id=1).first()
if emp_temp:
    session_lacal.delete(emp_temp)
    session_lacal.commit()