# Chapter 2: Cutting Files Into Pieces & Searching by Meaning

You cannot paste a 500-page company handbook into one AI chat message. Instead, RAG cuts long files into small **index cards** (*chunking*), labels each card by its **meaning** (*embeddings*), and stores them on a fast **meaning-sorted shelf** (*vector database*).

---

## 1. Three Steps From Raw PDF to Smart Search (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>How Smart Search Works</h3>
      <ol>
        <li><strong>Chunking (Index Cards With Overlap):</strong> Split long files into focused pieces (about 300–600 words each). Repeat 1–2 sentences at the edges (<strong>overlap</strong>) so an important detail is never cut in half.</li>
        <li><strong>Embeddings (Meaning Coordinates):</strong> An embedding model converts each piece of text into a list of numbers like <code>[0.82, -0.14, 0.55, ...]</code> that captures what the text <em>means</em>.</li>
        <li><strong>Vector Search (Finding Neighbors):</strong> Texts with similar meanings land close together — so <em>"Refund policy"</em> and <em>"Return money"</em> score <strong>0.94</strong> (almost identical), while <em>"Office Wi-Fi"</em> lands far away.</li>
      </ol>
      <p><strong>Why this beats <code>Ctrl+F</code>:</strong> Regular search fails if your file says <em>"reimbursement"</em> and someone types <em>"money back"</em>. Meaning search matches them automatically.</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/05-chunking-embeddings-vectors.jpg" alt="How Chunking, Embeddings and Vector Search Work" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Four Ways to Cut a Document Into Chunks

| Way of Splitting | How It Works | When to Use It |
| :--- | :--- | :--- |
| **Fixed Size** | Cut every `N` words or tokens (e.g., every 400 words). | Quick demos and simple plain text |
| **Paragraph / Sentence Splitting** *(Best Default)* | Try to split at blank lines first, then line breaks, then sentences so thoughts stay whole. | Almost all PDFs, guides, wikis, and handbooks |
| **Section / Heading Splitting** | Cut at Markdown headings (`##`), web sections, or code functions. | Technical docs, API guides, and codebases |
| **Topic-Change Splitting** | Start a new chunk whenever the topic noticeably shifts between sentences. | Long meeting transcripts and articles without headings |

---

## 3. How Similarity Scoring Works (Cosine Similarity)

To see if a question matches a paragraph, we compare how closely their number lists point in the same direction — called **Cosine Similarity**:

* **`1.0`** → Almost identical meaning
* **`0.0`** → Completely unrelated
* **`-1.0`** → Opposite meaning

Example:
* Question: `"How do I get my money back?"`
* Chunk A: `"14-day refund policy for laptops"` → **Score: `0.94`** ✅ Strong match!
* Chunk B: `"Guest Wi-Fi password for Building B"` → **Score: `0.06`** ❌ Ignore!

---

## 4. Picking a Search Database (Vector DB)

| Tool | What It Is | Best Choice When... |
| :--- | :--- | :--- |
| **FAISS** | Fast in-memory Python library | Learning, quick experiments, and local scripts |
| **Chroma** | Simple local database for Python | Building a small-to-medium RAG app quickly |
| **pgvector** | Add-on for PostgreSQL | **Your team already uses Postgres** (easy permissions and regular SQL queries) |
| **Qdrant / Weaviate / Milvus** | Dedicated vector databases | Large apps needing fast keyword + meaning search and filters |
| **Pinecone** | Fully managed cloud service | You want zero server setup |

---

## 5. Quick Self-Check

1. Why repeat a couple of sentences (**overlap**) between chunks? *(So a key fact isn't split across two cards and lost during search.)*
2. Why can meaning search connect `"money back"` with `"reimbursement"`? *(Because embeddings place similar meanings close together as coordinates.)*
3. Which option is simplest if your company already runs PostgreSQL? *(`pgvector`.)*

---

[← Previous: Chapter 1 — How RAG Works](./01-rag-architecture.md) | [Home](../README.md) | [Next: Chapter 3 — Stopping Hallucinations With Grounded Prompts →](./03-retrieval-augmentation-generation.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
