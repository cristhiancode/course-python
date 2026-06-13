"""Pruebas unitarias para el módulo de detección de emociones."""

import unittest

from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Casos de prueba para la función emotion_detector."""

    def test_emotion_detector(self):
        """
        Valida que dominant_emotion coincida con la emoción esperada.

        Prueba cinco frases con emociones distintas: joy, anger, disgust,
        sadness y fear.
        """
        test_cases = [
            ("I am glad this happened", "joy"),
            ("I am really mad about this", "anger"),
            ("I am feel disgusted hearing this", "disgust"),
            ("I am so sad about this", "sadness"),
            ("I am really afraid that this will happen", "fear"),
        ]

        for text, expected_emotion in test_cases:
            with self.subTest(text=text):
                result = emotion_detector(text)
                self.assertEqual(result["dominant_emotion"], expected_emotion)


if __name__ == "__main__":
    unittest.main()
