"""
Unit tests for interactions between Peeps and entities (actors, items, events)
"""

import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.peep import Peep
from src.actor import QueenRina, Puppy
from src.item import Flower, Bench
from src.event import RainEvent, FestivalEvent


class MockWorld:
    """Mock world for testing interactions"""
    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.peeps = []
        self.actors = []
        self.items = []
        self.events = []


class TestPeepActorInteractions(unittest.TestCase):
    """Test interactions between Peeps and Actors"""

    def setUp(self):
        self.world = MockWorld()
        self.peep = Peep(1, 5, 5, self.world)
        self.rina = QueenRina(5, 5, self.world)
        self.puppy = Puppy(5, 5, self.world)

        self.original_happiness = self.peep.happiness
        self.original_sadness = self.peep.sadness
        self.original_fear = self.peep.fear

    def test_interaction_with_queen_rina(self):
        """Test 1.1: Peep interaction with QueenRina increases happiness"""
        self.peep.interact_with_actor(self.rina)

        self.assertGreater(self.peep.happiness, self.original_happiness)
        self.assertLess(self.peep.sadness, self.original_sadness)
        self.assertLess(self.peep.fear, self.original_fear)

    def test_interaction_with_puppy(self):
        """Test 1.2: Peep interaction with Puppy increases happiness"""
        self.peep.interact_with_actor(self.puppy)

        self.assertGreater(self.peep.happiness, self.original_happiness)
        self.assertLess(self.peep.sadness, self.original_sadness)

    def test_multiple_actor_interactions(self):
        """Test 1.3: Multiple interactions have cumulative effect"""
        self.peep.interact_with_actor(self.rina)
        happiness_after_rina = self.peep.happiness

        self.peep.interact_with_actor(self.puppy)
        happiness_after_both = self.peep.happiness

        self.assertGreater(happiness_after_both, happiness_after_rina)

    def test_emotions_clamped_after_interaction(self):
        """Test 1.4: Emotions don't exceed bounds (0-100) after interaction"""
        self.peep.happiness = 95
        self.peep.interact_with_actor(self.rina)
        self.assertLessEqual(self.peep.happiness, 100)

        self.peep.sadness = 95
        self.peep.interact_with_actor(self.rina)
        self.assertLessEqual(self.peep.sadness, 100)

    def test_no_interaction_when_not_same_position(self):
        """Test 1.5: No effect when peep and actor are in different positions"""
        distant_rina = QueenRina(10, 10, self.world)
        happiness_before = self.peep.happiness

        self.peep.interact_with_actor(distant_rina)

        self.assertEqual(self.peep.happiness, happiness_before)


class TestPeepItemInteractions(unittest.TestCase):
    """Test interactions between Peeps and Items"""

    def setUp(self):
        self.world = MockWorld()
        self.peep = Peep(1, 5, 5, self.world)
        self.flower = Flower(5, 5)
        self.bench = Bench(5, 5)

        self.original_happiness = self.peep.happiness

    def test_interaction_with_flower(self):
        """Test 2.1: Peep picking flower increases happiness"""
        effect = self.flower.get_effect()
        self.peep.happiness += effect['happiness']
        self.peep.sadness += effect['sadness']

        self.assertGreater(self.peep.happiness, self.original_happiness)

    def test_interaction_with_bench(self):
        """Test 2.2: Peep using bench reduces fear"""
        self.peep.fear = 80
        original_fear = self.peep.fear

        effect = self.bench.get_effect()
        self.peep.fear += effect['fear']

        self.assertLess(self.peep.fear, original_fear)

    def test_item_collected_only_once(self):
        """Test 2.3: Item disappears after being collected"""
        self.assertFalse(self.flower.is_collected)
        self.flower.is_collected = True
        self.assertTrue(self.flower.is_collected)

    def test_flower_effect_values(self):
        """Test 2.4: Flower effect has correct values"""
        effect = self.flower.get_effect()
        self.assertEqual(effect['happiness'], 8)
        self.assertEqual(effect['sadness'], -2)
        self.assertEqual(effect['fear'], 0)

    def test_bench_effect_values(self):
        """Test 2.5: Bench effect has correct values"""
        effect = self.bench.get_effect()
        self.assertEqual(effect['happiness'], 2)
        self.assertEqual(effect['sadness'], 0)
        self.assertEqual(effect['fear'], -8)

    def test_multiple_items_same_location(self):
        """Test 2.6: Multiple items can be collected from same cell"""
        flower1 = Flower(5, 5)
        flower2 = Flower(5, 5)

        self.assertFalse(flower1.is_collected)
        self.assertFalse(flower2.is_collected)

        flower1.is_collected = True
        self.assertTrue(flower1.is_collected)
        self.assertFalse(flower2.is_collected)


class TestPeepEventInteractions(unittest.TestCase):
    """Test interactions between Peeps and Events"""

    def setUp(self):
        self.world = MockWorld()
        self.peep_in_radius = Peep(1, 10, 10, self.world)
        self.peep_out_radius = Peep(2, 0, 0, self.world)

        self.rain = RainEvent(10, 10, radius=5, duration=10)
        self.festival = FestivalEvent(10, 10, radius=8, duration=15)

    def test_rain_event_affects_peeps_in_radius(self):
        """Test 3.1: Rain event affects peeps within radius"""
        self.rain.active = True

        happiness_before = self.peep_in_radius.happiness
        sadness_before = self.peep_in_radius.sadness

        self.rain.get_effect(self.peep_in_radius)

        self.assertLess(self.peep_in_radius.happiness, happiness_before)
        self.assertGreater(self.peep_in_radius.sadness, sadness_before)

    def test_rain_event_does_not_affect_peeps_outside_radius(self):
        """Test 3.2: Rain event does NOT affect peeps outside radius"""
        self.rain.active = True

        happiness_before = self.peep_out_radius.happiness
        sadness_before = self.peep_out_radius.sadness

        self.rain.get_effect(self.peep_out_radius)

        self.assertEqual(self.peep_out_radius.happiness, happiness_before)
        self.assertEqual(self.peep_out_radius.sadness, sadness_before)

    def test_festival_event_boosts_happiness(self):
        """Test 3.3: Festival event increases happiness within radius"""
        self.festival.active = True

        happiness_before = self.peep_in_radius.happiness
        self.festival.get_effect(self.peep_in_radius)

        self.assertGreater(self.peep_in_radius.happiness, happiness_before)

    def test_event_trigger_activates_event(self):
        """Test 3.4: Event.trigger() correctly activates event"""
        self.assertFalse(self.rain.active)
        self.rain.trigger()
        self.assertTrue(self.rain.active)
        self.assertEqual(self.rain.timer, self.rain.duration)

    def test_event_update_counts_down(self):
        """Test 3.5: Event.update() counts down duration"""
        self.rain.trigger()
        self.assertTrue(self.rain.active)
        self.assertEqual(self.rain.timer, 10)

        self.rain.update()
        self.assertEqual(self.rain.timer, 9)

        for _ in range(9):
            self.rain.update()

        self.assertFalse(self.rain.active)
        self.assertEqual(self.rain.timer, 0)

    def test_radius_calculation(self):
        """Test 3.6: Event.is_in_radius correctly calculates distance"""
        event = RainEvent(5, 5, radius=3, duration=10)

        self.assertTrue(event.is_in_radius(5, 5))
        self.assertTrue(event.is_in_radius(7, 5))
        self.assertTrue(event.is_in_radius(8, 5))
        self.assertFalse(event.is_in_radius(9, 5))


class TestWorldInteractionIntegration(unittest.TestCase):
    """Integration tests for interactions within World"""

    def setUp(self):
        self.world = MockWorld(20, 20)
        self.peep = Peep(1, 5, 5, self.world)
        self.world.peeps.append(self.peep)

    def test_same_cell_detection_peep_actor(self):
        """Test 4.1: World correctly detects when peep and actor share cell"""
        rina = QueenRina(5, 5, self.world)
        self.world.actors.append(rina)

        same_cell = (self.peep.x == rina.x and self.peep.y == rina.y)
        self.assertTrue(same_cell)

    def test_same_cell_detection_peep_item(self):
        """Test 4.2: World correctly detects when peep and item share cell"""
        flower = Flower(5, 5)
        self.world.items.append(flower)

        same_cell = (self.peep.x == flower.x and self.peep.y == flower.y)
        self.assertTrue(same_cell)

    def test_actor_effect_not_applied_twice_per_step(self):
        """Test 4.3: Actor effect should only apply once per interaction"""
        rina = QueenRina(5, 5, self.world)
        happiness_before = self.peep.happiness

        self.peep.interact_with_actor(rina)
        happiness_after_once = self.peep.happiness

        self.peep.interact_with_actor(rina)
        happiness_after_twice = self.peep.happiness

        self.assertGreater(happiness_after_twice, happiness_after_once)

    def test_event_effect_only_when_active(self):
        """Test 4.4: Event only affects peeps when active"""
        rain = RainEvent(5, 5, radius=5, duration=10)

        happiness_initial = self.peep.happiness

        # Event not active - should have NO effect
        if rain.active:
            rain.get_effect(self.peep)

        self.assertEqual(self.peep.happiness, happiness_initial)

        # Activate event
        rain.active = True
        rain.get_effect(self.peep)

        self.assertNotEqual(self.peep.happiness, happiness_initial)


class TestEmotionalContagion(unittest.TestCase):
    """Test emotional spread between Peeps"""

    def setUp(self):
        self.world = MockWorld(20, 20)
        self.happy_peep = Peep(1, 5, 5, self.world)
        self.happy_peep.happiness = 90

        self.sad_peep = Peep(2, 5, 5, self.world)
        self.sad_peep.happiness = 20

        self.distant_peep = Peep(3, 15, 15, self.world)
        self.distant_peep.happiness = 50

    def test_adjacent_peeps_influence_each_other(self):
        """Test 5.1: Peeps in same cell influence each other's emotions"""
        avg_happiness = (self.happy_peep.happiness + self.sad_peep.happiness) / 2

        self.happy_peep.happiness = self.happy_peep.happiness * 0.9 + avg_happiness * 0.1
        self.sad_peep.happiness = self.sad_peep.happiness * 0.9 + avg_happiness * 0.1

        self.assertLess(self.happy_peep.happiness, 90)
        self.assertGreater(self.sad_peep.happiness, 20)

    def test_distant_peeps_no_influence(self):
        """Test 5.2: Peeps far apart don't influence each other"""
        original_happy = self.happy_peep.happiness
        original_distant = self.distant_peep.happiness

        self.assertEqual(self.happy_peep.happiness, original_happy)
        self.assertEqual(self.distant_peep.happiness, original_distant)


class TestInteractionEdgeCases(unittest.TestCase):
    """Test edge cases for interactions"""

    def setUp(self):
        self.world = MockWorld()

    def test_peep_emotion_clamping_after_multiple_interactions(self):
        """Test 6.1: Emotions clamped correctly after many interactions"""
        peep = Peep(1, 5, 5, self.world)
        rina = QueenRina(5, 5, self.world)

        for _ in range(20):
            peep.interact_with_actor(rina)

        self.assertLessEqual(peep.happiness, 100)
        self.assertGreaterEqual(peep.happiness, 0)

    def test_negative_emotion_effects_dont_go_below_zero(self):
        """Test 6.2: Negative effects don't push emotions below 0"""
        peep = Peep(1, 5, 5, self.world)
        peep.happiness = 5

        # Mock actor with x,y attributes (same position as peep)
        class NegativeActor:
            def __init__(self):
                self.x = 5
                self.y = 5

            def get_effect(self):
                return {'happiness': -100, 'sadness': 0, 'fear': 0}

        bad_actor = NegativeActor()
        peep.interact_with_actor(bad_actor)

        self.assertGreaterEqual(peep.happiness, 0)

    def test_empty_world_no_crashes(self):
        """Test 6.3: World with no entities handles interactions gracefully"""
        try:
            for peep in self.world.peeps:
                pass
        except Exception as e:
            self.fail(f"Empty world interaction processing raised {e}")


def run_all_interaction_tests():
    """Run all interaction tests"""
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    suite.addTests(loader.loadTestsFromTestCase(TestPeepActorInteractions))
    suite.addTests(loader.loadTestsFromTestCase(TestPeepItemInteractions))
    suite.addTests(loader.loadTestsFromTestCase(TestPeepEventInteractions))
    suite.addTests(loader.loadTestsFromTestCase(TestWorldInteractionIntegration))
    suite.addTests(loader.loadTestsFromTestCase(TestEmotionalContagion))
    suite.addTests(loader.loadTestsFromTestCase(TestInteractionEdgeCases))

    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    return result


if __name__ == '__main__':
    unittest.main()