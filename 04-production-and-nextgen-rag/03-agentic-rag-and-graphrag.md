# Chapter 3: Next-Gen RAG — Agentic RAG & GraphRAG

> **Goal:** Learn what comes **after** standard RAG — when single-shot vector search isn't enough, and how **Agentic RAG** and **GraphRAG** solve complex multi-source and multi-hop questions.

---

## 1. Agentic RAG vs. GraphRAG (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Going Beyond One-Shot Vector Search</h3>
      <ul>
        <li><strong>Agentic RAG (Smart Router + Retry Loop):</strong> Instead of blindly running vector search once, an <strong>LLM Agent</strong> decides <em>which</em> source to query (Vector DB, SQL DB, Web/API), <strong>grades</strong> the retrieved chunks, and <strong>rewrites + retries</strong> if the first results were weak!</li>
        <li><strong>GraphRAG (Knowledge Graph + Multi-Hop):</strong> Extracts entities and relationships (<code>Project Phoenix → owned by → Platform Team</code>) into a graph so it can answer <strong>multi-hop</strong> and <strong>big-picture</strong> questions across hundreds of documents.</li>
      </ul>
      <p><strong>Rule of Thumb:</strong> Always start with clean Hybrid + Reranked RAG first. Upgrade to Agentic RAG or GraphRAG only when your evaluation shows single-shot retrieval can't answer the query!</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/10-agentic-rag-and-graphrag.jpg" alt="Next-Gen RAG: Agentic RAG vs GraphRAG" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Agentic RAG Patterns Explained Simply

### Pattern A: Multi-Source Routing (Unstructured Docs + Structured SQL)
Vector search is terrible at math/aggregations like *"What was our total revenue in Q3 2026?"* — SQL is built for that!
An **Agentic Router** inspects the question and calls the right tool:
* `"What is our refund policy?"` → Calls **Vector DB Tool** (unstructured PDFs)
* `"How many refunds did we issue in November?"` → Calls **Text-to-SQL Tool** (Postgres analytics DB)
* `"What is today's USD to EUR exchange rate?"` → Calls **External API Tool**

### Pattern B: Self-Correcting RAG (CRAG / Self-RAG)
Standard RAG fails silently if the retrieved chunks are off-topic. Agentic RAG adds a **self-check loop**:
1. Retrieve Top-K chunks.
2. Fast grading step: *"Do these chunks actually answer the question?"*
3. If **NO** → Rewrite the query (or switch search tool) and retry (up to 2 times).
4. If **YES** → Synthesize grounded answer + citations.

---

## 3. When Vector Search Fails — And GraphRAG Shines

Vector search excels at **"find the paragraph that talks about X"**, but struggles with two question types:

1. **Multi-Hop Questions** (connecting clues across 3 separate files):
   * Doc 1: *"Incident #402 was caused by Postgres DB."*
   * Doc 2: *"Project Phoenix runs on Postgres DB."*
   * Doc 3: *"Project Phoenix is owned by the Platform Team."*
   * **Question:** *"Which team is impacted by Incident #402?"*
   * Vector search looks for `"Incident #402"` + `"team"` and misses Doc 3! **GraphRAG** walks the graph edges: `Incident #402 → Postgres DB → Project Phoenix → Platform Team` ✅!

2. **Global / Big-Picture Summaries**:
   * *"What are the top 5 recurring themes across all 1,000 customer support tickets this quarter?"*
   * Top-5 chunks can only see 5 tickets! **GraphRAG** pre-builds community summaries over clusters of entities to answer global questions.

> **Trade-off:** GraphRAG costs significantly more LLM tokens during offline indexing (extracting entities/triples) and adds graph DB complexity (Neo4j / Memgraph). Use it selectively where relationships truly matter!

---

## 4. Quick Self-Check

1. A user asks *"How many enterprise orders were refunded last month?"* Should you answer that with Vector Search or an Agentic Router calling SQL? *(Agentic Router → SQL tool! Vector search cannot reliably count/sum database rows.)*
2. Why does standard vector search struggle with multi-hop questions? *(Because the connecting bridge facts live in different documents that don't share words with the original query.)*

---

[← Previous: Chapter 2 — Production Ops, Sync & Security](./02-production-ops-sync-security.md) | [Home](../README.md) | [Next: Chapter 4 — Automated RAG Evaluation Pipeline →](./04-automated-rag-eval-pipeline.md)
