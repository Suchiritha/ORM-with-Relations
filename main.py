from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    ForeignKey,
    Table
)

from sqlalchemy.orm import (
    declarative_base,
    relationship,
    sessionmaker
)

# =========================================
# DATABASE CONNECTION
# =========================================

engine = create_engine(
    "postgresql://postgres:$Cooby04@localhost/relations_db"
)

# =========================================
# BASE CLASS
# =========================================

Base = declarative_base()

# =========================================================
# MANY-TO-MANY ASSOCIATION TABLE
# =========================================================

student_course = Table(
    "student_course",
    Base.metadata,

    Column("student_id", ForeignKey("students.id")),
    Column("course_id", ForeignKey("courses.id"))
)

# =========================================================
# ONE-TO-ONE RELATIONSHIP
# USER ↔ PROFILE
# =========================================================

class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    # ONE USER HAS ONE PROFILE

    profile = relationship(
        "Profile",
        back_populates="user",
        uselist=False
    )


class Profile(Base):

    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True)

    bio = Column(String)

    user_id = Column(
        Integer,
        ForeignKey("users.id")
    )

    # PROFILE BELONGS TO ONE USER

    user = relationship(
        "User",
        back_populates="profile"
    )

# =========================================================
# ONE-TO-MANY RELATIONSHIP
# DEPARTMENT ↔ EMPLOYEES
# =========================================================

class Department(Base):

    __tablename__ = "departments"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    # ONE DEPARTMENT HAS MANY EMPLOYEES

    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    dept_id = Column(
        Integer,
        ForeignKey("departments.id")
    )

    # EMPLOYEE BELONGS TO ONE DEPARTMENT

    department = relationship(
        "Department",
        back_populates="employees"
    )

# =========================================================
# MANY-TO-MANY RELATIONSHIP
# STUDENTS ↔ COURSES
# =========================================================

class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True)

    name = Column(String)

    # MANY STUDENTS ↔ MANY COURSES

    courses = relationship(
        "Course",
        secondary=student_course,
        back_populates="students"
    )


class Course(Base):

    __tablename__ = "courses"

    id = Column(Integer, primary_key=True)

    course_name = Column(String)

    students = relationship(
        "Student",
        secondary=student_course,
        back_populates="courses"
    )

# =========================================================
# CREATE ALL TABLES
# =========================================================

Base.metadata.create_all(engine)

# =========================================================
# CREATE SESSION
# =========================================================

Session = sessionmaker(bind=engine)

session = Session()

# =========================================================
# INSERT DATA FOR ONE-TO-ONE
# =========================================================

user1 = User(name="Ram")

profile1 = Profile(bio="Python Developer")

# CONNECT USER AND PROFILE

user1.profile = profile1

session.add(user1)

# =========================================================
# INSERT DATA FOR ONE-TO-MANY
# =========================================================

dept1 = Department(name="IT")

emp1 = Employee(name="Sita")
emp2 = Employee(name="Rahul")

# CONNECT EMPLOYEES TO DEPARTMENT

dept1.employees.append(emp1)
dept1.employees.append(emp2)

session.add(dept1)

# =========================================================
# INSERT DATA FOR MANY-TO-MANY
# =========================================================

student1 = Student(name="Anu")

course1 = Course(course_name="Python")
course2 = Course(course_name="Java")

# CONNECT STUDENT AND COURSES

student1.courses.append(course1)
student1.courses.append(course2)

session.add(student1)

# =========================================================
# SAVE DATA
# =========================================================

session.commit()

# =========================================================
# FETCH DATA
# =========================================================

print("\n========== ONE TO ONE ==========")

users = session.query(User).all()

for user in users:

    print("User:", user.name)

    print("Profile:", user.profile.bio)

print("\n========== ONE TO MANY ==========")

departments = session.query(Department).all()

for dept in departments:

    print("Department:", dept.name)

    for emp in dept.employees:

        print("Employee:", emp.name)

print("\n========== MANY TO MANY ==========")

students = session.query(Student).all()

for student in students:

    print("Student:", student.name)

    for course in student.courses:

        print("Course:", course.course_name)