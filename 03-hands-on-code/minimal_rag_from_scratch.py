"""
Minimal RAG Pipeline From Scratch (Zero External Dependencies!)
===============================================================

This script demonstrates EVERY step of a RAG system in pure Python so you can
see exactly how it works without black-box frameworks:

  Phase 1 (Offline Ingestion):
    1. Load raw documents with metadata
    2. Split documents into overlapping chunks
    3. Convert chunks into vectors (TF-IDF embeddings here; swap with OpenAI/BGE in prod)
    4. Store chunks + vectors in an in-memory Vector Store

  Phase 2 (Online Query):
    5. Convert user question into a vector (using the SAME vectorizer)
    6. Find Top-K most similar chunks using Cosine Similarity
    7. Build a grounded Augmented Prompt with citations
    8. Generate an answer (runs offline demo by default, or calls OpenAI if configured)

Run:
    python3 minimal_rag_from_scratch.py
"""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# 1. Sample Company Knowledge Base (Replace with your PDFs / Markdown / DB)
# ---------------------------------------------------------------------------
RAW_DOCUMENTS = [
    {
        "source": "refund_policy.md",
        "section": "Returns & Refunds",
        "text": (
            "Our December 2026 refund policy allows customers to return laptops "
            "and other electronics within 14 days of delivery in original packaging. "
            "Opened electronics incur a 10 percent restocking fee. "
            "Refunds are processed back to the original payment method within 5 business days."
        ),
    },
    {
        "source": "hr_leave_policy.md",
        "section": "Paid Time Off",
        "text": (
            "Full-time employees receive 20 paid vacation days per calendar year. "
            "Up to 5 unused vacation days can roll over into Q1 of the next calendar year. "
            "Sick leave is tracked separately and provides up to 10 paid days per year."
        ),
    },
    {
        "source": "api_errors.md",
        "section": "Troubleshooting",
        "text": (
            "Error code ERR_4092 indicates that the API rate limit of 100 requests per minute "
            "was exceeded. Clients should implement exponential backoff starting at 2 seconds "
            "and check the Retry-After HTTP response header."
        ),
    },
]


@dataclass
class Chunk:
    chunk_id: int
    source: str
    section: str
    text: str


# ---------------------------------------------------------------------------
# 2. Chunking With Overlap
# ---------------------------------------------------------------------------
def chunk_documents(
    documents: List[Dict[str, str]],
    chunk_words: int = 25,
    overlap_words: int = 6,
) -> List[Chunk]:
    """Split each document into overlapping word windows so context isn't cut in half."""
    chunks: List[Chunk] = []
    chunk_id = 0
    step = max(1, chunk_words - overlap_words)

    for doc in documents:
        words = doc["text"].split()
        for start in range(0, len(words), step):
            window = words[start : start + chunk_words]
            if not window:
                continue
            chunks.append(
                Chunk(
                    chunk_id=chunk_id,
                    source=doc["source"],
                    section=doc["section"],
                    text=" ".join(window),
                )
            )
            chunk_id += 1
            if start + chunk_words >= len(words):
                break
    return chunks


# ---------------------------------------------------------------------------
# 3. Simple Local Embedding Model (TF-IDF from scratch for learning)
#    In production, swap this class with OpenAI `text-embedding-3-small`
#    or HuggingFace `BAAI/bge-small-en-v1.5`!
# ---------------------------------------------------------------------------
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "for", "from",
    "how", "i", "in", "into", "is", "it", "many", "my", "of", "on", "or", "our",
    "per", "should", "that", "the", "to", "up", "was", "what", "with", "within",
}


def tokenize(text: str) -> List[str]:
    tokens = re.findall(r"[a-z0-9_]+", text.lower())
    return [t for t in tokens if t not in STOPWORDS]


class SimpleTFIDFEmbedder:
    """Turns text into numeric vectors using Term Frequency - Inverse Document Frequency."""

    def __init__(self) -> None:
        self.vocab: Dict[str, int] = {}
        self.idf: List[float] = []

    def fit(self, texts: List[str]) -> None:
        doc_freq: Counter[str] = Counter()
        for text in texts:
            unique_tokens = set(tokenize(text))
            for tok in unique_tokens:
                doc_freq[tok] += 1

        self.vocab = {word: idx for idx, word in enumerate(sorted(doc_freq.keys()))}
        num_docs = len(texts)
        self.idf = [0.0] * len(self.vocab)
        for word, idx in self.vocab.items():
            # Smooth IDF formula
            self.idf[idx] = math.log((1 + num_docs) / (1 + doc_freq[word])) + 1.0

    def embed(self, text: str) -> List[float]:
        tokens = tokenize(text)
        counts = Counter(tokens)
        vector = [0.0] * len(self.vocab)
        if not tokens:
            return vector
        for word, count in counts.items():
            if word in self.vocab:
                idx = self.vocab[word]
                tf = count / len(tokens)
                vector[idx] = tf * self.idf[idx]
        return vector


# ---------------------------------------------------------------------------
# 4. Cosine Similarity & Mini Vector Store
# ---------------------------------------------------------------------------
def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0
    return dot / (norm_a * norm_b)


class MiniVectorStore:
    """In-memory vector database storing (Chunk, vector) pairs."""

    def __init__(self) -> None:
        self.records: List[Tuple[Chunk, List[float]]] = []

    def add(self, chunk: Chunk, vector: List[float]) -> None:
        self.records.append((chunk, vector))

    def search(
        self, query_vector: List[float], top_k: int = 2, min_score: float = 0.05
    ) -> List[Tuple[Chunk, float]]:
        scored = [
            (chunk, cosine_similarity(query_vector, vec))
            for chunk, vec in self.records
        ]
        scored.sort(key=lambda item: item[1], reverse=True)
        return [(c, s) for c, s in scored[:top_k] if s >= min_score]


# ---------------------------------------------------------------------------
# 5. Prompt Augmentation (Grounding + Citation Rules)
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = """You are a helpful internal company assistant.
Rules:
1. Answer ONLY using the information inside <context>.
2. Do NOT guess or use outside knowledge.
3. If the answer is not in <context>, reply: "I couldn't find that information in the provided documents."
4. Cite the source filename in brackets, e.g., [refund_policy.md]."""


def build_augmented_prompt(question: str, retrieved: List[Tuple[Chunk, float]]) -> str:
    if not retrieved:
        context_block = "(No relevant documents found.)"
    else:
        lines = []
        for rank, (chunk, score) in enumerate(retrieved, start=1):
            lines.append(
                f"[Source {rank}: {chunk.source} | Section: {chunk.section} | Score: {score:.2f}]\n"
                f"{chunk.text}"
            )
        context_block = "\n\n".join(lines)

    return f"<context>\n{context_block}\n</context>\n\nQuestion: {question}"


# ---------------------------------------------------------------------------
# 6. Mock Grounded LLM Generator (Runs Offline!)
#    In production, send SYSTEM_PROMPT + augmented_prompt to OpenAI / Claude /
#    Gemini / local Ollama with temperature=0.0.
# ---------------------------------------------------------------------------
def mock_llm_generate(question: str, retrieved: List[Tuple[Chunk, float]]) -> str:
    if not retrieved:
        return "I couldn't find that information in the provided documents."

    top_chunk, score = retrieved[0]
    return (
        f"Based on [{top_chunk.source}] (similarity {score:.2f}): "
        f"{top_chunk.text}"
    )


# ---------------------------------------------------------------------------
# Main Demo: Run Both Phase 1 (Ingestion) and Phase 2 (Query)
# ---------------------------------------------------------------------------
def main() -> None:
    print("=" * 72)
    print("PHASE 1: OFFLINE INGESTION (Chunk -> Embed -> Store in Vector DB)")
    print("=" * 72)

    chunks = chunk_documents(RAW_DOCUMENTS, chunk_words=25, overlap_words=6)
    embedder = SimpleTFIDFEmbedder()
    embedder.fit([c.text for c in chunks])

    vector_db = MiniVectorStore()
    for chunk in chunks:
        vec = embedder.embed(chunk.text)
        vector_db.add(chunk, vec)

    print(f"Loaded {len(RAW_DOCUMENTS)} documents -> created {len(chunks)} overlapping chunks.")
    print(f"Vocabulary size (embedding dimensions): {len(embedder.vocab)}\n")

    print("=" * 72)
    print("PHASE 2: ONLINE QUERIES (Embed Query -> Search -> Augment -> Generate)")
    print("=" * 72)

    test_questions = [
        "How many days do I have to return a laptop?",
        "How many vacation days can roll over into next year?",
        "How do I fix error ERR_4092?",
        "Does the company provide free gym membership or dental coverage?",  # Not in docs -> should refuse!
    ]

    for idx, question in enumerate(test_questions, start=1):
        print(f"\n--- Query {idx}: {question}")

        # 1. Embed query with the EXACT SAME embedder
        q_vec = embedder.embed(question)

        # 2. Retrieve Top-2 closest chunks
        retrieved = vector_db.search(q_vec, top_k=2, min_score=0.08)
        print(f"Retrieved {len(retrieved)} matching chunk(s):")
        for chunk, score in retrieved:
            print(f"  - [{chunk.source}] (score={score:.2f}): {chunk.text[:75]}...")

        # 3. Build Grounded Prompt
        augmented_prompt = build_augmented_prompt(question, retrieved)

        # 4. Generate Grounded Answer
        answer = mock_llm_generate(question, retrieved)
        print(f"\nLLM Answer:\n  {answer}")

        if idx == 1:
            print("\n[Preview of Exact Prompt Sent to LLM for Query 1]")
            print("-" * 55)
            print(f"SYSTEM:\n{SYSTEM_PROMPT}\n")
            print(f"USER:\n{augmented_prompt}")
            print("-" * 55)


if __name__ == "__main__":
    main()
