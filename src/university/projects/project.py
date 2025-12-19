from enum import Enum

class ProjectStatus(Enum):
    PLANNED = "planned"
    ACTIVE = "active"
    CLOSED = "closed"


class Project:
    def __init__(self, name: str, status: ProjectStatus):
        self.name = name
        self.status = status
        self.participants = []

    def add_participant(self, participation):
        if self.status != ProjectStatus.ACTIVE:
            raise ValueError("Проект не активен")
        self.participants.append(participation)


class Participation:
    def __init__(self, employee, project, hours: int):
        self.employee = employee
        self.project = project
        self.hours = hours
