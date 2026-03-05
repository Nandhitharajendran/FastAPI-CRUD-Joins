from sqlalchemy.orm import Session
from sqlalchemy import text, true
import models


# ==============================
# CREATE FUNCTIONS
# ==============================

def create_department(db: Session, dept):
    db_dept = models.Department(**dept.dict())
    db.add(db_dept)
    db.commit()
    db.refresh(db_dept)
    return db_dept


def create_employee(db: Session, emp):
    db_emp = models.Employee(**emp.dict())
    db.add(db_emp)
    db.commit()
    db.refresh(db_emp)
    return db_emp


def create_client(db: Session, client):
    db_client = models.Client(**client.dict())
    db.add(db_client)
    db.commit()
    db.refresh(db_client)
    return db_client


def create_project(db: Session, project):
    db_project = models.Project(**project.dict())
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project


def create_review(db: Session, review):
    db_review = models.ProjectReview(**review.dict())
    db.add(db_review)
    db.commit()
    db.refresh(db_review)
    return db_review


# ==============================
# INNER JOIN
# ==============================

def inner_join_employees_departments(db: Session):

    results = db.query(
        models.Employee.employee_id,
        models.Employee.name,
        models.Department.department_name
    ).join(
        models.Department,
        models.Employee.department_id == models.Department.department_id
    ).all()

    return [dict(row._mapping) for row in results]


# ==============================
# LEFT JOIN
# ==============================

def left_join_employees_projects(db: Session):

    results = db.query(
        models.Employee.name.label("employee"),
        models.Project.project_name.label("project")
    ).outerjoin(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    ).all()

    return [dict(row._mapping) for row in results]


# ==============================
# RIGHT JOIN (SIMULATED)
# ==============================

def right_join_clients_projects(db: Session):

    results = db.query(
        models.Client.client_name.label("client"),
        models.Project.project_name.label("project")
    ).outerjoin(
        models.Project,
        models.Client.client_id == models.Project.client_id
    ).all()

    return [dict(row._mapping) for row in results]


# ==============================
# FULL JOIN (SIMULATION)
# ==============================

def full_join_employees_projects(db: Session):

    left = db.query(
        models.Employee.name.label("employee"),
        models.Project.project_name.label("project")
    ).outerjoin(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    )

    right = db.query(
        models.Employee.name.label("employee"),
        models.Project.project_name.label("project")
    ).join(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    )

    results = left.union(right).all()

    return [dict(row._mapping) for row in results]


# ==============================
# CROSS JOIN
# ==============================

def cross_join_employees_clients(db: Session):

    results = db.query(
        models.Employee.name.label("employee"),
        models.Client.client_name.label("client")
    ).select_from(
        models.Employee
    ).join(
        models.Client,
        true()
    ).all()

    return [dict(row._mapping) for row in results]


# ==============================
# ADVANCED 5 TABLE JOIN
# ==============================

def project_summary(db: Session):

    results = db.query(
        models.Employee.name.label("employee"),
        models.Department.department_name.label("department"),
        models.Project.project_name.label("project"),
        models.Client.client_name.label("client"),
        models.ProjectReview.rating,
        models.ProjectReview.feedback
    ).join(
        models.Department,
        models.Employee.department_id == models.Department.department_id
    ).outerjoin(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    ).outerjoin(
        models.Client,
        models.Project.client_id == models.Client.client_id
    ).outerjoin(
        models.ProjectReview,
        models.Project.project_id == models.ProjectReview.project_id
    ).all()

    return [dict(row._mapping) for row in results]


# ==============================
# STORE INNER JOIN
# ==============================

def store_inner_join(db: Session):

    results = db.query(
        models.Employee.name.label("employee_name"),
        models.Department.department_name.label("department_name")
    ).join(
        models.Department,
        models.Employee.department_id == models.Department.department_id
    ).all()

    for row in results:
        db.execute(
            text("""
            INSERT INTO inner_join_table (employee_name, department_name)
            VALUES (:employee_name, :department_name)
            """),
            {
                "employee_name": row.employee_name,
                "department_name": row.department_name
            }
        )

    db.commit()

    return {"message": "Inner join stored successfully"}


# ==============================
# STORE LEFT JOIN
# ==============================

def store_left_join(db: Session):

    results = db.query(
        models.Employee.name.label("employee_name"),
        models.Project.project_name.label("project_name")
    ).outerjoin(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    ).all()

    for row in results:
        db.execute(
            text("""
            INSERT INTO left_join_table (employee_name, project_name)
            VALUES (:employee_name, :project_name)
            """),
            {
                "employee_name": row.employee_name,
                "project_name": row.project_name
            }
        )

    db.commit()

    return {"message": "Left join stored successfully"}


# ==============================
# STORE RIGHT JOIN
# ==============================

def store_right_join(db: Session):

    results = db.query(
        models.Client.client_name.label("client_name"),
        models.Project.project_name.label("project_name")
    ).outerjoin(
        models.Project,
        models.Client.client_id == models.Project.client_id
    ).all()

    for row in results:
        db.execute(
            text("""
            INSERT INTO right_join_table (client_name, project_name)
            VALUES (:client_name, :project_name)
            """),
            {
                "client_name": row.client_name,
                "project_name": row.project_name
            }
        )

    db.commit()

    return {"message": "Right join stored successfully"}


# ==============================
# STORE FULL JOIN
# ==============================

def store_full_join(db: Session):

    left = db.query(
        models.Employee.name.label("employee_name"),
        models.Project.project_name.label("project_name")
    ).outerjoin(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    )

    right = db.query(
        models.Employee.name.label("employee_name"),
        models.Project.project_name.label("project_name")
    ).join(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    )

    results = left.union(right).all()

    for row in results:
        db.execute(
            text("""
            INSERT INTO full_join_table (employee_name, project_name)
            VALUES (:employee_name, :project_name)
            """),
            {
                "employee_name": row.employee_name,
                "project_name": row.project_name
            }
        )

    db.commit()

    return {"message": "Full join stored successfully"}


# ==============================
# STORE CROSS JOIN
# ==============================

def store_cross_join(db: Session):

    results = db.query(
        models.Employee.name.label("employee_name"),
        models.Client.client_name.label("client_name")
    ).select_from(
        models.Employee
    ).join(
        models.Client,
        true()
    ).all()

    for row in results:
        db.execute(
            text("""
            INSERT INTO cross_join_table (employee_name, client_name)
            VALUES (:employee_name, :client_name)
            """),
            {
                "employee_name": row.employee_name,
                "client_name": row.client_name
            }
        )

    db.commit()

    return {"message": "Cross join stored successfully"}


# ==============================
# STORE PROJECT SUMMARY
# ==============================

def store_project_summary(db: Session):

    results = db.query(
        models.Employee.name.label("employee"),
        models.Department.department_name.label("department"),
        models.Project.project_name.label("project"),
        models.Client.client_name.label("client"),
        models.ProjectReview.rating,
        models.ProjectReview.feedback
    ).join(
        models.Department,
        models.Employee.department_id == models.Department.department_id
    ).outerjoin(
        models.Project,
        models.Employee.employee_id == models.Project.employee_id
    ).outerjoin(
        models.Client,
        models.Project.client_id == models.Client.client_id
    ).outerjoin(
        models.ProjectReview,
        models.Project.project_id == models.ProjectReview.project_id
    ).all()

    for row in results:
        db.execute(
            text("""
            INSERT INTO project_summary_table
            (employee, department, project, client, rating, feedback)
            VALUES
            (:employee, :department, :project, :client, :rating, :feedback)
            """),
            dict(row._mapping)
        )

    db.commit()

    return {"message": "Project summary stored successfully"}