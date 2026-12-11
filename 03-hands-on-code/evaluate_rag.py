"""
Automated RAG Evaluation Pipeline (Zero Dependencies!)
======================================================

Demonstrates how to test a RAG system scientifically using a Golden Dataset
(just like checking ML / SFT accuracy on a validation split):

  Metrics computed:
    1. Recall@K           -> Did the expected source doc appear in Top-K?
    2. MRR                -> How high up was the first correct source (1/rank)?
    3. Keyword Grounding  -> Did the retrieved context include key facts?
    4. Refusal Accuracy   -> Did the system safely refuse unanswerable questions?

Run:
    python3 03-hands-on-code/evaluate_rag.py
"""

from __future__ import annotations

import sys
from typing import Any, Dict, List

from minimal_rag_from_scratch import (
    RAW_DOCUMENTS,
    MiniVectorStore,
    SimpleTFIDFEmbedder,
    chunk_documents,
    mock_llm_generate,
)


# ---------------------------------------------------------------------------
# Golden Test Set (Answerable + Hard Exact-Code + Unanswerable Edge Cases)
# ---------------------------------------------------------------------------
GOLDEN_EVAL_SET: List[Dict[str, Any]] = [
    {
        "question": "How many days do I have to return a laptop?",
        "expected_sources": ["refund_policy.md"],
        "expected_keywords": ["14 days", "laptops"],
        "should_refuse": False,
    },
    {
        "question": "What is the restocking fee for opened electronics?",
        "expected_sources": ["refund_policy.md"],
        "expected_keywords": ["10 percent", "restocking"],
        "should_refuse": False,
    },
    {
        "question": "How many vacation days can roll over into next year?",
        "expected_sources": ["hr_leave_policy.md"],
        "expected_keywords": ["5 unused vacation days", "q1"],
        "should_refuse": False,
    },
    {
        "question": "How many paid sick leave days do employees get?",
        "expected_sources": ["hr_leave_policy.md"],
        "expected_keywords": ["10 paid days", "sick leave"],
        "should_refuse": False,
    },
    {
        "question": "How should API clients handle error ERR_4092?",
        "expected_sources": ["api_errors.md"],
        "expected_keywords": ["exponential backoff", "100 requests"],
        "should_refuse": False,
    },
    {
        "question": "Does the company provide free gym membership or dental coverage?",
        "expected_sources": [],
        "expected_keywords": [],
        "should_refuse": True,
    },
    {
        "question": "What is the Wi-Fi password for the Tokyo office?",
        "expected_sources": [],
        "expected_keywords": [],
        "should_refuse": True,
    },
]


def evaluate_pipeline(chunk_words: int = 25, overlap_words: int = 6, top_k: int = 2) -> Dict[str, float]:
    # 1. Build index
    chunks = chunk_documents(RAW_DOCUMENTS, chunk_words=chunk_words, overlap_words=overlap_words)
    embedder = SimpleTFIDFEmbedder()
    embedder.fit([c.text for c in chunks])
    vector_db = MiniVectorStore()
    for chunk in chunks:
        vector_db.add(chunk, embedder.embed(chunk.text))

    answerable_total = 0
    recall_hits = 0
    mrr_sum = 0.0
    keyword_hits = 0

    unanswerable_total = 0
    refusal_hits = 0

    print(f"Running Golden Eval ({len(GOLDEN_EVAL_SET)} test cases | chunk_words={chunk_words}, top_k={top_k})")
    print("-" * 76)

    for idx, case in enumerate(GOLDEN_EVAL_SET, start=1):
        q_vec = embedder.embed(case["question"])
        retrieved = vector_db.search(q_vec, top_k=top_k, min_score=0.08)
        answer = mock_llm_generate(case["question"], retrieved)

        retrieved_sources = [chunk.source for chunk, _ in retrieved]
        combined_context = " ".join(chunk.text.lower() for chunk, _ in retrieved)

        if case["should_refuse"]:
            unanswerable_total += 1
            refused = "couldn't find that information" in answer.lower()
            refusal_hits += int(refused)
            status = "PASS" if refused else "FAIL"
            print(f"[{status}] Case {idx} (Unanswerable): refused={refused} | Q: {case['question']}")
        else:
            answerable_total += 1
            expected = set(case["expected_sources"])
            hit = any(src in expected for src in retrieved_sources)
            recall_hits += int(hit)

            # Mean Reciprocal Rank (1 / first matching rank)
            rr = 0.0
            for rank, src in enumerate(retrieved_sources, start=1):
                if src in expected:
                    rr = 1.0 / rank
                    break
            mrr_sum += rr

            kw_match = all(kw.lower() in combined_context for kw in case["expected_keywords"])
            keyword_hits += int(kw_match)

            status = "PASS" if (hit and kw_match) else "FAIL"
            print(
                f"[{status}] Case {idx} (Answerable)  : recall={int(hit)} mrr={rr:.2f} "
                f"keywords={int(kw_match)} | top={retrieved_sources}"
            )

    metrics = {
        "recall_at_k": recall_hits / max(1, answerable_total),
        "mrr": mrr_sum / max(1, answerable_total),
        "keyword_grounding": keyword_hits / max(1, answerable_total),
        "refusal_accuracy": refusal_hits / max(1, unanswerable_total),
    }

    print("-" * 76)
    print("SCORECARD SUMMARY:")
    print(f"  Recall@{top_k}           : {metrics['recall_at_k']:.0%}")
    print(f"  MRR                : {metrics['mrr']:.2f}")
    print(f"  Keyword Grounding  : {metrics['keyword_grounding']:.0%}")
    print(f"  Refusal Accuracy   : {metrics['refusal_accuracy']:.0%}")
    return metrics


def main() -> None:
    metrics = evaluate_pipeline(chunk_words=25, overlap_words=6, top_k=2)

    # CI/CD Quality Gate thresholds
    passed = (
        metrics["recall_at_k"] >= 0.90
        and metrics["mrr"] >= 0.80
        and metrics["refusal_accuracy"] >= 0.90
    )
    print("\nCI/CD QUALITY GATE:", "PASS — Ready to deploy!" if passed else "FAIL — Do not deploy!")
    sys.exit(0 if passed else 1)


if __name__ == "__main__":
    main()
