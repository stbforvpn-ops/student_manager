"""学生信息的 JSON 读取、检查与保存。"""
import json


# 读取并检查学生文件，返回学生列表
def load_students(file_path):

    # 把文件还不存在当成正常情况处理
    try:
        # read_text 是 Path 对象的方法，做三件事：打开文件 → 读完所有内容 → 关闭。所以不用写 with，也不会忘记 close
        text = file_path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []  # 第一次运行，还没有保存过数据

    # 把一段 JSON 文本变成 Python 列表，出错时换成一句人话
    try:
        students = json.loads(text) # json.loads 只吃字符串；文件读进来的是 str，正好能喂给它
    except json.JSONDecodeError as error:
        # 把 JSON 的语法错误翻译成业务错误：上层只认识 ValueError，不需要知道 json 模块的细节
        raise ValueError("学生文件内容损坏，请检查文件") from error # from error 保留原始异常链，traceback 里仍能看到真正的出错位置

    # 检查数据结构：必须是列表
    if not isinstance(students, list):
        raise ValueError("学生文件的内容必须是列表")
    
    # 检查数据结构：列表里每条记录必须是字典，字典里必须有三个字段，字段值必须是非空字符串，学号不能重复
    required_keys = ("id", "name", "class_name")
    seen_ids = set()
    for student in students:
        if not isinstance(student, dict):
            raise ValueError("每条学生信息必须是字典")
        # 第一个循环：字典里必须有三个字段，字段值必须是非空字符串
        for key in required_keys:
            if key not in student:
                raise ValueError(f"学生信息缺少字段：{key}")
            value = student[key]
            if not isinstance(value, str):
                raise ValueError(f"{key} 必须是字符串")
            if not value.strip():
                raise ValueError(f"{key} 不能为空")
        # 第二个循环：只负责清洗，把去空格后的值写回字典
        for key in required_keys:
            student[key] = student[key].strip()
        # 第三个循环：检查学号是否重复
        student_id = student["id"]
        if student_id in seen_ids:
            raise ValueError(f"学号重复：{student_id}")
        seen_ids.add(student_id)

    return students  # 全部检查通过后，才返回列表


# 把学生列表写回 JSON 文件
def save_students(students, file_path):
    text = json.dumps(students, ensure_ascii=False, indent=4) # ensure_ascii=False：中文原样写入, indent=4：每个字段一行，人读着清楚，代价是文件稍大
    file_path.write_text(text, encoding="utf-8")
