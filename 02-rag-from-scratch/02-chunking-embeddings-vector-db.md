# Chapter 2: Chunking, Embeddings & Vector Databases

> **In Plain English (No Jargon):** You can't stuff a 500-page manual into one chat message. So you cut it into small **index cards** (*Chunking*), label each card by **meaning** instead of exact spelling so *"money back"* matches *"refund"* (*Embeddings*), and store them on a fast **meaning-sorted shelf** (*Vector DB*).
>
> **Goal:** Master the **3 core building blocks of Retrieval** — slicing documents, turning meaning into numbers, and searching millions of vectors in milliseconds — with text and visuals side by side.

---

## 1. How Retrieval Works Under the Hood (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>3 Steps From Raw Text to Semantic Search</h3>
      <ol>
        <li><strong>Chunking (with Overlap):</strong> Slice long docs into focused pieces (400–800 tokens) with <strong>10–20% overlap</strong> so an important sentence is never cut in half.</li>
        <li><strong>Embeddings (Text → Numbers):</strong> An Embedding Model converts each chunk into a vector like <code>[0.82, -0.14, 0.55, ...]</code> capturing its <em>meaning</em>.</li>
        <li><strong>Vector Space &amp; Cosine Similarity:</strong> Similar meanings land close together (<code>"Refund policy"</code> ≈ <code>"Return money"</code> → <strong>0.94</strong>), while unrelated topics (<code>"Office Wi-Fi"</code>) sit far away!</li>
      </ol>
      <p><strong>Why Embeddings Beat <code>Ctrl+F</code>:</strong> Keyword search fails if the doc says <em>"reimbursement"</em> and the user types <em>"money back"</em>. Embeddings match by <strong>meaning</strong>.</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/05-chunking-embeddings-vectors.jpg" alt="How Chunking, Embeddings and Vector Search Work" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Common Chunking Strategies

| Strategy | How It Works | Best For |
| :--- | :--- | :--- |
| **Fixed-Size Chunking** | Split every `N` tokens (e.g., 500 tokens). | Quick prototypes, uniform plain text |
| **Recursive Splitting** *(Best Default)* | Split by `\n\n` → `\n` → `. ` → spaces so sentences stay intact. | General docs, PDFs, Markdown, Wiki |
| **Structure-Aware** | Split by Markdown headings (`##`), HTML tags, or code functions. | Technical docs, API specs, codebases |
| **Semantic Chunking** | Split when embedding similarity drops between adjacent sentences. | Unstructured transcripts & long articles |

---

## 3. Cosine Similarity Formula & Tiny Example

$$\text{Cosine Similarity}(A, B) = \frac{A \cdot B}{\|A\| \, \|B\|}$$

* **`1.0`** → Same meaning | **`0.0`** → Unrelated | **`-1.0`** → Opposite
* Example:
  * `Query ("get money back")` = `[0.90, 0.10, 0.00]`
  * `Chunk A ("14-day refund")` = `[0.88, 0.15, 0.02]` → **0.998** ✅ Match!
  * `Chunk B ("Wi-Fi password")` = `[0.05, 0.10, 0.95]` → **0.06** ❌ Ignore!

---

## 4. Choosing a Vector Database

| Vector DB | Type | When to Choose It |
| :--- | :--- | :--- |
| **FAISS** (Meta) | In-memory library | Learning, prototyping, local scripts |
| **Chroma** | Lightweight local/client DB | Fast local Python RAG development |
| **pgvector** (PostgreSQL) | Postgres extension | **Best for teams already running Postgres** (easy SQL joins + user permissions) |
| **Qdrant / Weaviate / Milvus** | Dedicated vector DBs | High-scale production with strong hybrid search & metadata filtering |
| **Pinecone** | Managed cloud DB | Zero infrastructure ops |

---

## 5. Quick Self-Check

1. Why add **overlap** between consecutive chunks? *(To preserve context across chunk boundaries.)*
2. Why does vector search match `"money back"` with `"reimbursement"`? *(Embeddings place texts with similar meanings close together in vector space.)*
3. If your team already uses PostgreSQL, which vector store is easiest to start with? *(`pgvector`.)*

---

[← Previous: Chapter 1 — RAG Architecture](./01-rag-architecture.md) | [Home](../README.md) | [Next: Chapter 3 — Retrieval, Prompt Augmentation & Generation →](./03-retrieval-augmentation-generation.md)
