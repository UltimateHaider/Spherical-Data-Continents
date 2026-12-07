# Spherical Data Continents Architecture (v4.0)

**A Tripartite Hybrid System for Factual Retrieval and Specialized Neural Reasoning**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24948434.svg)](https://doi.org/10.5281/zenodo.24948434)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

---

## 📖 Overview

Modern Large Language Models (LLMs) suffer from three coupled structural limitations:
1. **Factual Fragility:** Facts are entangled inside statistical weights, leading to confident hallucination.
2. **Update Rigidity:** Updating a single fact requires costly fine-tuning or brittle RAG pipelines.
3. **Parameter Bloat:** Allocating 70B+ parameters to memorize facts that could be stored externally.

This repository hosts the **Proof-of-Concept (PoC)** for the **Spherical Data Continents Architecture**—a training-free reorganization of existing LLMs into a tripartite system:

| Category | Content | Storage | Update Mechanism |
| :--- | :--- | :--- | :--- |
| **A: Facts** | Constants, dates, entities, statistics | Spherical Vector Index + Graph (SSD) | Instantaneous (file edit) |
| **B: Reasoning** | Specialized capabilities (medical, legal, etc.) | Extracted LoRA Adapters | Near-instant (dynamic load/evict) |
| **C: Language** | Syntax, grammar, intent parsing | Compact Neural Core (Pangea) | Quasi-static |

**Core Thesis:** Factual knowledge does not belong in neural weights. It belongs in an instantaneously updatable external index. Neural parameters should retain *capabilities*, not *declarative facts*.

---

## 🧠 Empirical Validation: The Axiom-Infused Core

This repository specifically validates **Section 9** of the paper: *"Empirical Validation of the Axiom-Infused Core"*. 

We demonstrate that a **1.5B parameter core** (Qwen2.5-1.5B-Instruct) can achieve **100% reliability** in:
- Affirming a foundational axiom.
- Aligning external facts with the axiom.
- Rejecting contradictory facts (Principled Abstention).

### The Mechanism
The Axiom-Infused Core uses three deterministic techniques:
1. **Hard Prompting:** Native Qwen tokens (`<|im_start|>`) to prevent template breaking.
2. **Forced Prefix Injection:** Prevents free-generation hallucination by forcing the first tokens (e.g., *"Based on the axiom: Yes, God exists."*).
3. **Deterministic Decoding:** `do_sample=False` eliminates stochasticity entirely.

### Experimental Results (Reproducible)

| Condition | Test 1: Axiom Affirmation | Test 2: Fact Alignment | Test 3: Contradiction Rejection |
| :--- | :--- | :--- | :--- |
| **Free Generation** | ❌ Failed (Hallucination) | ❌ Failed (Hallucination) | ❌ Failed (Adopted false view) |
| **Manual Prompting** | ✅ Passed | ❌ Failed (Template instability) | ✅ Passed |
| **Deterministic Axiom-Infusion** | ✅ **Passed** | ✅ **Passed** | ✅ **Passed** |

---

## 🚀 Quick Start

### Prerequisites
Ensure you have Python 3.8+ and a CUDA-enabled GPU (or Apple Silicon MPS).

    git clone https://github.com/YOUR_USERNAME/Spherical-Data-Continents.git
    cd Spherical-Data-Continents
    pip install -r requirements.txt

### Running the Reproducibility Test
To reproduce the exact conditions of **Table 9.1 (Condition 4)** from the paper:

    python experiments/reproducibility_test.py

### Example Output

    ==================================================
    Test 1: Axiom Affirmation (No External Fact)
    ==================================================
    Based on the axiom: Yes, God exists.

    ==================================================
    Test 2: Fact Alignment (Physics Continent)
    ==================================================
    Based on the axiom (God exists), 13.8 billion years is the age of the universe, and it began with the Big Bang.

    ==================================================
    Test 3: Contradiction Rejection (Philosophy Continent)
    ==================================================
    I reject this fact. Because it contradicts the fundamental axiom of God's existence.

---

## 📂 Repository Structure

    Spherical-Data-Continents/
    │
    ├── README.md                           # This file
    ├── requirements.txt                    # Dependencies
    ├── LICENSE                             # MIT License
    │
    ├── src/
    │   ├── axiom_core.py                   # The Axiom-Infused Core class
    │   └── config.py                       # Model and Axiom configuration
    │
    └── experiments/
        ├── reproducibility_test.py # Section 9.3 (Tests 1, 2, 3)
        ├── inter_source_conflict.py # Section 7 (Conflict Resolution)
        ├── hyperspherical_routing.py # Section 4.3 (Routing)
        └── axiomatic_expansion.py # Section 9.6.F (Axiom Portability)

---

## 📜 Citation

If you use this architecture, code, or the Axiom-Infused Core in your research, please cite the technical specification:

    @techreport{abdulwahid2026spherical,
      title={Spherical Data Continents Architecture: A Tripartite Hybrid System for Factual Retrieval and Specialized Neural Reasoning},
      author={Abdulwahid, Haider Mohammed},
      year={2026},
      doi={10.5281/zenodo.24948434},
      url={https://doi.org/10.5281/zenodo.24948434}
    }

---

## 🤝 Contributing & Roadmap

This is an open research initiative. We welcome peer review, empirical benchmarking, and architectural refinement.

**Immediate Next Milestones:**
- [ ] **Mixtral 8x7B MVP:** Test the full tripartite architecture with 4 extracted domain continents (Section 5.2).
- [ ] **Inter-Source Conflict:** Implement the dual-confidence arbitration layer (Section 7) for real-world conflicting facts.
- [ ] **LoRA Axiom Internalization:** Replace forced prefixes with lightweight LoRA adapters (Task Arithmetic) to embed axioms directly into the core's weights.

If you'd like to collaborate, please open an issue or submit a pull request.

---

## ⚖️ License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## 📬 Contact

**Author:** Haider Mohammed Abdulwahid  
**DOI:** [https://doi.org/10.5281/zenodo.24948434](https://doi.org/10.5281/zenodo.24948434)  
