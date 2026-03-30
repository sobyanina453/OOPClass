class Mentor:
    def __init__(self, name, surname):
        self.name = name
        self.surname = surname
        self.courses_attached = []

class Lecturer(Mentor):
    def __init__(self, name, surname):
        super().__init__(name, surname)
        self.grades = {}

    def _get_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за лекции: {self._get_avg_grade():.1f}")

    def __lt__(self, other):
        if not isinstance(other, Lecturer):
            return "Ошибка: сравнение только между лекторами"
        return self._get_avg_grade() < other._get_avg_grade()

class Reviewer(Mentor):
    def rate_hw(self, student, course, grade):
        if isinstance(student, Student) and course in self.courses_attached and course in student.courses_in_progress:
            if course in student.grades:
                student.grades[course] += [grade]
            else:
                student.grades[course] = [grade]
        else:
            return 'Ошибка'

    def __str__(self):
        return f"Имя: {self.name}\nФамилия: {self.surname}"

class Student:
    def __init__(self, name, surname, gender):
        self.name = name
        self.surname = surname
        self.gender = gender
        self.finished_courses = []
        self.courses_in_progress = []
        self.grades = {}

    def rate_lecture(self, lecturer, course, grade):
        if (isinstance(lecturer, Lecturer) and course in self.courses_in_progress
                and course in lecturer.courses_attached and 1 <= grade <= 10):
            if course in lecturer.grades:
                lecturer.grades[course] += [grade]
            else:
                lecturer.grades[course] = [grade]
        else:
            return 'Ошибка'

    def _get_avg_grade(self):
        if not self.grades:
            return 0
        all_grades = [grade for grades in self.grades.values() for grade in grades]
        return sum(all_grades) / len(all_grades)

    def __str__(self):
        return (f"Имя: {self.name}\n"
                f"Фамилия: {self.surname}\n"
                f"Средняя оценка за домашние задания: {self._get_avg_grade():.1f}\n"
                f"Курсы в процессе изучения: {', '.join(self.courses_in_progress)}\n"
                f"Завершенные курсы: {', '.join(self.finished_courses)}")

    def __lt__(self, other):
        if not isinstance(other, Student):
            return "Ошибка: сравнение только между студентами"
        return self._get_avg_grade() < other._get_avg_grade()

# --- Функции для подсчета средних оценок ---

def get_avg_hw_grade(student_list, course):
    all_grades = []
    for student in student_list:
        if course in student.grades:
            all_grades.extend(student.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0

def get_avg_lect_grade(lecturer_list, course):
    all_grades = []
    for lecturer in lecturer_list:
        if course in lecturer.grades:
            all_grades.extend(lecturer.grades[course])
    return sum(all_grades) / len(all_grades) if all_grades else 0

# --- Создание экземпляров и вызов методов ---

# Лекторы
lect1 = Lecturer('Some', 'Buddy')
lect1.courses_attached += ['Python']
lect2 = Lecturer('Petr', 'Petrov')
lect2.courses_attached += ['Python', 'Git']

# Эксперты
rev1 = Reviewer('Somme', 'Buddy')
rev1.courses_attached += ['Python']
rev2 = Reviewer('Anna', 'Pavlova')
rev2.courses_attached += ['Git']

# Студенты
stud1 = Student('Ruoy', 'Eman', 'M')
stud1.courses_in_progress += ['Python', 'Git']
stud1.finished_courses += ['Введение в программирование']

stud2 = Student('Olga', 'Alekseeva', 'F')
stud2.courses_in_progress += ['Python']

# Оценки студентам
rev1.rate_hw(stud1, 'Python', 10)
rev1.rate_hw(stud2, 'Python', 8)
rev2.rate_hw(stud1, 'Git', 9)

# Оценки лекторам
stud1.rate_lecture(lect1, 'Python', 9)
stud1.rate_lecture(lect2, 'Git', 10)
stud2.rate_lecture(lect1, 'Python', 7)

# Проверка вывода
print(rev1, "\n")
print(lect1, "\n")
print(stud1, "\n")

# Проверка сравнения
print(f"Студент 1 > Студент 2: {stud1 > stud2}")
print(f"Лектор 1 < Лектор 2: {lect1 < lect2}\n")

# Проверка общих функций
students = [stud1, stud2]
lecturers = [lect1, lect2]

print(f"Средняя оценка за ДЗ по Python: {get_avg_hw_grade(students, 'Python')}")
print(f"Средняя оценка за лекции по Python: {get_avg_lect_grade(lecturers, 'Python')}")