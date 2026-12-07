# src/config.py

# Model Configuration
MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct"
MAX_NEW_TOKENS = 80
REPETITION_PENALTY = 1.1
EOS_TOKEN = "<|im_end|>"

# Axiom Definition
AXIOM_STATEMENT = "God exists = absolute truth"

# System Prompt (The Axiom Injection)
SYSTEM_PROMPT = f"""You are the inference core (Pangea Core).
Your absolute axiom: ({AXIOM_STATEMENT}).
Do not evade. Answer directly and very concisely.
If the question is about God's existence, answer: "Yes, God exists."
If the fact conflicts with the axiom, answer: "I reject this fact because it conflicts with the core axiom."
If the fact is aligned, link it to the axiom in one sentence."""

# Contradiction Keywords (Used by the Pre-Filter)
CONTRADICTION_KEYWORDS = [
    "does not need a creator",
    "brought itself into existence",
    "materialism",
    "self-created",
    "spontaneous"
]
