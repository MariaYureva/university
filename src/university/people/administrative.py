from .employee import Employee

class AdministrativeEmployee(Employee):
    def get_role(self) -> str:
        return "Administrative Employee"

class Dean(AdministrativeEmployee):
    def get_role(self) -> str:
        return "Dean"
