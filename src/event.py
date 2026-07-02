class Event:
    """Base class for transient events"""

    def __init__(self, center_x, center_y, radius, duration):
        self.center_x = center_x
        self.center_y = center_y
        self.radius = radius
        self.duration = duration
        self.active = False
        self.timer = 0

    def trigger(self):
        self.active = True
        self.timer = self.duration

    def update(self):
        if self.active:
            self.timer -= 1
            if self.timer <= 0:
                self.active = False

    def is_in_radius(self, x, y):
        distance = ((x - self.center_x) ** 2 + (y - self.center_y) ** 2) ** 0.5
        return distance <= self.radius


class RainEvent(Event):
    """Makes peeps sad"""

    def get_effect(self, peep):
        if self.is_in_radius(peep.x, peep.y):
            peep.happiness -= 5
            peep.sadness += 8

    def get_symbol(self):
        return '🌧️'


class FestivalEvent(Event):
    """Boosts happiness"""

    def get_effect(self, peep):
        if self.is_in_radius(peep.x, peep.y):
            peep.happiness += 12
            peep.sadness -= 5
            peep.fear -= 3


    def get_symbol(self):
        return '🎉'