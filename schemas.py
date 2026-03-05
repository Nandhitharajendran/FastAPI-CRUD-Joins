from pydantic import BaseModel

class DepartmentCreate(BaseModel):
    department_name: str
    location: str


class EmployeeCreate(BaseModel):
    name: str
    salary: int
    department_id: int


class ClientCreate(BaseModel):
    client_name: str
    country: str


class ProjectCreate(BaseModel):
    project_name: str
    employee_id: int
    client_id: int
    budget: int


class ReviewCreate(BaseModel):
    project_id: int
    rating: int
    feedback: str