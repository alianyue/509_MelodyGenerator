import unittest
import numpy as np
from melody_player import generate_sine, play_melody

class TestMelodyPlayer(unittest.TestCase):

    def test_generate_sine(self):
        """测试正弦波生成"""
        frequency = 440.0
        duration = 1.0
        fs = 8000
        sine_wave = generate_sine(frequency, duration, fs)
        self.assertEqual(len(sine_wave), fs * duration)
        self.assertTrue(np.max(np.abs(sine_wave)) <= 0.5)

    def test_play_melody(self):
        """测试旋律播放功能"""
        melody = [("C4", 0.5), (["E4", "G4"], 1.0)]
        audio = play_melody(melody)
        self.assertIsNotNone(audio)

if __name__ == "__main__":
    unittest.main()