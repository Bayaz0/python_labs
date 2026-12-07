"""
Модуль с функциями CRUD над студентами. 
Каждая функция получает путь к CSV-файлу первым аргументом и работает по схеме «загрузить → изменить → сохранить»
"""

import csv
from pathlib import Path
from src.lab08.models import STUDENT_FIELDS, student_from_dict, validate_student

"""служебные функции хранилища"""

def ensure_storage(path : Path | str):
    """создать файл с заголовком, если его ещё нет"""
    path = Path(path)
    # если не существует родительских папок (родительские папки добавить, если есть папка - без исключений)
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with open(path, "w", encoding="utf-8") as file:
            file.write("fio,birthdate,group,gpa\n")

def load_students(path : Path | str) -> list[dict]:
    """
    прочитать все записи из CSV
    отсутствие заголовка или лишние колонки — ValueError
    Возвращает список студентов
    """
    ensure_storage(path)
    students = []
    with open(path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if set(reader.fieldnames) != set(STUDENT_FIELDS):
            raise ValueError(f"Неверный набор ключей: {set(reader.fieldnames)}")
        for row in reader:
            if None in row:
                raise ValueError("Лишнее значение")
            if None in row.values():
                raise ValueError("Недостает значения")
            students.append(student_from_dict(row))
    return students

def save_students(path : Path | str, students: list[dict]):
    """перезаписать файл целиком"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, STUDENT_FIELDS)
        writer.writeheader()
        writer.writerows(students)

"""CRUD"""

def add_student(path : Path | str, student: dict):
    """добавление студента, gpa в числовом формате"""
    validate_student(student)
    students = load_students(path)
    students.append(student)
    save_students(path, students)
    
def list_students(path : Path | str, sort_by=None) -> list[dict]:
    """
    получить всех студентов
    sort_by ∈ {None, "fio", "gpa"};
    сортировать через sorted(..., key=...);
    неизвестное значение — ValueError
    """
    if sort_by not in (None, "fio", "gpa"):
        raise ValueError(f"Неизвестное значение sort_by: {sort_by}")
    
    students = load_students(path)
    if sort_by is None:
        return students
    elif sort_by == "fio":
        return sorted(students, key=lambda rec: rec["fio"].casefold())
    elif sort_by == "gpa":
        return sorted(students, key=lambda rec: rec["gpa"])

def find_students(path : Path | str, substr: str) -> list[dict]:
    """
    поиск по подстроке в ФИО
    Без учета регистра
    """
    students = load_students(path)
    search_students = []
    substr = substr.casefold()
    for student in students:
        if substr.casefold() in student["fio"].casefold():
            search_students.append(student)
    return search_students

def remove_student(path : Path | str, fio: str) -> int:
    """удалить все записи с таким fio, вернуть количество удалённых"""
    rows = load_students(path)
    count = 0
    while True:
        flag = len(rows)
        for i, r in enumerate(rows):
            if r["fio"] == fio:
                rows.pop(i)
                count += 1
                break
        #Если ни один элемент не был удален
        if flag == len(rows):
            break
    save_students(path, rows)
    return count

def update_student(path : Path | str, fio: str, **fields) -> bool:
    """
    обновить поля первой записи с таким fio;
    неизвестный ключ — KeyError;
    результат валидируется;
    вернуть True, если запись найдена, иначе False
    """
    if not set(fields) <= set(STUDENT_FIELDS):
        raise KeyError(f"Неизвестный ключ {fields.keys()}")

    rows = load_students(path)
    for r in rows:
        if r["fio"] == fio:
            r.update(fields)
            validate_student(r)
            save_students(path, rows)
            return True
        
    return False

if __name__ == "__main__":
    path = "data/lab09/students.csv"
    add_student(path, {"fio" : "Иванов Иван", "birthdate" : "2007-10-10", "group" : "БИВТ-26-6-1", "gpa" : 4.3})
    remove_student(path, "Павлова Дарья")
    update_student(path, "Степанов Кирилл", group="10A")