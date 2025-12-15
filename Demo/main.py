from fastapi import FastAPI, HTTPException
from Demo.models_val import Employee
from typing import List

app = FastAPI()

employee_DB: List[Employee] = []

@app.get("/")
def index():
    return {"message","This is employee information."}


@app.get("/employee", response_model= List[Employee])
def get_employees():
    return employee_DB

@app.get("/employee/{emp_id}", response_model= Employee)
def get_employee(emp_id: int):
    # return (next(emp for emp in employee_DB if emp["id"] == emp_id),None)
    for index, emp in enumerate(employee_DB):
        if emp.id == emp_id:
            return employee_DB[index]
        raise HTTPException(status_code= 404, detail="EMployee not found")

@app.post("/add_employee", response_model = List[Employee])
def add_employee(new_emp : Employee):
        if any(emp.id == new_emp.id for emp in employee_DB):
            raise HTTPException(status_code=400, detail="employee already exist")
        employee_DB.append(new_emp)
        return employee_DB

@app.put("/update_employee/{emp_id}", response_model=Employee)
def update_employee(emp_id: int, updated_emp: Employee) -> Employee:
    for index, emp in enumerate(employee_DB):
        if emp.id == emp_id:
            employee_DB[index] = updated_emp
            return updated_emp
       
    raise HTTPException(status_code=404, detail="Employee not found")

@app.delete("/delete_employee/{emp_id}")
def delete_employee(emp_id: int):
    for index, emp in enumerate(employee_DB):
        if emp.id == emp_id:
            del employee_DB[index]
            return {'message', 'employee deleted successfully'}
        
    raise HTTPException(status_code=404, detail="Employee not found")

