class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades

    def average_grade(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def is_excellent(self):
        return self.average_grade() >= 4.5


def read_students_from_file(filename):
    students = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if line:
                    parts = line.split(';')
                    if len(parts) >= 3:
                        name = parts[0]
                        group = parts[1]
                        grades_str = parts[2]
                        grades = [int(grade.strip()) for grade in grades_str.split(',') if grade.strip().isdigit()]
                        students.append(Student(name, group, grades))
    except FileNotFoundError:
        print(f"Файл {filename} не найден")
    return students


def write_excellent_students(students, filename):
    with open(filename, 'w', encoding='utf-8') as file:
        for student in students:
            if student.is_excellent():
                file.write(f"{student.name} - {student.group}\n")


def calculate_group_averages(students):
    group_grades = {}
    for student in students:
        if student.group not in group_grades:
            group_grades[student.group] = []
        group_grades[student.group].append(student.average_grade())

    group_averages = {}
    for group, grades in group_grades.items():
        group_averages[group] = sum(grades) / len(grades)

    return group_averages


if __name__ == "__main__":
    students = read_students_from_file("students.txt")
    write_excellent_students(students, "excellent_students.txt")
    group_averages = calculate_group_averages(students)
    print("Средний балл по группам:")
    for group, avg in group_averages.items():
        print(f"Группа {group}: {avg:.2f}")