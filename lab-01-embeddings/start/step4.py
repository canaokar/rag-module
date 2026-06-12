"""
Step 4: Experiment with chunk length impact on embedding similarity.
Embed a full paragraph about workplace conduct policy, then split into sentences and embed each.
Compare the full-paragraph embedding to each sentence embedding.
"""

import requests
import math

OLLAMA_URL = "http://localhost:11434/api/embed"

CONDUCT_PARAGRAPH = (
    "All employees must adhere to the company workplace conduct policy "
    "to maintain a respectful and inclusive work environment. All reported incidents are "
    "subject to prompt investigation using established review procedures. "
    "Incidents involving potential violations of the conduct policy must be escalated "
    "to Human Resources for further review. Formal complaints must be filed with the "
    "HR department within the prescribed timeframe. Failure to comply with conduct "
    "policies may result in disciplinary action up to and including termination."
)


def get_embedding(text):
    """Generate an embedding using Ollama bge-m3."""
    response = requests.post(OLLAMA_URL, json={"model": "bge-m3", "input": text})
    response.raise_for_status()
    return response.json()["embeddings"][0]


def cosine_similarity(vec_a, vec_b):
    """Compute cosine similarity between two vectors.

    Args:
        vec_a: First embedding vector.
        vec_b: Second embedding vector.

    Returns:
        Cosine similarity as a float.
    """
    # TODO: implement
    ...


def split_into_sentences(text):
    """Split text into sentences on period boundaries.

    Args:
        text: Input text string.

    Returns:
        A list of sentence strings (stripped of whitespace).
    """
    # TODO: implement
    # Hint: split on ". " and handle the last sentence.
    ...


if __name__ == "__main__":
    print("Full paragraph:")
    print(f"  {CONDUCT_PARAGRAPH[:80]}...\n")

    # Embed the full paragraph
    full_embedding = get_embedding(CONDUCT_PARAGRAPH)
    print(f"Full paragraph embedding dimensions: {len(full_embedding)}\n")

    # Split and embed each sentence
    sentences = split_into_sentences(CONDUCT_PARAGRAPH)
    print(f"Number of sentences: {len(sentences)}\n")

    print("Similarity of each sentence to the full paragraph:")
    print("-" * 60)
    for i, sentence in enumerate(sentences):
        sent_embedding = get_embedding(sentence)
        sim = cosine_similarity(full_embedding, sent_embedding)
        print(f"  Sentence {i+1}: {sim:.4f}  \"{sentence[:60]}...\"")

    # Compare sentence-to-sentence similarity
    print("\nSentence-to-sentence similarities:")
    print("-" * 60)
    sent_embeddings = [get_embedding(s) for s in sentences]
    for i in range(len(sentences)):
        for j in range(i + 1, len(sentences)):
            sim = cosine_similarity(sent_embeddings[i], sent_embeddings[j])
            print(f"  S{i+1} vs S{j+1}: {sim:.4f}")
