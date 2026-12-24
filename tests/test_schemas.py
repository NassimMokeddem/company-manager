
import pytest
from pydantic import ValidationError

from app.schemas.client import ClientCreate, ClientUpdate
from app.schemas.employee import EmployeeCreate, EmployeeUpdate
from app.schemas.project import ProjectCreate, ProjectUpdate
from app.schemas.order import OrderCreate, OrderUpdate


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


def test_client_create_rejects_short_name():
    with pytest.raises(ValidationError):
        ClientCreate(
            name="A",
            email="client@example.com",
        )


def test_client_create_rejects_invalid_email():
    with pytest.raises(ValidationError):
        ClientCreate(
            name="Client Test",
            email="invalid-email",
        )


def test_client_create_rejects_long_name():
    with pytest.raises(ValidationError):
        ClientCreate(
            name="A" * 101,
            email="client@example.com",
        )


def test_client_update_rejects_short_name():
    with pytest.raises(ValidationError):
        ClientUpdate(name="A")


def test_employee_create_rejects_short_name():
    with pytest.raises(ValidationError):
        EmployeeCreate(
            name="A",
            email="employee@example.com",
            job_title="Developer",
        )


def test_employee_create_rejects_short_job_title():
    with pytest.raises(ValidationError):
        EmployeeCreate(
            name="Jean Dupont",
            email="employee@example.com",
            job_title="A",
        )


def test_employee_create_rejects_long_phone():
    with pytest.raises(ValidationError):
        EmployeeCreate(
            name="Jean Dupont",
            email="employee@example.com",
            job_title="Developer",
            phone="1" * 31,
        )


def test_employee_update_rejects_short_job_title():
    with pytest.raises(ValidationError):
        EmployeeUpdate(job_title="A")


def test_project_create_rejects_short_name():
    with pytest.raises(ValidationError):
        ProjectCreate(name="A")


def test_project_create_rejects_long_name():
    with pytest.raises(ValidationError):
        ProjectCreate(name="A" * 151)


def test_project_create_rejects_long_description():
    with pytest.raises(ValidationError):
        ProjectCreate(
            name="Company Manager",
            description="A" * 1001,
        )


def test_project_update_rejects_short_name():
    with pytest.raises(ValidationError):
        ProjectUpdate(name="A")


def test_order_create_rejects_zero_amount():
    with pytest.raises(ValidationError):
        OrderCreate(amount=0, client_id=1)


def test_order_create_rejects_negative_amount():
    with pytest.raises(ValidationError):
        OrderCreate(amount=-100, client_id=1)


def test_order_create_rejects_too_many_decimal_places():
    with pytest.raises(ValidationError):
        OrderCreate(amount="100.123", client_id=1)


def test_order_update_rejects_zero_amount():
    with pytest.raises(ValidationError):
        OrderUpdate(amount=0)