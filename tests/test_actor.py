"""
Unit tests for Actor classes (QueenRina and Puppy)
"""

import unittest
import sys
import os

# Add parent directory to path to import modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.actor import Actor, QueenRina, Puppy
from src.peep import Peep


class MockWorld:
    """Mock world for testing without full simulation"""

    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height


class TestActorBase(unittest.TestCase):
    """Test base Actor class functionality"""

    def setUp(self):
        self.world = MockWorld()
        self.actor = Actor(5, 5, self.world)

    def test_actor_initial_position(self):
        """Test 1.1: Actor initialises with correct position"""
        self.assertEqual(self.actor.x, 5)
        self.assertEqual(self.actor.y, 5)

    def test_actor_move_stays_in_bounds(self):
        """Test 1.2: Actor movement stays within world boundaries"""
        for _ in range(100):
            self.actor.move()
            self.assertGreaterEqual(self.actor.x, 0)
            self.assertLess(self.actor.x, self.world.width)
            self.assertGreaterEqual(self.actor.y, 0)
            self.assertLess(self.actor.y, self.world.height)

    def test_actor_move_changes_position(self):
        """Test 1.3: Actor actually moves (not stuck)"""
        positions = set()
        for _ in range(50):
            old_x, old_y = self.actor.x, self.actor.y
            self.actor.move()
            # Position can stay same or change, but should be valid
            self.assertIsInstance(self.actor.x, int)
            self.assertIsInstance(self.actor.y, int)
            positions.add((self.actor.x, self.actor.y))
        # Should have visited multiple positions
        self.assertGreater(len(positions), 1)


class TestQueenRina(unittest.TestCase):
    """Test QueenRina actor functionality"""

    def setUp(self):
        self.world = MockWorld()
        self.rina = QueenRina(3, 4, self.world)
        self.peep = Peep(1, 3, 4, self.world)  # Same position as Rina

    def test_rina_initialisation(self):
        """Test 2.1: QueenRina initialises correctly"""
        self.assertEqual(self.rina.x, 3)
        self.assertEqual(self.rina.y, 4)
        self.assertIsInstance(self.rina, QueenRina)
        self.assertIsInstance(self.rina, Actor)

    def test_rina_get_effect(self):
        """Test 2.2: QueenRina effect returns correct emotion changes"""
        effect = self.rina.get_effect()

        # Check effect dictionary has all three emotions
        self.assertIn('happiness', effect)
        self.assertIn('sadness', effect)
        self.assertIn('fear', effect)

        # QueenRina should boost happiness
        self.assertGreater(effect['happiness'], 0)
        # QueenRina should reduce sadness and fear
        self.assertLess(effect['sadness'], 0)
        self.assertLess(effect['fear'], 0)

        # Specific value checks (based on implementation)
        self.assertEqual(effect['happiness'], 15)
        self.assertEqual(effect['sadness'], -5)
        self.assertEqual(effect['fear'], -5)

    def test_rina_affects_peep_emotions(self):
        """Test 2.3: Peep emotions change when interacting with QueenRina"""
        original_happiness = self.peep.happiness
        original_sadness = self.peep.sadness
        original_fear = self.peep.fear

        # Simulate interaction
        effect = self.rina.get_effect()
        self.peep.happiness += effect['happiness']
        self.peep.sadness += effect['sadness']
        self.peep.fear += effect['fear']

        # Emotions should have changed
        self.assertGreater(self.peep.happiness, original_happiness)
        self.assertLess(self.peep.sadness, original_sadness)
        self.assertLess(self.peep.fear, original_fear)

    def test_rina_get_symbol(self):
        """Test 2.4: QueenRina returns valid symbol/emoji"""
        symbol = self.rina.get_symbol()
        self.assertIsInstance(symbol, str)
        self.assertTrue(len(symbol) > 0)

    def test_rina_get_color(self):
        """Test 2.5: QueenRina returns valid color string"""
        color = self.rina.get_color()
        self.assertIsInstance(color, str)
        self.assertIn(color, ['gold', 'yellow', '#FFD700', 'golden'])  # Acceptable gold colors


class TestPuppy(unittest.TestCase):
    """Test Puppy actor functionality"""

    def setUp(self):
        self.world = MockWorld()
        self.puppy = Puppy(7, 8, self.world)
        self.peep = Peep(2, 7, 8, self.world)

    def test_puppy_initialisation(self):
        """Test 3.1: Puppy initialises correctly"""
        self.assertEqual(self.puppy.x, 7)
        self.assertEqual(self.puppy.y, 8)
        self.assertIsInstance(self.puppy, Puppy)
        self.assertIsInstance(self.puppy, Actor)

    def test_puppy_get_effect(self):
        """Test 3.2: Puppy effect returns correct emotion changes"""
        effect = self.puppy.get_effect()

        # Check effect dictionary has all three emotions
        self.assertIn('happiness', effect)
        self.assertIn('sadness', effect)
        self.assertIn('fear', effect)

        # Puppy should boost happiness
        self.assertGreater(effect['happiness'], 0)
        # Puppy should reduce sadness and fear (smaller effect than QueenRina)
        self.assertLess(effect['sadness'], 0)
        self.assertLess(effect['fear'], 0)

        # Specific value checks
        self.assertEqual(effect['happiness'], 10)
        self.assertEqual(effect['sadness'], -3)
        self.assertEqual(effect['fear'], -2)

    def test_puppy_affects_peep_emotions(self):
        """Test 3.3: Peep emotions change when interacting with Puppy"""
        original_happiness = self.peep.happiness
        original_sadness = self.peep.sadness
        original_fear = self.peep.fear

        effect = self.puppy.get_effect()
        self.peep.happiness += effect['happiness']
        self.peep.sadness += effect['sadness']
        self.peep.fear += effect['fear']

        self.assertGreater(self.peep.happiness, original_happiness)
        self.assertLess(self.peep.sadness, original_sadness)
        self.assertLess(self.peep.fear, original_fear)

    def test_puppy_get_symbol(self):
        """Test 3.4: Puppy returns valid symbol/emoji"""
        symbol = self.puppy.get_symbol()
        self.assertIsInstance(symbol, str)
        self.assertTrue(len(symbol) > 0)

    def test_puppy_get_color(self):
        """Test 3.5: Puppy returns valid color string"""
        color = self.puppy.get_color()
        self.assertIsInstance(color, str)


class TestActorMovementComparison(unittest.TestCase):
    """Compare movement patterns of different actors"""

    def setUp(self):
        self.world = MockWorld(30, 30)
        self.rina = QueenRina(15, 15, self.world)
        self.puppy = Puppy(15, 15, self.world)

    def test_both_actors_move_independently(self):
        """Test 4.1: Different actors can move to different positions"""
        positions_rina = set()
        positions_puppy = set()

        for _ in range(50):
            self.rina.move()
            self.puppy.move()
            positions_rina.add((self.rina.x, self.rina.y))
            positions_puppy.add((self.puppy.x, self.puppy.y))

        # Both should have moved
        self.assertGreater(len(positions_rina), 1)
        self.assertGreater(len(positions_puppy), 1)

    def test_actors_can_occupy_same_cell(self):
        """Test 4.2: Multiple actors can be in same cell (no collision)"""
        self.rina.x = 10
        self.rina.y = 10
        self.puppy.x = 10
        self.puppy.y = 10

        self.assertEqual(self.rina.x, self.puppy.x)
        self.assertEqual(self.rina.y, self.puppy.y)


class TestActorEdgeCases(unittest.TestCase):
    """Test edge cases for actors"""

    def setUp(self):
        self.world = MockWorld(10, 10)

    def test_actor_at_boundary_cannot_move_out(self):
        """Test 5.1: Actor at world edge cannot move outside"""
        rina = QueenRina(0, 0, self.world)

        for _ in range(100):
            old_x, old_y = rina.x, rina.y
            rina.move()
            # Should never go negative
            self.assertGreaterEqual(rina.x, 0)
            self.assertGreaterEqual(rina.y, 0)
            self.assertLess(rina.x, self.world.width)
            self.assertLess(rina.y, self.world.height)

    def test_actor_at_corner(self):
        """Test 5.2: Actor at corner moves correctly"""
        rina = QueenRina(9, 9, self.world)

        for _ in range(50):
            rina.move()
            self.assertGreaterEqual(rina.x, 0)
            self.assertLess(rina.x, self.world.width)
            self.assertGreaterEqual(rina.y, 0)
            self.assertLess(rina.y, self.world.height)

    def test_multiple_rina_instances(self):
        """Test 5.3: Multiple QueenRina instances are independent"""
        rina1 = QueenRina(1, 1, self.world)
        rina2 = QueenRina(18, 18, self.world)

        rina1.move()
        rina2.move()

        # They should be able to be at different positions
        self.assertNotEqual((rina1.x, rina1.y), (rina2.x, rina2.y))


def run_all_tests():
    """Run all actor tests"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestActorBase))
    suite.addTests(loader.loadTestsFromTestCase(TestQueenRina))
    suite.addTests(loader.loadTestsFromTestCase(TestPuppy))
    suite.addTests(loader.loadTestsFromTestCase(TestActorMovementComparison))
    suite.addTests(loader.loadTestsFromTestCase(TestActorEdgeCases))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result


if __name__ == '__main__':
    unittest.main()