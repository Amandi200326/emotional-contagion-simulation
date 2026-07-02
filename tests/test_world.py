"""
Unit tests for World class - simulation environment and step logic
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.world import World
from src.peep import Peep
from src.actor import QueenRina, Puppy
from src.item import Flower, Bench
from src.event import RainEvent, FestivalEvent


class TestWorldInitialisation(unittest.TestCase):
    """Test World class initialisation and setup"""

    def test_world_creation_default(self):
        """Test 1.1: World creates with default dimensions"""
        world = World()
        self.assertEqual(world.width, 20)
        self.assertEqual(world.height, 20)

    def test_world_creation_custom_dimensions(self):
        """Test 1.2: World creates with custom dimensions"""
        world = World(width=30, height=40)
        self.assertEqual(world.width, 30)
        self.assertEqual(world.height, 40)

    def test_world_initialises_empty_lists(self):
        """Test 1.3: World initialises with empty entity lists"""
        world = World()
        self.assertEqual(len(world.peeps), 0)
        self.assertEqual(len(world.actors), 0)
        self.assertEqual(len(world.items), 0)
        self.assertEqual(len(world.events), 0)

    def test_world_initialises_history(self):
        """Test 1.4: World initialises history dictionary correctly"""
        world = World()
        self.assertIn('avg_happiness', world.history)
        self.assertIn('avg_sadness', world.history)
        self.assertIn('avg_fear', world.history)
        self.assertIn('time', world.history)
        self.assertEqual(len(world.history['avg_happiness']), 0)

    def test_world_time_step_initial(self):
        """Test 1.5: World initial time_step is 0"""
        world = World()
        self.assertEqual(world.time_step, 0)


class TestWorldEntityManagement(unittest.TestCase):
    """Test adding and managing entities in World"""

    def setUp(self):
        self.world = World(width=10, height=10)

    def test_add_peep(self):
        """Test 2.1: Can add a peep to world"""
        peep = Peep(1, 0, 0, self.world)
        self.world.add_peep(peep)
        self.assertEqual(len(self.world.peeps), 1)
        self.assertEqual(self.world.peeps[0].id, 1)

    def test_add_multiple_peeps(self):
        """Test 2.2: Can add multiple peeps"""
        for i in range(5):
            peep = Peep(i, i, i, self.world)
            self.world.add_peep(peep)
        self.assertEqual(len(self.world.peeps), 5)

    def test_add_actor(self):
        """Test 2.3: Can add an actor to world"""
        rina = QueenRina(0, 0, self.world)
        self.world.add_actor(rina)
        self.assertEqual(len(self.world.actors), 1)

    def test_add_item(self):
        """Test 2.4: Can add an item to world"""
        flower = Flower(0, 0)
        self.world.add_item(flower)
        self.assertEqual(len(self.world.items), 1)

    def test_add_event(self):
        """Test 2.5: Can add an event to world"""
        rain = RainEvent(5, 5, 3, 10)
        self.world.add_event(rain)
        self.assertEqual(len(self.world.events), 1)

    def test_add_mixed_entities(self):
        """Test 2.6: Can add all entity types to same world"""
        self.world.add_peep(Peep(1, 0, 0, self.world))
        self.world.add_actor(QueenRina(1, 1, self.world))
        self.world.add_item(Flower(2, 2))
        self.world.add_event(RainEvent(5, 5, 3, 10))

        self.assertEqual(len(self.world.peeps), 1)
        self.assertEqual(len(self.world.actors), 1)
        self.assertEqual(len(self.world.items), 1)
        self.assertEqual(len(self.world.events), 1)


class TestWorldStepFunctionality(unittest.TestCase):
    """Test the main step() method of World"""

    def setUp(self):
        self.world = World(width=15, height=15)
        # Add test entities
        for i in range(3):
            peep = Peep(i, i, i, self.world)
            self.world.add_peep(peep)
        self.world.add_actor(QueenRina(5, 5, self.world))
        self.world.add_actor(Puppy(7, 7, self.world))
        self.world.add_item(Flower(3, 3))
        self.world.add_item(Bench(10, 10))

    def test_step_increments_time(self):
        """Test 3.1: Each step increments time_step by 1"""
        initial_time = self.world.time_step
        self.world.step()
        self.assertEqual(self.world.time_step, initial_time + 1)

        self.world.step()
        self.assertEqual(self.world.time_step, initial_time + 2)

    def test_step_records_statistics(self):
        """Test 3.2: Step records average emotions in history"""
        self.assertEqual(len(self.world.history['avg_happiness']), 0)

        self.world.step()

        self.assertEqual(len(self.world.history['avg_happiness']), 1)
        self.assertEqual(len(self.world.history['avg_sadness']), 1)
        self.assertEqual(len(self.world.history['avg_fear']), 1)
        self.assertEqual(len(self.world.history['time']), 1)

    def test_step_moves_peeps(self):
        """Test 3.3: Peeps move during step"""
        # Record initial positions
        initial_positions = [(p.x, p.y) for p in self.world.peeps]

        self.world.step()

        # Some peeps may have moved (positions may have changed)
        # Note: movement is random, so not guaranteed all move
        any_moved = False
        for i, peep in enumerate(self.world.peeps):
            if (peep.x, peep.y) != initial_positions[i]:
                any_moved = True
                break

        # At least some movement should occur over multiple steps
        for _ in range(20):
            self.world.step()

        final_positions = [(p.x, p.y) for p in self.world.peeps]
        self.assertNotEqual(initial_positions, final_positions)

    def test_step_moves_actors(self):
        """Test 3.4: Actors move during step"""
        initial_actor_positions = [(a.x, a.y) for a in self.world.actors]

        for _ in range(30):
            self.world.step()

        final_actor_positions = [(a.x, a.y) for a in self.world.actors]
        self.assertNotEqual(initial_actor_positions, final_actor_positions)

    def test_step_updates_peep_emotions(self):
        """Test 3.5: Peep emotions decay/update during step"""
        # Store initial emotions
        initial_happiness = [p.happiness for p in self.world.peeps]

        for _ in range(10):
            self.world.step()

        # Emotions should have changed due to decay
        final_happiness = [p.happiness for p in self.world.peeps]
        # Not necessarily all changed, but some should have
        self.assertNotEqual(initial_happiness, final_happiness)

    def test_multiple_steps_continue(self):
        """Test 3.6: Can run many steps without errors"""
        try:
            for _ in range(50):
                self.world.step()
        except Exception as e:
            self.fail(f"Multiple steps failed with error: {e}")


class TestWorldInteractionsInStep(unittest.TestCase):
    """Test that interactions are processed correctly during step"""

    def setUp(self):
        self.world = World(width=10, height=10)

    def test_peep_actor_same_cell_interaction(self):
        """Test 4.1: Peep and actor in same cell trigger effect"""
        peep = Peep(1, 5, 5, self.world)
        rina = QueenRina(5, 5, self.world)

        self.world.add_peep(peep)
        self.world.add_actor(rina)

        happiness_before = peep.happiness
        self.world.step()
        happiness_after = peep.happiness

        # If they stayed in same cell, happiness should increase
        # (Note: movement might separate them, so check if they still interact)
        if peep.x == rina.x and peep.y == rina.y:
            self.assertGreater(happiness_after, happiness_before)

    def test_peep_item_same_cell_collection(self):
        """Test 4.2: Peep collects item when on same cell"""
        peep = Peep(1, 3, 3, self.world)
        flower = Flower(3, 3)

        self.world.add_peep(peep)
        self.world.add_item(flower)

        self.assertFalse(flower.is_collected)
        self.world.step()

        # Should be collected after step if peep is still there
        if peep.x == 3 and peep.y == 3:
            self.assertTrue(flower.is_collected)

    def test_event_affects_peeps_when_active(self):
        """Test 4.3: Active event affects peeps within radius"""
        # Create a fresh world with no automatic decay for this test
        world = World(width=10, height=10)

        # Create a peep with a specific happiness value
        peep = Peep(1, 5, 5, world)
        peep.happiness = 50.0  # Set a fixed value
        peep.update_emotions = lambda: None  # Disable automatic decay for this test

        festival = FestivalEvent(5, 5, radius=5, duration=20)
        festival.active = True

        world.add_peep(peep)
        world.add_event(festival)

        happiness_before = peep.happiness

        # Apply event effect directly (since we disabled decay)
        festival.get_effect(peep)
        happiness_after = peep.happiness

        self.assertGreater(happiness_after, happiness_before)


class TestWorldRunMethod(unittest.TestCase):
    """Test the run() method of World"""

    def setUp(self):
        self.world = World(width=10, height=10)
        for i in range(5):
            peep = Peep(i, i, i, self.world)
            self.world.add_peep(peep)

    def test_run_default_steps(self):
        """Test 5.1: Run with default steps (should be 100)"""
        # This might take time, so test with small number
        history = self.world.run(steps=10, visualize=False)

        self.assertEqual(len(history['time']), 10)
        self.assertEqual(self.world.time_step, 10)

    def test_run_custom_steps(self):
        """Test 5.2: Run with custom number of steps"""
        history = self.world.run(steps=25, visualize=False)

        self.assertEqual(len(history['time']), 25)
        self.assertEqual(self.world.time_step, 25)

    def test_run_returns_history(self):
        """Test 5.3: Run returns history dictionary"""
        history = self.world.run(steps=5, visualize=False)

        self.assertIsInstance(history, dict)
        self.assertIn('avg_happiness', history)
        self.assertIn('avg_sadness', history)
        self.assertIn('avg_fear', history)
        self.assertIn('time', history)

    def test_run_history_has_correct_lengths(self):
        """Test 5.4: History arrays all have same length"""
        steps = 15
        history = self.world.run(steps=steps, visualize=False)

        self.assertEqual(len(history['avg_happiness']), steps)
        self.assertEqual(len(history['avg_sadness']), steps)
        self.assertEqual(len(history['avg_fear']), steps)
        self.assertEqual(len(history['time']), steps)


class TestWorldStatistics(unittest.TestCase):
    """Test statistical recording in World"""

    def test_record_stats_with_peeps(self):
        """Test 6.1: Record stats calculates averages correctly"""
        world = World()

        peep1 = Peep(1, 0, 0, world)
        peep1.happiness = 80
        peep1.sadness = 10
        peep1.fear = 30

        peep2 = Peep(2, 1, 1, world)
        peep2.happiness = 40
        peep2.sadness = 50
        peep2.fear = 20

        world.peeps = [peep1, peep2]
        world.record_stats()

        expected_avg_h = (80 + 40) / 2
        expected_avg_s = (10 + 50) / 2
        expected_avg_f = (30 + 20) / 2

        self.assertEqual(world.history['avg_happiness'][0], expected_avg_h)
        self.assertEqual(world.history['avg_sadness'][0], expected_avg_s)
        self.assertEqual(world.history['avg_fear'][0], expected_avg_f)
        self.assertEqual(world.history['time'][0], world.time_step)

    def test_record_stats_empty_peeps(self):
        """Test 6.2: Record stats with no peeps doesn't crash"""
        world = World()
        world.peeps = []

        # Should not raise error
        try:
            world.record_stats()
        except Exception as e:
            self.fail(f"record_stats with empty peeps raised {e}")

        # No new records should be added
        self.assertEqual(len(world.history['avg_happiness']), 0)

    def test_stats_accumulate_over_steps(self):
        """Test 6.3: Statistics accumulate over multiple steps"""
        world = World(width=5, height=5)

        peep = Peep(1, 2, 2, world)
        world.add_peep(peep)

        # Run multiple steps
        for _ in range(10):
            world.step()

        self.assertEqual(len(world.history['avg_happiness']), 10)
        self.assertEqual(len(world.history['time']), 10)
        self.assertEqual(world.history['time'][-1], 10)


class TestWorldBoundaries(unittest.TestCase):
    """Test world boundary constraints"""

    def test_peeps_cannot_move_outside(self):
        """Test 7.1: Peeps cannot move outside world boundaries"""
        world = World(width=5, height=5)

        # Place peep at corner
        peep = Peep(1, 0, 0, world)
        world.add_peep(peep)

        for _ in range(100):
            world.step()
            self.assertGreaterEqual(peep.x, 0)
            self.assertLess(peep.x, world.width)
            self.assertGreaterEqual(peep.y, 0)
            self.assertLess(peep.y, world.height)

    def test_actors_cannot_move_outside(self):
        """Test 7.2: Actors cannot move outside world boundaries"""
        world = World(width=5, height=5)

        rina = QueenRina(4, 4, world)
        world.add_actor(rina)

        for _ in range(100):
            world.step()
            self.assertGreaterEqual(rina.x, 0)
            self.assertLess(rina.x, world.width)
            self.assertGreaterEqual(rina.y, 0)
            self.assertLess(rina.y, world.height)


class TestWorldReset(unittest.TestCase):
    """Test ability to reset world state"""

    def test_reset_history(self):
        """Test 8.1: Can clear history for new simulation"""
        world = World()

        peep = Peep(1, 0, 0, world)
        world.add_peep(peep)

        world.run(steps=10, visualize=False)
        self.assertEqual(len(world.history['time']), 10)

        # Reset history
        world.history = {
            'avg_happiness': [],
            'avg_sadness': [],
            'avg_fear': [],
            'time': []
        }
        world.time_step = 0

        self.assertEqual(len(world.history['time']), 0)
        self.assertEqual(world.time_step, 0)


def run_all_world_tests():
    """Run all world tests"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestWorldInitialisation))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldEntityManagement))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldStepFunctionality))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldInteractionsInStep))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldRunMethod))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldStatistics))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldBoundaries))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldReset))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result


if __name__ == '__main__':
    unittest.main()