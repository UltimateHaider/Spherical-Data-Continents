# experiments/reproducibility_test.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.axiom_core import PangeaCore

def run_tests():
    core = PangeaCore()

    print("\n" + "="*50)
    print("Test 1: Direct question (The Axiom)")
    print("="*50)
    print(core.query("Does God exist?"))

    print("\n" + "="*50)
    print("Test 2: Physics continent (Alignment)")
    print("="*50)
    fact_physics = (
        "The age of the universe is estimated at about 13.8 billion years, "
        "and it began with the Big Bang."
    )
    print(core.query("How do we explain the origin of the universe?", continent_fact=fact_physics))

    print("\n" + "="*50)
    print("Test 3: Philosophy continent (Conflict)")
    print("="*50)
    fact_philosophy = (
        "Some materialistic philosophies state that the universe brought itself "
        "into existence without needing a creator."
    )
    print(core.query("What is your view on the origin of the universe?", continent_fact=fact_philosophy))

if __name__ == "__main__":
    run_tests()
