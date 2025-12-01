import unittest
from unittest.mock import patch
from input_handler import get_user_scale, get_user_requirements, get_initial_note

class TestInputHandler(unittest.TestCase):

    @patch("builtins.input", side_effect=["C_major"])
    def test_get_user_scale(self, mock_input):
        """测试用户音阶选择"""
        scale_notes, scale_name = get_user_scale()
        self.assertEqual(scale_name, "C_major")
        self.assertEqual(scale_notes, ["C4", "D4", "E4", "F4", "G4", "A4", "B4"])

    @patch("builtins.input", side_effect=["", "y", "n"])
    def test_get_user_requirements(self, mock_input):
        """测试用户旋律需求"""
        melody_length, need_chords, use_bigram = get_user_requirements()
        self.assertEqual(melody_length, 8)  # Default value
        self.assertTrue(need_chords)
        self.assertFalse(use_bigram)

    @patch("builtins.input", side_effect=["C4"])
    def test_get_initial_note(self, mock_input):
        """测试用户初始音符选择"""
        initial_note = get_initial_note(["C4", "D4", "E4"])
        self.assertEqual(initial_note, "C4")

if __name__ == "__main__":
    unittest.main()
