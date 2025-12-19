class University:
    def __init__(self, name: str):
        self.name = name
        self.faculties = []
        self.employees = []
        self.projects = []

    def add_faculty(self, faculty):
        self.faculties.append(faculty)

    def add_employee(self, employee):
        self.employees.append(employee)

    def add_project(self, project):
        self.projects.append(project)
