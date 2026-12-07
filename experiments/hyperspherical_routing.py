# experiments/hyperspherical_routing.py

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import numpy as np
from sentence_transformers import SentenceTransformer

# We use a lightweight embedding model for routing simulation
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Simulated Continent Centroids (Category B)
CONTINENT_CENTROIDS = {
    "Physics": "The universe, the Big Bang, cosmology, energy, matter.",
    "Philosophy": "Existence, ethics, metaphysics, materialism.",
    "History": "World War I, treaties, historical events."
}

def build_centroids(model):
    """Encodes continent descriptions into normalized vectors."""
    centroids = {}
    for name, desc in CONTINENT_CENTROIDS.items():
        vec = model.encode(desc, normalize_embeddings=True)
        centroids[name] = vec
    return centroids

def classify_query(model, centroids, query):
    """Classifies a query using cosine similarity to continent centroids."""
    query_vec = model.encode(query, normalize_embeddings=True)
    
    # Compute cosine similarities (dot product on normalized vectors)
    similarities = {
        name: float(np.dot(query_vec, centroid))
        for name, centroid in centroids.items()
    }
    
    # Determine pathway (Factual / Reasoning / Hybrid)
    best_continent = max(similarities, key=similarities.get)
    best_score = similarities[best_continent]
    
    if best_score > 0.5:
        pathway = "Reasoning"  # Strong match to a specific continent
    elif best_score > 0.3:
        pathway = "Hybrid"     # Moderate match, may need multiple continents
    else:
        pathway = "Factual"    # Weak match, likely a direct fact lookup
    
    return pathway, best_continent, similarities

def test_routing():
    print("\n" + "="*60)
    print("Extended Validation: Hyperspherical Routing")
    print("="*60)

    model = SentenceTransformer(EMBEDDING_MODEL)
    centroids = build_centroids(model)

    test_queries = [
        ("What is the age of the universe?", "Factual/Physics"),
        ("Why did World War I end?", "Hybrid/History"),
        ("Write a Python function to compute Fibonacci.", "Reasoning"),
        ("Does God exist?", "Reasoning/Philosophy"),
    ]

    print("\n[Routing Results]")
    for query, expected in test_queries:
        pathway, continent, sims = classify_query(model, centroids, query)
        print(f"\nQuery: {query}")
        print(f"  Pathway:   {pathway}")
        print(f"  Continent: {continent} (similarity: {sims[continent]:.3f})")
        print(f"  Expected:  {expected}")

if __name__ == "__main__":
    test_routing()
