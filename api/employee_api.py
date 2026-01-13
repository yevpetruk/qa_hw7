import requests


class EmployeeApi:
    """Класс для работы с API сотрудников"""

    def __init__(self, url):
        """Инициализация с базовым URL"""
        self.url = url

    def create_employee(self, first_name, last_name, company_id, email, phone):
        """Создание нового сотрудника"""
        data = {
            "first_name": first_name,
            "last_name": last_name,
            "company_id": company_id,
            "email": email,
            "phone": phone
        }
        response = requests.post(f"{self.url}/employee/create", json=data)
        response.raise_for_status()
        return response.json()

    def get_employee(self, email):
        """Получение информации о сотруднике по email"""
        response = requests.get(f"{self.url}/employee/info?email={email}")
        response.raise_for_status()
        return response.json()

    def change_employee(self, email, **fields):
        """Изменение данных сотрудника по email"""
        response = requests.patch(f"{self.url}/employee/change?email={email}", json=fields)
        response.raise_for_status()
        return response.json()