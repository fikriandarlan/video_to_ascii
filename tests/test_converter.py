import unittest
from video_to_ascii.converter import frame_to_ascii
import numpy as np
import cv2

class TestConverter(unittest.TestCase):
    def test_frame_to_ascii_returns_string(self):
        dummy_frame = np.zeros((100, 100, 3), dtype=np.uint8)
        result = frame_to_ascii(dummy_frame, width=40)
        self.assertIsInstance(result, str)
        self.assertGreater(len(result), 0)

if __name__ == "__main__":
    unittest.main()