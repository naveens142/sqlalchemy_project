import crud,models,schemas
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from database import engine, sessionlocal, Base
from typing import List

Base.metadata.create_all(bind = engine)

app =FastAPI()

# dependency with the DB
def get_db():
    db = sessionlocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def home():
    return {'message': 'employee details'}

# create
@app.post("/employees", response_model= schemas.EmployeeOut)
def create_employee(employee: schemas.EmployeeCreate, db : Session = Depends(get_db)):
    return crud.create_employee(db, employee)

@app.get("/employees", response_model= List[schemas.EmployeeOut])
def get_employees( db : Session = Depends(get_db)):
    return crud.get_employees(db)

@app.get("/employees/{emp_id}", response_model= schemas.EmployeeOut)
def get_employee(emp_id: int , db : Session = Depends(get_db)):
    emp = crud.get_employee(db, emp_id)
    if emp is None:
        raise HTTPException(status_code=404, detail="employee not found")
    return emp

@app.put("/employees/{emp_id}", response_model=schemas.EmployeeOut)
def update_employee(emp_id: int, employee: schemas.EmployeeUpdate , db : Session = Depends(get_db)):
    emp = crud.update_employee(db, emp_id, employee)
    if emp is None:
        raise HTTPException(status_code=404, detail="employee not found")
    return emp

@app.delete("/employees/{emp_id}", response_model = dict)
def delete_employee(emp_id: int,  db : Session = Depends(get_db)):
    emp = crud.delete_employee(db,emp_id=emp_id)
    if emp is None:
        raise HTTPException(status_code=404, detail="employee not found")
    return {"message" : "Employee deleted successfully"}