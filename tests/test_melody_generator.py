import unittest
from melody_generator import generate_melody_random, add_chords_to_melody

class TestMelodyGenerator(unittest.TestCase):

    def setUp(self):
        """设置测试参数"""
        self.scale_notes = ["C4", "D4", "E4", "F4", "G4", "A4", "B4"]
        self.durations = [0.25, 0.5, 1.0, 2.0]

    def test_generate_melody_random(self):
        """测试随机旋律生成"""
        melody = generate_melody_random(self.scale_notes, "C4", 5, self.durations)
        self.assertEqual(len(melody), 5)
        for note, duration in melody:
            self.assertIn(note, self.scale_notes)
            self.assertIn(duration, self.durations)

    def test_add_chords_to_melody(self):
        """测试和弦添加"""
        melody = [("C4", 0.5), ("E4", 1.0)]
        chords = add_chords_to_melody(melody, self.scale_notes)
        self.assertEqual(chords[0], ("C4", 0.5, ["C4", "E4", "G4"]))
        self.assertEqual(chords[1], ("E4", 1.0, ["E4", "G4", "B4"]))

if __name__ == "__main__":
    unittest.main()