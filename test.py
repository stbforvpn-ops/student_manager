import unittest
from students import add_student, update_student, delete_student


class TestStudents(unittest.TestCase): #定义一个测试类，并声明它继承自 unittest.TestCase
    # 正常添加：检查添加后的数据
    def test_add_student(self):
        student_list = []
        add_student(student_list, "001", "小明", "一班")
        # 断言"相等"：比较两个值，不相等就让测试判为失败
        self.assertEqual(len(student_list), 1)
        self.assertEqual(student_list[0]["id"], "001")
        self.assertEqual(student_list[0]["name"], "小明")
        self.assertEqual(student_list[0]["class_name"], "一班")

    # 重复学号：应该拒绝，原来的学生保持不变
    def test_duplicate_id(self):
        student_list = []
        add_student(student_list, "001", "小明", "一班")
        # 断言"这里应当报错"：块内必须抛出 ValueError，否则测试判为失败
        with self.assertRaises(ValueError):
            add_student(student_list, "001", "小红", "二班")
        # 最后两行是为了检查：拒绝重复学号后，原来的学生数据有没有被改坏
        self.assertEqual(len(student_list), 1)
        self.assertEqual(student_list[0]["name"], "小明")

    # 添加空白：应该拒绝，列表仍然为空
    def test_empty_name(self):
        student_list = []
        with self.assertRaises(ValueError):
            add_student(student_list, "001", "   ", "一班")
        # 检查报错后，列表有没有被错误地修改
        self.assertEqual(len(student_list), 0)

    # 修改空白：原来的姓名和班级都应该保持不变
    def test_update_invalid_class(self):
        student_list = []
        add_student(student_list, "001", "小明", "一班")
        with self.assertRaises(ValueError):
            update_student(student_list, "001", "小红", "   ")
        # 检查报错后，列表有没有被错误地修改
        self.assertEqual(student_list[0]["name"], "小明")
        self.assertEqual(student_list[0]["class_name"], "一班")

    # 删除唯一的学生后，列表应该为空
    def test_delete_student(self):
        student_list = []
        add_student(student_list, "001", "小明", "一班")
        delete_student(student_list, "001")
        self.assertEqual(len(student_list), 0)

    # 删除不存在的学号时，不能影响已有学生
    def test_delete_missing_student(self):
        student_list = []
        add_student(student_list, "001", "小明", "一班")
        with self.assertRaises(ValueError):
            delete_student(student_list, "999")
        self.assertEqual(len(student_list), 1)
        self.assertEqual(student_list[0]["id"], "001")


if __name__ == "__main__":
    unittest.main(verbosity=2)
