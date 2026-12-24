from pydantic import BaseModel, ConfigDict, Field


class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=1000)


class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=1000)
    status: str | None = None


class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None
    status: str

    model_config = ConfigDict(from_attributes=True)
