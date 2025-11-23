import unittest
from function_save_load import save_melodies, load_melodies  # 替换 your_script 为实际的代码文件名
import os


class TestMelodyFunctions(unittest.TestCase):
    def setUp(self):
        """
        Set up test environment: create temporary test files and directories if necessary.
        """
        self.test_file_path = "data/test_melodies.txt"
        self.nonexistent_file_path = "data/nonexistent.txt"

        # 创建测试数据
        self.melodies_with_none = [
            [("C", None), ("E", None), ("G", None)],  # 第一条旋律
            [("A", None), ("B", None), ("C", None)]  # 第二条旋律
        ]

        self.melodies_with_duration = [
            [("C", 1.0), ("E", 0.5), ("G", 0.25)],   # 带有时长信息的旋律
            [("A", 0.75), ("B", 0.5), ("C", 1.25)]
        ]

    def tearDown(self):
        """
        Clean up after tests: remove temporary test files.
        """
        if os.path.exists(self.test_file_path):
            os.remove(self.test_file_path)

    def test_save_melodies(self):
        """
        Test if save_melodies correctly saves data to the file.
        """
        # 测试保存没有时长信息的旋律
        result = save_melodies(self.melodies_with_none, self.test_file_path)
        self.assertTrue(result)  # 验证保存是否成功

        # 检查文件内容是否正确
        with open(self.test_file_path, "r") as file:
            saved_content = file.readlines()

        expected_content = [
            "C E G\n",
            "A B C\n"
        ]
        self.assertEqual(saved_content, expected_content)

        # 测试保存带有时长信息的旋律
        result = save_melodies(self.melodies_with_duration, self.test_file_path)
        self.assertTrue(result)

        # 检查文件内容是否正确
        with open(self.test_file_path, "r") as file:
            saved_content = file.readlines()

        expected_content = [
            "C_1.0 E_0.5 G_0.25\n",
            "A_0.75 B_0.5 C_1.25\n"
        ]
        self.assertEqual(saved_content, expected_content)

    def test_load_melodies(self):
        """
        Test if load_melodies correctly loads data from the file.
        """
        # 准备测试文件（没有时长信息）
        with open(self.test_file_path, "w") as file:
            file.writelines([
                "C E G\n",
                "A B C\n"
            ])

        # 测试加载没有时长信息的旋律
        melodies = load_melodies(self.test_file_path)
        self.assertEqual(melodies, self.melodies_with_none)

        # 准备测试文件（带有时长信息）
        with open(self.test_file_path, "w") as file:
            file.writelines([
                "C_1.0 E_0.5 G_0.25\n",
                "A_0.75 B_0.5 C_1.25\n"
            ])

        # 测试加载带有时长信息的旋律
        melodies = load_melodies(self.test_file_path)
        self.assertEqual(melodies, self.melodies_with_duration)

    def test_load_missing_file(self):
        """
        Test if load_melodies handles missing files gracefully.
        """
        result = load_melodies(self.nonexistent_file_path)
        self.assertFalse(result)  # 验证返回 False


if __name__ == "__main__":
    unittest.main()