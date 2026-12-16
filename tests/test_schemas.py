
import pytest
from pydantic import ValidationError

from app.schemas.client import ClientCreate
from app.schemas.employee import EmployeeCreate
from app.schemas.project import ProjectCreate
from app.schemas.order import OrderCreate


def test_client_valid():
    client = ClientCreate(
        name="Toto",
        email="toto@gmail.com"
    )

    assert client.name == "Toto"
    assert client.email == "toto@gmail.com"


def test_client_invalid_email():
    with pytest.raises(ValidationError):
        ClientCreate(
            name="Toto",
            email="email_invalide"
        )


def test_employee_valid():
    employee = EmployeeCreate(
        name="Titi",
        email="titi@gmail.com",
        job_title="Développeur Python"
    )

    assert employee.job_title == "Développeur Python"


def test_project_invalid_name():
    with pytest.raises(ValidationError):
        ProjectCreate(name="A")


def test_order_invalid_amount():
    with pytest.raises(ValidationError):
        OrderCreate(
            amount=-100,
            client_id=1
        )


def test_order_invalid_client_id():
    with pytest.raises(ValidationError):
        OrderCreate(
            amount=100,
            client_id=0
        )
