from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class EmployeeProjectCreate(BaseModel):
    employee_id: int = Field(gt=0)
    role: str = Field(min_length=2, max_length=100)


class EmployeeProjectResponse(BaseModel):
    employee_id: int
    project_id: int
    role: str
    assigned_at: datetime

    model_config = ConfigDict(from_attributes=True)
