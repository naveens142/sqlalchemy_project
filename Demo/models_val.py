from pydantic import BaseModel, Field
from typing import Optional

class Employee(BaseModel):
    id: int = Field(..., gt=0, title = "emp id", description="employee id", example=1001)
    name: str = Field(...,title="emp name" ,description="employee name", example="Naveen")
    dept: str= Field(...,title="emp dept", description="employee department", example="Sales")
    age: int= Field(..., gt=18, description="employee age",title="emp age" ,example=28)
    phone: Optional[str]= Field(default=None, title="employee phone number")
