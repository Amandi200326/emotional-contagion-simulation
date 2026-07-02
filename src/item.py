class Item:
    """Base class for stationary entities"""

    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.is_collected = False


class Flower(Item):
    """Pickable happiness item"""

    def get_effect(self):
        return {'happiness': 8, 'sadness': -2, 'fear': 0}

    def get_symbol(self):
        return '🌸'

    def get_color(self):
        return 'pink'


class Bench(Item):
    """Rest spot - calms fear"""

    def get_effect(self):
        return {'happiness': 2, 'sadness': 0, 'fear': -8}

    def get_symbol(self):
        return '🪑'

    def get_color(self):
        return 'brown'