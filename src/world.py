import random
import numpy as np
from src.peep import Peep
from src.actor import QueenRina, Puppy
from src.item import Flower, Bench
from src.event import RainEvent, FestivalEvent


class World:
    """Main simulation world"""

    def __init__(self, width=20, height=20):
        self.width = width
        self.height = height
        self.peeps = []
        self.actors = []
        self.items = []
        self.events = []
        self.time_step = 0
        self.history = {
            'avg_happiness': [],
            'avg_sadness': [],
            'avg_fear': [],
            'time': []
        }

    def add_peep(self, peep):
        self.peeps.append(peep)

    def add_actor(self, actor):
        self.actors.append(actor)

    def add_item(self, item):
        self.items.append(item)

    def add_event(self, event):
        self.events.append(event)

    def step(self):
        """Advance simulation by one time step"""
        self.time_step += 1

        # Update all entities
        for peep in self.peeps:
            peep.move()
            peep.update_emotions()

        for actor in self.actors:
            actor.move()

        # Update events
        for event in self.events:
            event.update()
            # Randomly trigger events
            if random.random() < 0.05 and not event.active:
                event.trigger()

        # Process interactions (peeps with actors)
        for peep in self.peeps:
            for actor in self.actors:
                if peep.x == actor.x and peep.y == actor.y:
                    peep.interact_with_actor(actor)

        # Process interactions (peeps with items)
        for peep in self.peeps:
            for item in self.items:
                if peep.x == item.x and peep.y == item.y and not item.is_collected:
                    peep.happiness += item.get_effect()['happiness']
                    item.is_collected = True  # Item disappears after use

        # Process events
        for event in self.events:
            if event.active:
                for peep in self.peeps:
                    event.get_effect(peep)

        # Record statistics
        self.record_stats()

    def record_stats(self):
        """Record average emotions for analysis"""
        if len(self.peeps) > 0:
            avg_h = sum(p.happiness for p in self.peeps) / len(self.peeps)
            avg_s = sum(p.sadness for p in self.peeps) / len(self.peeps)
            avg_f = sum(p.fear for p in self.peeps) / len(self.peeps)

            self.history['avg_happiness'].append(avg_h)
            self.history['avg_sadness'].append(avg_s)
            self.history['avg_fear'].append(avg_f)
            self.history['time'].append(self.time_step)

    def run(self, steps=100, visualize=True):
        """Run simulation for specified steps"""
        if visualize:
            from src.visualisation import Visualisation
            viz = Visualisation(self)
            viz.animate(steps)
        else:
            for _ in range(steps):
                self.step()
        return self.history