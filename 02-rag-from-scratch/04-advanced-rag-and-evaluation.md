# Chapter 4: Improving Accuracy & Checking Quality

Basic RAG works great on clean demo questions, but real users ask messy follow-up questions and search for exact codes like `ERR_4092`. Here is how teams upgrade RAG for real users — and how they test it scientifically.

---

## 1. Making Search Smarter & Grading the Result (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Three Accuracy Upgrades</h3>
      <ul>
        <li><strong>Query Rewriting:</strong> Turns vague follow-up questions (<em>"Does it work offline?"</em>) into clear standalone questions (<em>"Does the mobile app work offline?"</em>) before searching.</li>
        <li><strong>Hybrid Search (Words + Meaning):</strong> Combines exact keyword search (<strong>BM25</strong> — great for error codes like <code>ERR_4092</code> and product IDs) with meaning search (<strong>Vector</strong> — great for synonyms like <em>refund</em> ↔ <em>money back</em>).</li>
        <li><strong>Reranking (Second Check):</strong> First grabs the top 20 candidate paragraphs quickly, then uses a careful reader (<em>cross-encoder reranker</em>) to pick only the sharpest <strong>Top 3–5</strong>.</li>
      </ul>
      <h4>Three Quality Checks (The RAG Triad):</h4>
      <ol>
        <li><strong>Context Relevance:</strong> Did search find the right paragraphs?</li>
        <li><strong>Faithfulness:</strong> Did the AI stick strictly to those paragraphs with zero made-up facts?</li>
        <li><strong>Answer Relevance:</strong> Did the reply actually answer what the user asked?</li>
      </ol>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/06-advanced-rag-and-eval.jpg" alt="Production RAG: Improving Accuracy and Evaluation" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Filtering Before Searching (Freshness & Privacy)

Attach simple tags (metadata) to every paragraph — like `department`, `year`, and `access_level` — so search skips outdated files and private documents right away:

```python
results = vector_db.search(
    query_vector=q_vec,
    filter={"department": "engineering", "year": 2026, "access_level": user.role},
    top_k=5,
)
```

---

## 3. How to Debug a Wrong RAG Answer

Because RAG has **two halves** (Search + Writing), always check **which half failed**:

| Check | What It Asks | If It Fails, Fix This... |
| :--- | :--- | :--- |
| **Recall@K** | Did the right paragraph show up in the Top K search results? | Chunk size, overlap, embedding model, or add Hybrid Search |
| **Context Relevance** | Are the retrieved paragraphs actually related to the question? | Hybrid Search, Reranking, Metadata Filters, or Query Rewriting |
| **Faithfulness** | Is every single fact in the reply backed by the retrieved notes? | Stricter System Rules, `temperature = 0.0`, or a stronger AI model |
| **Answer Relevance** | Did the AI directly answer the user's question? | Prompt wording or adjusting how many chunks (`top_k`) you send |

> **Golden Debugging Rule:** Around **80% of RAG mistakes are search mistakes, not AI mistakes!** Always check the retrieved paragraphs first before blaming the LLM.

---

## 4. Quick Self-Check

1. Meaning search misses an exact error code like `"ERR_4092"`. What fixes it? *(**Hybrid Search** — adding exact keyword search alongside meaning search.)*
2. The retrieved paragraph clearly says `"14 days"`, yet the AI replies `"30 days"`. Which check failed? *(**Faithfulness** — search worked, but the AI hallucinated.)*

---

[← Previous: Chapter 3 — Stopping Hallucinations](./03-retrieval-augmentation-generation.md) | [Home](../README.md) | [Next: Part 3 — Handling Messy PDFs & Tables →](../04-production-and-nextgen-rag/01-document-parsing-pdfs-tables.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
