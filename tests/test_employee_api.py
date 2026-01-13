import pytest
from api.employee_api import EmployeeApi

BASE_URL = "http://5.101.50.27:8000"
api = EmployeeApi(BASE_URL)


def test_create_employee():
    """Тест создания сотрудника"""
    employee = api.create_employee(
        first_name="Алексей",
        last_name="Иванов",
        company_id=1,
        email="alexey@example.com",
        phone="+79991112233"
    )

    # Проверяем основные поля
    assert employee["first_name"] == "Алексей"
    assert employee["last_name"] == "Иванов"
    assert employee["email"] == "alexey@example.com"
    assert employee["phone"] == "+79991112233"
    assert employee["company_id"] == 1


def test_change_employee():
    """Тест изменения сотрудника"""
    # Создаем сотрудника
    employee = api.create_employee(
        first_name="Ольга",
        last_name="Смирнова",
        company_id=2,
        email="olga@example.com",
        phone="+79992223344"
    )

    # Для теста изменения используем ID=1 (предполагая, что он существует)
    # ИЛИ используем email, если API позволяет
    updated = api.change_employee(
        employee_id=1,  # или используем employee["email"] если API принимает
        first_name="Ольга",
        last_name="Петрова",
        email="olga.petrova@example.com"
    )

    # Проверяем изменения
    assert updated["first_name"] == "Ольга"
    assert updated["last_name"] == "Петрова"
    assert updated["email"] == "olga.petrova@example.com"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])