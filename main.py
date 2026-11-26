"""程序入口：用户交互，以及安排学生操作和文件保存。"""
from pathlib import Path

import students
from storage import load_students, save_students

FILE_PATH = Path(__file__).resolve().parent / "students.json"


def print_student(student):
    print(f"学号：{student['id']}，姓名：{student['name']}，班级：{student['class_name']}")

# 改了数据后，尝试保存到文件，如果失败就打印错误信息，但不抛异常
def save_and_report(student_list, action):
    try:
        save_students(student_list, FILE_PATH)
    except OSError as error:
        print(f"{action}已在内存中完成，但保存失败：{error}")
        print("本次修改尚未保存，退出程序可能丢失。")
    else:
        print(f"{action}成功，已保存！")


def handle_add(student_list):
    student_id = input("请输入学号：").strip()
    name = input("请输入姓名：").strip()
    class_name = input("请输入班级：").strip()

    try:
        students.add_student(student_list, student_id, name, class_name) # 从模块里取出 add_student 这个函数来调用
    except ValueError as error:
        print(f"添加失败：{error}")
    else:
        save_and_report(student_list, "添加")


def handle_show(student_list):
    if not student_list:
        print("还没有学生信息。")
        return

    print(f"当前共有 {len(student_list)} 名学生：")
    for student in student_list:
        print_student(student)


def handle_find(student_list):
    student_id = input("请输入要查询的学号：").strip()
    if not student_id:
        print("学号不能为空！")
        return
    student = students.get_student_by_id(student_list, student_id)
    if student is None:
        print("没有找到这名学生。")
    else:
        print_student(student)


def handle_update(student_list):
    student_id = input("请输入要修改的学生学号：").strip()
    if not student_id:
        print("学号不能为空！")
        return
    student = students.get_student_by_id(student_list, student_id)
    if student is None:
        print("没有找到这名学生。")
        return
    print_student(student)
    name = input("请输入新姓名：").strip()
    class_name = input("请输入新班级：").strip()
    try:
        students.update_student(student_list, student_id, name, class_name)
    except ValueError as error:
        print(f"修改失败：{error}")
    else:
        save_and_report(student_list, "修改")


def handle_delete(student_list):
    student_id = input("请输入要删除的学生学号：").strip()
    try:
        students.delete_student(student_list, student_id)
    except ValueError as error:
        print(f"删除失败：{error}")
    else:
        save_and_report(student_list, "删除")


def main():
    try:
        student_list = load_students(FILE_PATH)
    except (ValueError, OSError) as error:
        print(f"加载失败：{error}")
        return  # 停止运行，避免用空列表覆盖原数据

    while True:
        print("\n===== 学生信息管理系统 =====")
        print("1. 添加学生")
        print("2. 查看所有学生")
        print("3. 查询学生")
        print("4. 修改学生")
        print("5. 删除学生")
        print("0. 退出系统")
        choice = input("请输入操作编号：").strip()
        if choice == "1":
            handle_add(student_list)
        elif choice == "2":
            handle_show(student_list)
        elif choice == "3":
            handle_find(student_list)
        elif choice == "4":
            handle_update(student_list)
        elif choice == "5":
            handle_delete(student_list)
        elif choice == "0":
            print("系统已退出，再见！")
            break
        else:
            print("输入有误，请输入 0～5 的编号。")


if __name__ == "__main__":
    main()
