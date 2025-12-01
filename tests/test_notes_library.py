import unittest
from notes_library import get_note_frequency, get_scale_notes

class TestNotesLibrary(unittest.TestCase):

    def test_get_note_frequency(self):
        """测试音符频率获取"""
        self.assertEqual(get_note_frequency("C4"), 261.63)
        self.assertEqual(get_note_frequency("A4"), 440.00)
        self.assertIsNone(get_note_frequency("InvalidNote"))

    def test_get_scale_notes(self):
        """测试音阶音符获取"""
        self.assertEqual(get_scale_notes("C_major"), ["C4", "D4", "E4", "F4", "G4", "A4", "B4"])
        self.assertIsNone(get_scale_notes("InvalidScale"))

if __name__ == "__main__":
    unittest.main()