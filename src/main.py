import sys
import json
import argparse
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.world import World
from src.peep import Peep
from src.actor import QueenRina, Puppy
from src.item import Flower, Bench
from src.event import RainEvent, FestivalEvent


def run_scenario(config_file=None, num_peeps=20, steps=100, headless=False):
    """Run simulation with given parameters"""

    world = World(width=25, height=25)

    # Add peeps
    for i in range(num_peeps):
        x = (i * 3) % world.width
        y = ((i * 3) // world.width) % world.height
        peep = Peep(i, x, y, world)
        world.add_peep(peep)

    # Add actors
    world.add_actor(QueenRina(5, 5, world))
    world.add_actor(Puppy(10, 10, world))
    world.add_actor(Puppy(15, 15, world))  # Second puppy

    # Add items
    world.add_item(Flower(3, 3))
    world.add_item(Flower(8, 8))
    world.add_item(Flower(12, 12))
    world.add_item(Flower(18, 18))
    world.add_item(Bench(20, 5))
    world.add_item(Bench(5, 20))

    # Add events
    world.add_event(RainEvent(12, 12, radius=5, duration=10))
    world.add_event(FestivalEvent(8, 8, radius=8, duration=15))
    world.add_event(FestivalEvent(18, 18, radius=6, duration=12))

    # Run simulation
    if headless:
        history = world.run(steps=steps, visualize=False)
        return history
    else:
        history = world.run(steps=steps, visualize=True)
        return history


def parameter_sweep():
    """Run multiple simulations with varying parameters"""
    results = {}

    peep_counts = [10, 25, 50, 100]

    for count in peep_counts:
        print(f"Running simulation with {count} peeps...")
        history = run_scenario(num_peeps=count, steps=50, headless=True)
        results[count] = history

    # Plot comparison
    import matplotlib.pyplot as plt
    plt.figure(figsize=(12, 6))

    for count, history in results.items():
        if history['time']:
            plt.plot(history['time'], history['avg_happiness'],
                     label=f'{count} peeps', linewidth=2)

    plt.xlabel('Time Steps')
    plt.ylabel('Average Happiness')
    plt.title('Effect of Population Size on Average Happiness')
    plt.legend()
    plt.grid(True, alpha=0.3)

    # Create outputs directory if it doesn't exist
    os.makedirs('outputs', exist_ok=True)
    plt.savefig('outputs/parameter_sweep.png')
    plt.show()

    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Emotional Contagion Simulation')
    parser.add_argument('--peeps', type=int, default=20, help='Number of peeps')
    parser.add_argument('--steps', type=int, default=100, help='Simulation steps')
    parser.add_argument('--headless', action='store_true', help='Run without visualization')
    parser.add_argument('--sweep', action='store_true', help='Run parameter sweep')

    args = parser.parse_args()

    if args.sweep:
        parameter_sweep()
    else:
        run_scenario(num_peeps=args.peeps, steps=args.steps, headless=args.headless)