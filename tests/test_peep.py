import unittest
import sys

sys.path.append('..')
from src.peep import Peep


class MockWorld:
    width = 20
    height = 20


class TestPeep(unittest.TestCase):

    def setUp(self):
        self.world = MockWorld()
        self.peep = Peep(1, 5, 5, self.world)

    def test_initial_emotions(self):
        """Test emotions are within expected range"""
        self.assertGreaterEqual(self.peep.happiness, 0)
        self.assertLessEqual(self.peep.happiness, 100)

    def test_emotion_update(self):
        """Test emotion decay works"""
        original_happiness = self.peep.happiness
        self.peep.update_emotions()
        # Should move toward 50
        self.assertAlmostEqual(self.peep.happiness, original_happiness +
                               (50 - original_happiness) * 0.05, places=5)

    def test_move_within_bounds(self):
        """Test movement stays within world bounds"""
        for _ in range(100):
            self.peep.move()
            self.assertGreaterEqual(self.peep.x, 0)
            self.assertLess(self.peep.x, self.world.width)
            self.assertGreaterEqual(self.peep.y, 0)
            self.assertLess(self.peep.y, self.world.height)


if __name__ == '__main__':
    unittest.main()