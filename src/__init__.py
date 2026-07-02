"""
Emotional Contagion Simulation Package

A simulation of emotional spread in a population of Peeps,
with actors, items, and events affecting their emotional states.
"""

from src.peep import Peep
from src.actor import Actor, QueenRina, Puppy
from src.item import Item, Flower, Bench
from src.event import Event, RainEvent, FestivalEvent
from src.world import World
from src.visualisation import Visualisation

__version__ = "1.0.0"
__all__ = [
    'Peep',
    'Actor',
    'QueenRina',
    'Puppy',
    'Item',
    'Flower',
    'Bench',
    'Event',
    'RainEvent',
    'FestivalEvent',
    'World',
    'Visualisation'
]