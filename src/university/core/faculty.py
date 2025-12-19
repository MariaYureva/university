class Faculty:
    def __init__(self, name: str):
        self.name = name
        self.departments = []

    def add_department(self, department):
        self.departments.append(department)

    def remove_department(self, department):
        self.departments.remove(department)
