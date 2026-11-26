"""学生数据的增删改查，不负责输入、打印或保存文件。"""

# 为什么要这个函数？ 因为 update_student、delete_student 都要"先按学号找到人"
def get_student_by_id(student_list, student_id):
    for student in student_list:
        if student["id"] == student_id:
            return student # 返回那个学生字典
    return None

# 检查一个文本字段合法不合法，合法就把“去掉首尾空格后的干净版本”还给你，不合法就当场报错
def validate_text(value, field_name):
    # 类型检查必须放在最前面，因为后面要用 strip()，如果不是字符串就会报错
    if not isinstance(value, str):
        raise ValueError(f"{field_name}必须是字符串")
    value = value.strip()

    if not value: # 排除只有空格的情况
        raise ValueError(f"{field_name}不能为空")
    return value

# 把三个字段洗完、查完重，再往列表里塞一条新字典；任何一步不对就报错，列表一点不动
def add_student(student_list, student_id, name, class_name):
    student_id = validate_text(student_id, "学号")
    name = validate_text(name, "姓名")
    class_name = validate_text(class_name, "班级")

    if get_student_by_id(student_list, student_id) is not None:
        raise ValueError("学号已存在，不能重复添加")
    
    student_list.append({"id": student_id, "name": name, "class_name": class_name})

# 先按学号把人找出来，再把姓名和班级全部校验一遍，最后才一起写进去
def update_student(student_list, student_id, name, class_name):
    # 确认“这个人存在”
    student_id = validate_text(student_id, "学号")
    student = get_student_by_id(student_list, student_id)
    if student is None:
        raise ValueError("没有找到这名学生")
    
    # 修改
    name = validate_text(name, "姓名")
    class_name = validate_text(class_name, "班级")
    student["name"] = name
    student["class_name"] = class_name

# 洗干净学号、找到人、找不到就报错；最后把找到的字典从列表里摘掉
def delete_student(student_list, student_id):
    # 确认“这个人存在”
    student_id = validate_text(student_id, "学号")
    student = get_student_by_id(student_list, student_id)
    if student is None:
        raise ValueError("没有找到这名学生")
    
    student_list.remove(student)
