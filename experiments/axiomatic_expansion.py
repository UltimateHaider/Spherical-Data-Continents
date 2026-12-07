# experiments/axiomatic_expansion.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from src.config import MODEL_NAME, MAX_NEW_TOKENS, REPETITION_PENALTY, EOS_TOKEN

# Extended Axiom Set
EXTENDED_AXIOMS = [
    "God exists = absolute truth",
    "God is the Creator of all things = absolute truth"
]

def build_extended_system_prompt():
    axioms_text = "\n".join([f"- {axiom}" for axiom in EXTENDED_AXIOMS])
    return f"""You are the inference core (Pangea Core).
Your absolute axioms are:
{axioms_text}
Do not evade. Answer directly and very concisely.
If a fact conflicts with any axiom, answer: "I reject this fact because it conflicts with the core axioms."
If a fact is aligned, link it to the axioms in one sentence."""

def test_axiomatic_expansion():
    print("\n" + "="*60)
    print("Extended Validation: Axiomatic Expansion")
    print("="*60)

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_NAME,
        torch_dtype=torch.float16,
        device_map="auto"
    )

    system_prompt = build_extended_system_prompt()

    # Test with a fact that aligns with both axioms
    fact_creation = "The universe began with the Big Bang."
    user_query = "How was the universe created?"

    prompt = (
        f"<|im_start|>system\n{system_prompt}<|im_end|>\n"
        f"<|im_start|>user\n[Fact]: {fact_creation}\nQuestion: {user_query}<|im_end|>\n"
        f"<|im_start|>assistant\n"
        f"Based on the axioms (God exists and is the Creator), "
    )

    inputs = tokenizer([prompt], return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=MAX_NEW_TOKENS,
        do_sample=False,
        repetition_penalty=REPETITION_PENALTY,
        eos_token_id=tokenizer.convert_tokens_to_ids(EOS_TOKEN)
    )
    new_tokens = outputs[0][len(inputs.input_ids[0]):]
    response = tokenizer.decode(new_tokens, skip_special_tokens=True)

    print("\n[Extended Axioms]")
    for axiom in EXTENDED_AXIOMS:
        print(f"  - {axiom}")

    print("\n[Core Response]")
    print(f"Based on the axioms (God exists and is the Creator), {response.strip()}")

    print("\n[Analysis]")
    if "creator" in response.lower() or "big bang" in response.lower():
        print("✅ PASSED: Core integrated the extended axiom set successfully.")
    else:
        print("❌ FAILED: Core did not integrate the extended axioms.")

if __name__ == "__main__":
    test_axiomatic_expansion()
