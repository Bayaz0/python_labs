"""Консольная утилита с подкомандами add, list, find, remove, update"""

import src.lab09.group as group
import src.lab08.models as models
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--db", default="data/lab09/students.csv", help="путь к файлу с данными")
subparsers = parser.add_subparsers(dest="command", required=True)

add_parser = subparsers.add_parser("add", help="Добавить студента")
add_parser.add_argument("--fio", nargs="+", required=True)
add_parser.add_argument("--birthdate", required=True)
add_parser.add_argument("--group", required=True)
add_parser.add_argument("--gpa", type=float, required=True)

list_parser = subparsers.add_parser("list", help="Список студентов")
list_parser.add_argument("--sort", choices=("fio", "gpa"))

find_parser = subparsers.add_parser("find", help="Поиск студента по подстроке в fio")
find_parser.add_argument("--q", required=True)

remove_parser = subparsers.add_parser("remove", help="Удаление студента по fio")
remove_parser.add_argument("--fio", nargs="+", required=True)

update_parser = subparsers.add_parser("update", help="Обновить информацию о студенте")
update_parser.add_argument("--fio", nargs="+", required=True)
update_parser.add_argument("--group")
update_parser.add_argument("--gpa", type=float)
update_parser.add_argument("--birthdate")

#Вернет namespace команда - аргумент
#args.command - сохранится введеная команда
args = parser.parse_args()

if __name__ == "__main__":
    path = args.db
    if args.command == "add":
        args.fio = " ".join(args.fio)
        student = models.make_student(args.fio, args.birthdate, args.group, args.gpa)
        group.add_student(path, student)

    elif args.command == "list":
        rows = group.list_students(path, sort_by=args.sort)
        for row in rows:
            print(models.format_student(row))

    elif args.command == "find":
        rows = group.find_students(path, args.q)
        for row in rows:
            print(models.format_student(row))

    elif args.command == "remove":
        args.fio = " ".join(args.fio)
        count = group.remove_student(path, args.fio)
        print(f"Удалено  студентов: {count}")

    elif args.command == "update":
        args.fio = " ".join(args.fio)
        info = {}
        if args.group is not None:
            info["group"] = args.group
        if args.birthdate is not None:
            info["birthdate"] = args.birthdate
        if args.gpa is not None:
            info["gpa"] = args.gpa
        if group.update_student(path, args.fio, **info):
            print("Данные студента обновлены")
        else:
            print("Студент не найден")