from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

import models, schemas, crud
from database import engine, SessionLocal

# Create database tables
models.Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI()


# ==============================
# DATABASE DEPENDENCY
# ==============================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==============================
# CREATE APIs (CRUD)
# ==============================

@app.post("/departments/")
def create_department(dept: schemas.DepartmentCreate, db: Session = Depends(get_db)):
    return crud.create_department(db, dept)


@app.post("/employees/")
def create_employee(emp: schemas.EmployeeCreate, db: Session = Depends(get_db)):
    return crud.create_employee(db, emp)


@app.post("/clients/")
def create_client(client: schemas.ClientCreate, db: Session = Depends(get_db)):
    return crud.create_client(db, client)


@app.post("/projects/")
def create_project(project: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db, project)


@app.post("/reviews/")
def create_review(review: schemas.ReviewCreate, db: Session = Depends(get_db)):
    return crud.create_review(db, review)


# ==============================
# JOIN QUERY APIs
# ==============================

@app.get("/inner-join")
def inner_join(db: Session = Depends(get_db)):
    return crud.inner_join_employees_departments(db)


@app.get("/left-join")
def left_join(db: Session = Depends(get_db)):
    return crud.left_join_employees_projects(db)


@app.get("/right-join")
def right_join(db: Session = Depends(get_db)):
    return crud.right_join_clients_projects(db)


@app.get("/full-join")
def full_join(db: Session = Depends(get_db)):
    return crud.full_join_employees_projects(db)


@app.get("/cross-join")
def cross_join(db: Session = Depends(get_db)):
    return crud.cross_join_employees_clients(db)


@app.get("/project-summary")
def summary(db: Session = Depends(get_db)):
    return crud.project_summary(db)


# ==============================
# STORE JOIN RESULT APIs
# ==============================

@app.post("/store-inner-join")
def store_inner(db: Session = Depends(get_db)):
    return crud.store_inner_join(db)


@app.post("/store-left-join")
def store_left(db: Session = Depends(get_db)):
    return crud.store_left_join(db)


@app.post("/store-right-join")
def store_right(db: Session = Depends(get_db)):
    return crud.store_right_join(db)


@app.post("/store-full-join")
def store_full(db: Session = Depends(get_db)):
    return crud.store_full_join(db)


@app.post("/store-cross-join")
def store_cross(db: Session = Depends(get_db)):
    return crud.store_cross_join(db)


@app.post("/store-project-summary")
def store_project_summary(db: Session = Depends(get_db)):
    return crud.store_project_summary(db)