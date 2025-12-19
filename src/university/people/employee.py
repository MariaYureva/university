from abc import ABC, abstractmethod

class Employee(ABC):
    def __init__(self, employee_id: int, name: str, email: str, salary: float):
        self.employee_id = employee_id
        self.name = name
        self.email = email
        self.salary = salary

    def change_email(self, new_email: str):
        self.email = new_email

    @abstractmethod
    def get_role(self) -> str:
        pass
