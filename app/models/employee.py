from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base

if TYPE_CHECKING:
    from app.models.employee_project import EmployeeProject


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False
    )
    job_title: Mapped[str] = mapped_column(String(100), nullable=False)

    employee_projects: Mapped[list["EmployeeProject"]] = relationship(
        back_populates="employee",
        cascade="all, delete-orphan"
    )
    phone: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True,
    )
