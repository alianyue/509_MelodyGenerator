import unittest
import os
from save_load import save_melodies, load_melodies

class TestSaveLoad(unittest.TestCase):

    def setUp(self):
        """创建测试用的文件路径"""
        self.test_path = "test_data/test_melodies.txt"
        self.test_melodies = [
            [("C4", 0.5), ("E4", 0.25), ("G4", None)],
            [("A4", 1.0), ("D4", 0.75), ("F4", 0.5)],
        ]

    def tearDown(self):
        """测试完成后清理文件"""
        if os.path.exists(self.test_path):
            os.remove(self.test_path)
        if os.path.exists("test_data"):
            os.rmdir("test_data")

    def test_save_melodies(self):
        """测试是否正确保存旋律"""
        result = save_melodies(self.test_melodies, self.test_path)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.test_path))

    def test_load_melodies(self):
        """测试是否正确加载旋律"""
        save_melodies(self.test_melodies, self.test_path)
        loaded_melodies = load_melodies(self.test_path)
        self.assertEqual(loaded_melodies, self.test_melodies)

    def test_load_melodies_file_not_found(self):
        """测试加载不存在的文件"""
        result = load_melodies("non_existent_file.txt")
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()

import unittest
import os
from save_load import save_melodies, load_melodies

class TestSaveLoad(unittest.TestCase):

    def setUp(self):
        """创建测试用的文件路径"""
        self.test_path = "test_data/test_melodies.txt"
        self.test_melodies = [
            [("C4", 0.5), ("E4", 0.25), ("G4", None)],
            [("A4", 1.0), ("D4", 0.75), ("F4", 0.5)],
        ]

    def tearDown(self):
        """测试完成后清理文件"""
        if os.path.exists(self.test_path):
            os.remove(self.test_path)
        if os.path.exists("test_data"):
            os.rmdir("test_data")

    def test_save_melodies(self):
        """测试是否正确保存旋律"""
        result = save_melodies(self.test_melodies, self.test_path)
        self.assertTrue(result)
        self.assertTrue(os.path.exists(self.test_path))

    def test_load_melodies(self):
        """测试是否正确加载旋律"""
        save_melodies(self.test_melodies, self.test_path)
        loaded_melodies = load_melodies(self.test_path)
        self.assertEqual(loaded_melodies, self.test_melodies)

    def test_load_melodies_file_not_found(self):
        """测试加载不存在的文件"""
        result = load_melodies("non_existent_file.txt")
        self.assertFalse(result)

if __name__ == "__main__":
    unittest.main()