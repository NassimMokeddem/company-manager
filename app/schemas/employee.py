from pydantic import BaseModel, ConfigDict, EmailStr, Field


class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    job_title: str = Field(min_length=2, max_length=100)
    phone: str | None = Field(default=None, max_length=30)


class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    email: EmailStr | None = None
    job_title: str | None = Field(default=None, min_length=2, max_length=100)
    phone: str | None = Field(default=None, max_length=30)


class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    job_title: str
    phone: str | None

    model_config = ConfigDict(from_attributes=True)
