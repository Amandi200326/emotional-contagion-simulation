import random
import numpy as np


class Peep:
    """Represents a person with emotional states"""

    def __init__(self, peep_id, x, y, world):
        self.id = peep_id
        self.x = x
        self.y = y
        self.world = world

        # Emotions (range 0-100)
        self.happiness = random.uniform(40, 60)
        self.sadness = random.uniform(40, 60)
        self.fear = random.uniform(40, 60)

        # Recovery rates (how fast emotions return to baseline)
        self.recovery_rate_h = 0.05
        self.recovery_rate_s = 0.05
        self.recovery_rate_f = 0.05

        # Movement properties
        self.speed = 1

    def update_emotions(self):
        """Decay emotions toward baseline (50)"""
        self.happiness += (50 - self.happiness) * self.recovery_rate_h
        self.sadness += (50 - self.sadness) * self.recovery_rate_s
        self.fear += (50 - self.fear) * self.recovery_rate_f

        # Clamp values
        self._clamp_emotions()

    def _clamp_emotions(self):
        """Clamp emotions to 0-100 range"""
        self.happiness = max(0, min(100, self.happiness))
        self.sadness = max(0, min(100, self.sadness))
        self.fear = max(0, min(100, self.fear))

    def move(self):
        """Move randomly to adjacent cell"""
        dx = random.choice([-1, 0, 1])
        dy = random.choice([-1, 0, 1])
        new_x = self.x + dx
        new_y = self.y + dy

        # Check bounds
        if 0 <= new_x < self.world.width and 0 <= new_y < self.world.height:
            self.x = new_x
            self.y = new_y

    def interact_with_actor(self, actor):
        """Peep reacts to an actor (only if same position)"""
        # Check if actor has position attributes (for real actors)
        # Mock actors in tests might not have x,y attributes
        if hasattr(actor, 'x') and hasattr(actor, 'y'):
            # Only interact if in the same cell
            if self.x != actor.x or self.y != actor.y:
                return  # No effect if not same position

        # Get effect (works for both real and mock actors)
        try:
            effect = actor.get_effect()
        except AttributeError:
            return  # Actor doesn't have get_effect method

        self.happiness += effect.get('happiness', 0)
        self.sadness += effect.get('sadness', 0)
        self.fear += effect.get('fear', 0)
        self._clamp_emotions()

    def interact_with_item(self, item):
        """Peep interacts with an item (only if same position and not collected)"""
        # Check if item has position attributes
        if hasattr(item, 'x') and hasattr(item, 'y'):
            if self.x != item.x or self.y != item.y:
                return False  # No interaction

        # Check if item is collected
        if hasattr(item, 'is_collected') and item.is_collected:
            return False  # Already collected

        # Get effect
        try:
            effect = item.get_effect()
        except AttributeError:
            return False

        self.happiness += effect.get('happiness', 0)
        self.sadness += effect.get('sadness', 0)
        self.fear += effect.get('fear', 0)
        self._clamp_emotions()

        # Mark item as collected if it's collectable
        if hasattr(item, 'is_collected'):
            item.is_collected = True

        return True

    def get_color(self):
        """Return color based on dominant emotion"""
        if self.happiness > 70:
            return 'yellow'
        elif self.sadness > 70:
            return 'blue'
        elif self.fear > 70:
            return 'purple'
        else:
            return 'green'

    def get_emotion_state(self):
        """Return current emotional state string"""
        emotions = {
            'happiness': round(self.happiness, 1),
            'sadness': round(self.sadness, 1),
            'fear': round(self.fear, 1)
        }
        return emotions