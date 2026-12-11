# Chapter 4: Production RAG — Improving Accuracy & Evaluation

> **In Plain English (No Jargon):** Basic RAG works on simple questions, but real users ask messy questions (*"What about error code ERR_4092?"*). Production RAG upgrades the librarian to search by **both exact codes AND meaning** (*Hybrid Search*), double-check the best cards (*Reranking*), and grade the system like a strict teacher checking *(1) right cards? (2) no made-up facts? (3) helpful answer?*
>
> **Goal:** Upgrade from basic "toy RAG" to **production-grade RAG** (Hybrid Search, Reranking, Metadata Filtering, Query Rewriting) and evaluate accuracy scientifically using the **RAG Evaluation Triad**.

---

## 1. Advanced Retrieval & The RAG Triad (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Making RAG Production-Ready</h3>
      <ul>
        <li><strong>Query Rewriting:</strong> Turns vague follow-ups (<em>"Does it support SSO?"</em>) into clear standalone search queries.</li>
        <li><strong>Hybrid Search (BM25 + Vector):</strong> Combines exact keyword matching (<code>ERR_4092</code>, SKUs) with semantic meaning (<code>refund</code> ↔ <code>money back</code>) to fetch Top 20 candidates.</li>
        <li><strong>Reranker (Cross-Encoder):</strong> Reads <code>(Query + Chunk)</code> together to re-score the Top 20 and pick the sharpest <strong>Top 3–5</strong>.</li>
      </ul>
      <h4>Measuring Accuracy (The RAG Triad):</h4>
      <ol>
        <li><strong>Context Relevance:</strong> Did we retrieve the right chunks?</li>
        <li><strong>Faithfulness:</strong> Zero hallucinations beyond context?</li>
        <li><strong>Answer Relevance:</strong> Did we actually answer the user?</li>
      </ol>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/06-advanced-rag-and-eval.jpg" alt="Production RAG: Improving Accuracy and Evaluation" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Metadata Filtering (Freshness + Access Control)

Filter **during** vector search so stale docs and restricted files never leak into prompts:

```python
results = vector_db.search(
    query_vector=q_vec,
    filter={"department": "engineering", "year": 2026, "access_level": user.role},
    top_k=5,
)
```

---

## 3. Debugging RAG Failures Using Evaluation Metrics

A RAG system has **two halves** — evaluate **Retrieval** and **Generation** separately:

| Metric | What It Measures | If Low, Fix... |
| :--- | :--- | :--- |
| **Recall@K / Precision@K** | Are the ground-truth chunks inside your Top-K results? | Chunking size, embedding model, Hybrid Search |
| **Context Relevance** *(Query ↔ Context)* | Do retrieved chunks actually match the user's question? | Hybrid Search, Reranker, Metadata Filters, Query Rewriting |
| **Faithfulness** *(Context ↔ Answer)* | Is every claim supported by retrieved chunks (no hallucination)? | Stricter System Prompt, `temperature = 0.0`, stronger LLM |
| **Answer Relevance** *(Query ↔ Answer)* | Does the final output directly answer the user? | Prompt template, Top-K tuning |

> **Golden Debugging Rule:** **80% of RAG failures are Retrieval failures, not LLM failures!** Always inspect the retrieved Top-K chunks before blaming the LLM.

---

## 4. Quick Self-Check

1. Pure vector search fails on `"API error code 503-AX"`. What fixes it? *(**Hybrid Search** — adding BM25 keyword search.)*
2. Retrieved chunks have the right answer, yet the LLM still invented extra claims. Which Triad metric failed? *(**Faithfulness / Groundedness**.)*

---

[← Previous: Chapter 3 — Retrieval, Prompt Augmentation & Generation](./03-retrieval-augmentation-generation.md) | [Home](../README.md) | [Next: Part 3 — Real-World Document Parsing →](../04-production-and-nextgen-rag/01-document-parsing-pdfs-tables.md)
