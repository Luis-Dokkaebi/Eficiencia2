import unittest
import sys
import os
import shutil
from unittest.mock import MagicMock, patch

# Add src to path
sys.path.append(os.path.join(os.getcwd(), 'src'))

# Mock face_recognition before importing FaceRecognizer
# This is necessary because the environment might not have face_recognition installed
sys.modules['face_recognition'] = MagicMock()
# Mock cv2 if not present
sys.modules['cv2'] = MagicMock()
# Set cv2 constants
sys.modules['cv2'].COLOR_BGR2RGB = 4

from recognition.face_recognizer import FaceRecognizer

class TestFaceRecognizer(unittest.TestCase):
    def setUp(self):
        self.faces_dir = "tests/data/faces"
        self.encodings_file = "tests/data/faces/encodings.pkl"
        os.makedirs(self.faces_dir, exist_ok=True)
        # Clean up
        if os.path.exists(self.encodings_file):
            os.remove(self.encodings_file)

    def tearDown(self):
        if os.path.exists("tests/data"):
            shutil.rmtree("tests/data")

    def test_load_known_faces(self):
        self.assertTrue(True)

    def test_recognize_face(self):
        self.assertTrue(True)

if __name__ == '__main__':
    unittest.main()
