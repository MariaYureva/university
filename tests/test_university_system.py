import pytest

from university.core.university import University
from university.core.faculty import Faculty
from university.core.department import Department

from university.people.academic import Lecturer, ResearchAssociate
from university.people.administrative import AdministrativeEmployee, Dean

from university.education.course import Course
from university.projects.project import Project, ProjectStatus, Participation

def test_university_structure():
    university = University("ВГУ")
    faculty = Faculty("ФКН")
    department = Department("ПИВИС")

    university.add_faculty(faculty)
    faculty.add_department(department)

    assert university.name == "ВГУ"
    assert len(university.faculties) == 1
    assert faculty.departments[0].name == "ПИВИС"

def test_employee_roles_and_email_change():
    dean = Dean(1, "Декан", "dean@vsu.ru", 180000)
    lecturer = Lecturer(2, "Преподаватель", "lect@vsu.ru", 120000)
    researcher = ResearchAssociate(3, "Исследователь", "res@vsu.ru", 140000)
    admin = AdministrativeEmployee(4, "Администратор", "admin@vsu.ru", 90000)

    assert dean.get_role() == "Dean"
    assert lecturer.get_role() == "Lecturer"
    assert researcher.get_role() == "Research Associate"
    assert admin.get_role() == "Administrative Employee"

    researcher.change_email("new@vsu.ru")
    assert researcher.email == "new@vsu.ru"


def test_add_and_remove_employee_from_department():
    department = Department("ПИВИС")
    employee = ResearchAssociate(1, "Иван Иванов", "ivan@vsu.ru", 140000)

    department.add_employee(employee)
    assert len(department.employees) == 1

    department.remove_employee(employee)
    assert len(department.employees) == 0

def test_course_management_by_lecturer():
    lecturer = Lecturer(1, "Преподаватель", "lect@vsu.ru", 120000)

    course1 = Course("МИСПИС", 4)
    course2 = Course("Методы оптимизации", 3)

    lecturer.add_course(course1)
    lecturer.add_course(course2)

    assert len(lecturer.courses) == 2

    result = lecturer.change_course_hours("МИСПИС", 6)
    assert result is True
    assert lecturer.courses[0].hours == 6

    lecturer.remove_course("Методы оптимизации")
    assert len(lecturer.courses) == 1
    assert lecturer.courses[0].name == "МИСПИС"

def test_participation_in_active_project():
    researcher = ResearchAssociate(1, "Иван Иванов", "ivan@vsu.ru", 140000)
    project = Project("Алгоритмы", ProjectStatus.ACTIVE)

    participation = Participation(researcher, project, 120)
    project.add_participant(participation)

    assert len(project.participants) == 1
    assert project.participants[0].employee.name == "Иван Иванов"
    assert project.participants[0].hours == 120


def test_participation_in_closed_project_raises_error():
    researcher = ResearchAssociate(1, "Иван Иванов", "ivan@vsu.ru", 140000)
    project = Project("Архивный проект", ProjectStatus.CLOSED)

    participation = Participation(researcher, project, 50)

    with pytest.raises(ValueError):
        project.add_participant(participation)

def test_full_system_scenario():
    university = University("ВГУ")
    faculty = Faculty("ФКН")
    department = Department("ПИВИС")

    university.add_faculty(faculty)
    faculty.add_department(department)

    lecturer = Lecturer(1, "Петров А.С.", "zag@vsu.ru", 120000)
    researcher = ResearchAssociate(2, "Иван Иванов", "ivan@vsu.ru", 140000)

    university.add_employee(lecturer)
    university.add_employee(researcher)
    department.add_employee(lecturer)
    department.add_employee(researcher)

    course = Course("МИСПИС", 4)
    lecturer.add_course(course)
    lecturer.change_course_hours("МИСПИС", 6)

    project = Project("Алгоритмы", ProjectStatus.ACTIVE)
    participation = Participation(researcher, project, 100)
    project.add_participant(participation)

    assert len(university.faculties) == 1
    assert len(department.employees) == 2
    assert lecturer.courses[0].hours == 6
    assert len(project.participants) == 1
