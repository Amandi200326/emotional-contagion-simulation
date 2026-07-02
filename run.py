import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.main import run_scenario, parameter_sweep
import argparse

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