# Chapter 1: End-to-End RAG Architecture

> **In Plain English (No Jargon):** Think of RAG like an **open-book exam**. Before the exam starts, you organize your textbook into small index cards on a shelf (*Phase 1: Preparation*). When someone asks a question, a librarian grabs the top matching cards and hands them to the AI so it answers only from those cards (*Phase 2: Answering*).
>
> **Goal:** Understand both halves of a RAG system — **Phase 1 (Offline Ingestion)** and **Phase 2 (Online Query)** — right beside the full architecture diagram.

---

## 1. End-to-End RAG Blueprint (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>What Does RAG Stand For?</h3>
      <ul>
        <li><strong>R — Retrieval:</strong> Search your docs/DB for the most relevant chunks.</li>
        <li><strong>A — Augmented:</strong> Paste those chunks into the prompt next to the user's question.</li>
        <li><strong>G — Generation:</strong> The LLM generates a grounded answer + citations.</li>
      </ul>
      <h4>Two Separate Pipelines:</h4>
      <ul>
        <li><strong>Phase 1 (Offline Ingestion):</strong> Load PDFs/Docs → Split into Chunks → Convert to Vectors via Embedding Model → Save in Vector DB. <em>(Runs when docs are added/updated.)</em></li>
        <li><strong>Phase 2 (Online Query):</strong> User Question → Same Embedding Model → Similarity Search finds Top-K chunks → Augmented Prompt → LLM → Grounded Answer.</li>
      </ul>
      <p><strong>Golden Rule:</strong> Always use the <strong>exact same Embedding Model</strong> in Phase 1 and Phase 2!</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/04-rag-architecture.jpg" alt="End-to-End RAG Architecture" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Concrete Walkthrough Example

Suppose your company has a 100-page `policies.pdf`.

1. **Offline (Ingestion):**
   * `policies.pdf` is split into 250 small chunks.
   * Chunk #42: *"Electronics including laptops may be returned within 14 days of delivery in original packaging. A 10% restocking fee applies if opened."*
   * Metadata saved with Chunk #42: `{"source": "policies.pdf", "page": 18, "section": "Returns"}`.
   * Embedding Model turns Chunk #42 into `[0.18, -0.44, 0.91, ...]` and stores it in your Vector DB.

2. **Online (User asks):** `"Can I return a laptop after 10 days?"`
   * Question is embedded into `[0.19, -0.42, 0.89, ...]`.
   * Vector DB finds **Chunk #42** has the top similarity score (`0.93`).
   * Your app sends this exact prompt to the LLM:
     ```text
     System: Answer ONLY using the provided context. Cite the source.
     Context: [policies.pdf, p.18] Electronics including laptops may be returned
              within 14 days of delivery in original packaging. A 10% restocking
              fee applies if opened.
     Question: Can I return a laptop after 10 days?
     ```
   * **LLM Output:** *"Yes, you can return a laptop within 14 days of delivery (so 10 days is eligible), in original packaging. A 10% restocking fee applies if opened. [policies.pdf, p. 18]"*

---

## 3. Quick Self-Check

1. Why split RAG into **Ingestion** and **Query** pipelines? *(Indexing happens once offline so live queries take milliseconds instead of re-reading every PDF.)*
2. What breaks if you use two different embedding models for indexing vs. querying? *(Search breaks completely because their vector spaces don't align.)*

---

[← Previous: Fine-Tuning vs RAG](../01-foundations/03-finetuning-vs-rag.md) | [Home](../README.md) | [Next: Chapter 2 — Chunking, Embeddings & Vector DBs →](./02-chunking-embeddings-vector-db.md)
