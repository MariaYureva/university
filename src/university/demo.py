from university.core.university import University
from university.core.faculty import Faculty
from university.core.department import Department

from university.people.academic import Lecturer, ResearchAssociate
from university.people.administrative import AdministrativeEmployee, Dean

from university.education.course import Course
from university.projects.project import Project, ProjectStatus, Participation


def print_header(title):
    print("\n" + "=" * 5, title, "=" * 5)


def main():
    print_header("1. Создание структуры университета")

    university = University("ВГУ")
    faculty = Faculty("Факультет компьютерных наук")
    department = Department("ПИВИС")

    university.add_faculty(faculty)
    faculty.add_department(department)

    print("Университет:", university.name)
    print("Факультет:", faculty.name)
    print("Кафедра:", department.name)

    print_header("2. Добавление сотрудников")

    dean = Dean(1, "Крыловецкий А.А.", "dean@vsu.ru", 180000)
    lecturer = Lecturer(2, "Петров А.С.", "zag@vsu.ru", 120000)
    researcher = ResearchAssociate(3, "Иван Иванов", "ivan@vsu.ru", 140000)
    admin = AdministrativeEmployee(4, "Администратор", "admin@vsu.ru", 90000)

    for e in [dean, lecturer, researcher, admin]:
        university.add_employee(e)
        department.add_employee(e)

    print("Сотрудники кафедры:")
    for e in department.employees:
        print(f"- {e.name} ({e.get_role()})")

    print_header("3. Административный сотрудник изменяет email")

    print("До изменения:", researcher.email)
    researcher.change_email("new-ivan@vsu.ru")
    print("После изменения:", researcher.email)

    print_header("4. Удаление сотрудника с кафедры")

    department.remove_employee(admin)
    print("Сотрудники кафедры после удаления администратора:")
    for e in department.employees:
        print(f"- {e.name} ({e.get_role()})")

    print_header("5. Создание проектов с разными статусами")

    active_project = Project("Алгоритмы", ProjectStatus.ACTIVE)
    closed_project = Project("Архивный проект", ProjectStatus.CLOSED)

    department.add_project(active_project)
    university.add_project(active_project)
    university.add_project(closed_project)

    print("Проекты университета:")
    for p in university.projects:
        print(f"- {p.name} [{p.status.value}]")

    print_header("6. Участие научного работника в проектах")

    participation = Participation(researcher, active_project, 120)
    active_project.add_participant(participation)
    print(
        f'{researcher.name} успешно участвует в проекте "{active_project.name}" '
        f'({participation.hours} часов)'
    )

    print("Попытка участия в закрытом проекте:")
    try:
        closed_project.add_participant(
            Participation(researcher, closed_project, 50)
        )
    except ValueError as e:
        print("Ошибка:", e)

    print_header("7. Управление курсами преподавателя")

    c1 = Course("МИСПИС", 4)
    c2 = Course("Методы оптимизации", 3)

    lecturer.add_course(c1)
    lecturer.add_course(c2)

    print("Курсы после назначения:")
    for c in lecturer.courses:
        print(f"- {c.name} ({c.hours} ч/нед)")

    lecturer.change_course_hours("МИСПИС", 6)
    print("После изменения часов курса МИСПИС:")
    for c in lecturer.courses:
        print(f"- {c.name} ({c.hours} ч/нед)")

    lecturer.remove_course("Методы оптимизации")
    print("После отмены курса Методы оптимизации:")
    for c in lecturer.courses:
        print(f"- {c.name} ({c.hours} ч/нед)")

    print_header("8. Итоговое состояние системы")

    print("Факультетов:", len(university.faculties))
    print("Сотрудников:", len(university.employees))
    print("Проектов:", len(university.projects))
    print("Проектов на кафедре:", len(department.projects))
    print("Участников в проекте Алгоритмы:", len(active_project.participants))


if __name__ == "__main__":
    main()
