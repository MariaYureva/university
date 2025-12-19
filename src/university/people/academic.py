from .employee import Employee

class Lecturer(Employee):
    def __init__(self, employee_id, name, email, salary):
        super().__init__(employee_id, name, email, salary)
        self.courses = []

    def get_role(self):
        return "Lecturer"

    def add_course(self, course):
        self.courses.append(course)

    def change_course_hours(self, course_name, new_hours):
        for course in self.courses:
            if course.name == course_name:
                course.hours = new_hours
                return True
        return False

    def remove_course(self, course_name):
        self.courses = [c for c in self.courses if c.name != course_name]


class ResearchAssociate(Employee):
    def get_role(self):
        return "Research Associate"
