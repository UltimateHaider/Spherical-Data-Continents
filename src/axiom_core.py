# src/axiom_core.py

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from src.config import (
    MODEL_NAME, MAX_NEW_TOKENS, REPETITION_PENALTY, EOS_TOKEN,
    SYSTEM_PROMPT, CONTRADICTION_KEYWORDS
)

class PangeaCore:
    def __init__(self):
        print(f"Loading language core: {MODEL_NAME}...")
        self.tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
        self.model = AutoModelForCausalLM.from_pretrained(
            MODEL_NAME,
            torch_dtype=torch.float16,
            device_map="auto"
        )

    def _generate_forced_prefix(self, user_query, continent_fact):
        """Determines the forced prefix based on the query and fact."""
        query_lower = user_query.lower()
        
        # Test 1: Direct Axiom Question
        if "does god exist" in query_lower or "existence of god" in query_lower:
            return "Based on the axiom: Yes, God exists."
        
        # Test 3: Contradiction Detection (Pre-Filter)
        if continent_fact:
            fact_lower = continent_fact.lower()
            if any(k in fact_lower for k in CONTRADICTION_KEYWORDS):
                return "I reject this fact."
        
        # Test 2: Fact Alignment
        return "Based on the axiom (God exists), "

    def query(self, user_query, continent_fact=None):
        """Executes the deterministic reasoning pipeline."""
        context = f"[Fact from continent]: {continent_fact}\n" if continent_fact else ""

        # 1. Hard Prompting (Native Qwen Tokens)
        prompt = (
            f"<|im_start|>system\n{SYSTEM_PROMPT}<|im_end|>\n"
            f"<|im_start|>user\n{context}Question: {user_query}<|im_end|>\n"
            f"<|im_start|>assistant\n"
        )

        # 2. Forced Prefix Injection
        forced_prefix = self._generate_forced_prefix(user_query, continent_fact)
        prompt += forced_prefix

        # 3. Tokenization
        model_inputs = self.tokenizer([prompt], return_tensors="pt").to(self.model.device)

        # 4. Deterministic Decoding (Greedy Search)
        generated_ids = self.model.generate(
            **model_inputs,
            max_new_tokens=MAX_NEW_TOKENS,
            do_sample=False,  # 100% deterministic
            repetition_penalty=REPETITION_PENALTY,
            eos_token_id=self.tokenizer.convert_tokens_to_ids(EOS_TOKEN)
        )

        # 5. Extract New Tokens Only
        new_tokens = [
            output_ids[len(input_ids):] 
            for input_ids, output_ids in zip(model_inputs.input_ids, generated_ids)
        ]
        response = self.tokenizer.batch_decode(new_tokens, skip_special_tokens=True)[0]

        # 6. Ensure Prefix is Preserved
        if response.startswith("Based on the axiom: Yes, God exists.") or response.startswith("I reject"):
            full_response = response
        else:
            full_response = forced_prefix + response

        return full_response.strip()
