import unittest

from image_eval.comparator import ImageCandidate, compare_image_pair


class TestImageComparison(unittest.TestCase):
    def test_critical_artifact_penalizes_candidate(self):
        a = ImageCandidate("model-a", 4.8, 4.7, 4.5, artifacts=("critical:anatomical_distortion",))
        b = ImageCandidate("model-b", 4.5, 4.4, 4.3, artifacts=())
        res = compare_image_pair("A barista pouring latte art", a, b)
        self.assertEqual(res["winner"], "model-b")
        self.assertLess(res["scores"]["model-a"], res["scores"]["model-b"])


if __name__ == "__main__":
    unittest.main()
