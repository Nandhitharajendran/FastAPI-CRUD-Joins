from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Department(Base):
    __tablename__ = "departments"

    department_id = Column(Integer, primary_key=True, index=True)
    department_name = Column(String)
    location = Column(String)

    employees = relationship("Employee", back_populates="department")


class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    salary = Column(Integer)
    department_id = Column(Integer, ForeignKey("departments.department_id"))

    department = relationship("Department", back_populates="employees")
    projects = relationship("Project", back_populates="employee")


class Client(Base):
    __tablename__ = "clients"

    client_id = Column(Integer, primary_key=True, index=True)
    client_name = Column(String)
    country = Column(String)

    projects = relationship("Project", back_populates="client")


class Project(Base):
    __tablename__ = "projects"

    project_id = Column(Integer, primary_key=True, index=True)
    project_name = Column(String)
    employee_id = Column(Integer, ForeignKey("employees.employee_id"))
    client_id = Column(Integer, ForeignKey("clients.client_id"))
    budget = Column(Integer)

    employee = relationship("Employee", back_populates="projects")
    client = relationship("Client", back_populates="projects")
    reviews = relationship("ProjectReview", back_populates="project")


class ProjectReview(Base):
    __tablename__ = "project_reviews"

    review_id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.project_id"))
    rating = Column(Integer)
    feedback = Column(String)

    project = relationship("Project", back_populates="reviews")