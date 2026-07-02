import random


class Actor:
    """Base class for moving entities"""

    def __init__(self, x, y, world):
        self.x = x
        self.y = y
        self.world = world

    def move(self):
        """Move randomly"""
        dx = random.choice([-1, 0, 1])
        dy = random.choice([-1, 0, 1])
        new_x = self.x + dx
        new_y = self.y + dy

        if 0 <= new_x < self.world.width and 0 <= new_y < self.world.height:
            self.x = new_x
            self.y = new_y


class QueenRina(Actor):
    """Happiness booster actor"""

    def get_effect(self):
        return {'happiness': 15, 'sadness': -5, 'fear': -5}

    def get_symbol(self):
        return '👸'  # Queen emoji

    def get_color(self):
        return 'gold'


class Puppy(Actor):
    """Joy spreader"""

    def get_effect(self):
        return {'happiness': 10, 'sadness': -3, 'fear': -2}

    def get_symbol(self):
        return '🐕'

    def get_color(self):
        return 'brown'