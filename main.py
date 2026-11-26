# Лабораторная работа № 12
# Тема: обработка исключений и работа с файлами
# Класс: Student (вариант «Студент»)

class Student:
    def __init__(self, name, group, grades):
        self.name = name
        self.group = group
        self.grades = grades  # список чисел

    def to_line(self):
        # оценки сохраняем через запятую внутри одного поля
        grades_str = ",".join(str(g) for g in self.grades)
        return f"{self.name};{self.group};{grades_str}"

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)


def student_from_line(line):
    name, group, grades_str = line.strip().split(";")
    if grades_str == "":
        grades = []
    else:
        grades = [int(g) for g in grades_str.split(",")]
    return Student(name, group, grades)


def save_to_file(objects, filename):
    with open(filename, "w", encoding="utf-8") as f:
        for obj in objects:
            f.write(obj.to_line() + "\n")


def load_from_file(filename):
    objects = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip() == "":
                    continue
                objects.append(student_from_line(line))
    except FileNotFoundError:
        print("Файл не найден, начинаем с пустого списка.")
    except ValueError:
        print("Ошибка в формате данных.")
    return objects


def print_student(s):
    print(f"Студент: {s.name}")
    print(f"Группа: {s.group}")
    print(f"Оценки: {s.grades}")
    print(f"Средний балл: {s.average():.2f}")
    print("-" * 30)


# ---------- Задание 1: деление с обработкой ошибок ----------
def task1():
    print("=== Задание 1: деление ===")
    try:
        a = int(input("Введи первое число: "))
        b = int(input("Введи второе число: "))
        result = a / b
        print("Результат:", result)
    except ValueError:
        print("Введено не число!")
    except ZeroDivisionError:
        print("На ноль делить нельзя!")


# ---------- Задание 2: несколько except и finally ----------
def task2():
    print("=== Задание 2: 10 / x ===")
    try:
        x = int(input("Введи число: "))
        print("Результат:", 10 / x)
    except ValueError:
        print("Это не число!")
    except ZeroDivisionError:
        print("На ноль делить нельзя!")
    else:
        print("Всё прошло хорошо.")
    finally:
        print("Программа завершена.")


# ---------- Задание 3: запись и чтение файла ----------
def task3():
    print("=== Задание 3: запись и чтение hello.txt ===")
    with open("hello.txt", "w", encoding="utf-8") as f:
        f.write("Привет\n")
        f.write("Как дела?\n")
        f.write("Пока\n")

    with open("hello.txt", "r", encoding="utf-8") as f:
        lines = f.read().split("\n")

    print(lines)
    real_lines = [x for x in lines if x != ""]
    print("Строк в файле:", len(real_lines))


# ---------- Задание 4: дозапись ----------
def task4():
    print("=== Задание 4: дозапись в hello.txt ===")
    with open("hello.txt", "a", encoding="utf-8") as f:
        f.write("Ещё одна строка\n")

    with open("hello.txt", "r", encoding="utf-8") as f:
        print(f.read())


# ---------- Задание 5: круговой тест ----------
def task5():
    print("=== Задание 5: круговой тест Student ===")
    s = Student("Иван Иванов", "13/9", [5, 4, 5])
    line = s.to_line()
    print("to_line():", line)
    s2 = student_from_line(line)
    print("Совпадает:", s.name == s2.name and s.group == s2.group and s.grades == s2.grades)


# ---------- Задание 7: полная программа ----------
def task7():
    print("=== Задание 7: сохранение и загрузка списка ===")
    students = [
        Student("Иван Иванов", "13/9", [5, 4, 5]),
        Student("Мария Петрова", "13/9", [4, 4, 3]),
        Student("Артём Сидоров", "13/8", [5, 5, 5]),
    ]
    save_to_file(students, "data.txt")
    print("Сохранено 3 объекта в data.txt")

    students = []  # очищаем список
    loaded = load_from_file("data.txt")
    for s in loaded:
        print_student(s)


# ---------- Запуск всего ----------
if __name__ == "__main__":
    task1()
    task2()
    task3()
    task4()
    task5()
    task7()