from pydantic import BaseModel, ConfigDict, EmailStr


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr
    job_title: str


class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    job_title: str | None = None


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    job_title: str

    model_config = ConfigDict(from_attributes=True)
