class Department:
    def __init__(self, name: str):
        self.name = name
        self.employees = []
        self.projects = []

    def add_employee(self, employee):
        self.employees.append(employee)

    def remove_employee(self, employee):
        self.employees.remove(employee)

    def add_project(self, project):
        self.projects.append(project)
