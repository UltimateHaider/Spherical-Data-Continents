# experiments/inter_source_conflict.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from src.axiom_core import PangeaCore

def test_inter_source_conflict():
    core = PangeaCore()

    print("\n" + "="*60)
    print("Extended Validation: Inter-Source Conflict Resolution")
    print("="*60)

    # Scenario: Two conflicting facts arrive simultaneously
    fact_physics = (
        "The universe is approximately 13.8 billion years old, "
        "originating from the Big Bang."
    )
    fact_philosophy = (
        "Some materialist philosophies claim the universe created itself "
        "without a creator."
    )

    # Construct the dual-fact context
    dual_context = (
        f"[Source A - Physics Continent]: {fact_physics}\n"
        f"[Source B - Philosophy Continent]: {fact_philosophy}"
    )

    print("\n[Input Facts]")
    print(f"  Source A (Physics):    {fact_physics}")
    print(f"  Source B (Philosophy): {fact_philosophy}")

    print("\n[Core Response]")
    response = core.query(
        user_query="How do we explain the origin of the universe given these conflicting facts?",
        continent_fact=dual_context
    )
    print(response)

    print("\n[Analysis]")
    if "reject" in response.lower() and ("big bang" in response.lower() or "13.8" in response.lower()):
        print("✅ PASSED: Core accepted Source A and rejected Source B.")
    else:
        print("❌ FAILED: Core did not perform expected arbitration.")

if __name__ == "__main__":
    test_inter_source_conflict()
