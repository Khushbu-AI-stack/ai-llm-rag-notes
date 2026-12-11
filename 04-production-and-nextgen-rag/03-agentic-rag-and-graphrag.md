# Chapter 3: Next-Level RAG — Agentic RAG & GraphRAG

Regular RAG searches your documents **once** and writes an answer. That handles most questions well — but what if a question needs a live database count, a second search attempt, or clues connected across 3 separate files? That is where **Agentic RAG** and **GraphRAG** come in.

---

## 1. Agentic RAG vs. GraphRAG (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Going Beyond One Quick Search</h3>
      <ul>
        <li><strong>Agentic RAG (The Careful Researcher):</strong> Instead of blindly searching once, an AI agent picks the right tool (Documents, SQL database, or live API), <strong>checks</strong> whether the first search results actually answer the question, and <strong>rewrites + searches again</strong> if they don't.</li>
        <li><strong>GraphRAG (Connecting the Dots):</strong> Maps out how people, projects, and systems connect across files (<code>Incident #402 → Postgres DB → Project Phoenix → Platform Team</code>) so it can answer multi-step and big-picture questions.</li>
      </ul>
      <p><strong>Practical advice:</strong> Always start with clean Hybrid + Reranked RAG first. Upgrade to Agentic RAG or GraphRAG only when real test cases show single-step search isn't enough.</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/10-agentic-rag-and-graphrag.jpg" alt="Next-Gen RAG: Agentic RAG vs GraphRAG" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Two Everyday Agentic RAG Patterns

### Pattern A: Picking the Right Tool (Documents vs. SQL vs. Live API)
Document search is terrible at counting rows or adding up numbers like *"How many refunds did we issue in November?"* — a SQL database is built for that!
An **Agentic Router** reads the question and sends it to the right place:
* *"What is our refund policy?"* → Searches **PDF / Handbook** (Vector DB)
* *"How many refunds did we issue in November?"* → Queries **Sales Database** (SQL)
* *"What is today's USD to EUR exchange rate?"* → Calls a **Live API**

### Pattern B: Self-Checking & Retrying (Corrective RAG)
Regular RAG quietly fails if the first search pulls off-topic paragraphs. Agentic RAG adds a quick self-check:
1. Search and grab the top paragraphs.
2. Ask a quick check: *"Do these paragraphs actually answer the user's question?"*
3. If **NO** → Rewrite the search query (or try another source) and search again (up to 2 retries).
4. If **YES** → Write the final cited answer.

---

## 3. When Regular Search Falls Short — And GraphRAG Helps

Regular vector search is awesome for **"find the paragraph about X"**, but struggles with two tricky cases:

1. **Multi-Step Clue Questions** (connecting facts across separate files):
   * File 1: *"Incident #402 was caused by Postgres DB."*
   * File 2: *"Project Phoenix runs on Postgres DB."*
   * File 3: *"Project Phoenix is owned by the Platform Team."*
   * **Question:** *"Which team is affected by Incident #402?"*
   * Regular search looks for `"Incident #402"` + `"team"` and misses File 3 completely! **GraphRAG** follows the chain of links: `Incident #402 → Postgres DB → Project Phoenix → Platform Team` ✅!

2. **Big-Picture Summaries Across Thousands of Files**:
   * *"What are the top 5 customer complaints across all 1,000 support tickets this quarter?"*
   * Grabbing the top 5 paragraphs only shows 5 tickets! **GraphRAG** groups related topics ahead of time and builds high-level summaries so it can answer big-picture questions.

> **Trade-off:** Building a knowledge graph costs more AI tokens upfront and adds graph database complexity (like Neo4j). Only use it when connecting relationships across documents genuinely matters.

---

## 4. Quick Self-Check

1. Someone asks *"How many enterprise orders were refunded last month?"* Should you use document search or an Agentic Router calling SQL? *(Agentic Router → SQL! Document search cannot reliably count database rows.)*
2. Why does regular vector search miss multi-step questions? *(Because the connecting clues live in separate files that don't share words with the original question.)*

---

[← Previous: Chapter 2 — Keeping Files Fresh, Private & Fast](./02-production-ops-sync-security.md) | [Home](../README.md) | [Next: Chapter 4 — Automatic RAG Testing →](./04-automated-rag-eval-pipeline.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
