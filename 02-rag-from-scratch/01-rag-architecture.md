# Chapter 1: How a RAG System Works From Start to Finish

Think of RAG like an **open-book exam**. Before anyone asks a question, you organize your company files into small, searchable index cards (**Step 1: Prepare**). When a user asks a question, your app grabs the best matching cards and hands them to the AI so it answers strictly from those cards (**Step 2: Answer**).

---

## 1. The Full RAG Flow (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>What Does RAG Stand For?</h3>
      <ul>
        <li><strong>R — Retrieval (Look it up):</strong> Search your files for the paragraphs that match the user's question.</li>
        <li><strong>A — Augmented (Attach the notes):</strong> Paste those paragraphs right next to the user's question.</li>
        <li><strong>G — Generation (Write the answer):</strong> The AI reads those notes and writes a clear answer with sources.</li>
      </ul>
      <h4>Two Separate Steps:</h4>
      <ul>
        <li><strong>Phase 1 — Prepare Files (Done Offline):</strong> Load PDFs/Docs → Split into small paragraphs (<em>chunks</em>) → Convert each paragraph into searchable meaning-numbers (<em>embeddings</em>) → Save in a search database (<em>Vector DB</em>).</li>
        <li><strong>Phase 2 — Answer Questions (Happens Live):</strong> Turn the user's question into meaning-numbers → Find the top matching paragraphs → Send them + the question to the AI → Return a cited answer.</li>
      </ul>
      <p><strong>Golden Rule:</strong> Always use the <strong>exact same</strong> embedding model in Phase 1 and Phase 2!</p>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/04-rag-architecture.jpg" alt="End-to-End RAG Architecture" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Step-by-Step Real Example

Suppose your company has a 100-page `policies.pdf`.

1. **Before anyone asks (Phase 1 — Offline Preparation):**
   * Your app splits `policies.pdf` into 250 small paragraphs.
   * Paragraph #42 says: *"Electronics including laptops may be returned within 14 days of delivery in original packaging. A 10% restocking fee applies if opened."*
   * Your app saves a label with it: `file: policies.pdf, page: 18, section: Returns`.
   * An embedding model turns Paragraph #42 into a list of numbers representing its meaning and saves it in your search database.

2. **When a customer asks (Phase 2 — Live Question):** `"Can I return a laptop after 10 days?"`
   * The question is turned into meaning-numbers using the **same** embedding model.
   * The search database compares it against all 250 paragraphs and sees **Paragraph #42** is the closest match (`93%` match).
   * Your app sends this exact message to the AI:
     ```text
     Rules: Answer ONLY using the notes below. Mention the file and page number.
     Notes: [policies.pdf, page 18] Electronics including laptops may be returned
            within 14 days of delivery in original packaging. A 10% restocking
            fee applies if opened.
     Question: Can I return a laptop after 10 days?
     ```
   * **AI Reply:** *"Yes, you can return a laptop within 14 days of delivery (so 10 days is eligible) if it is in its original packaging. If opened, a 10% restocking fee applies. [policies.pdf, p. 18]"*

---

## 3. Quick Self-Check

1. Why prepare and index files offline ahead of time? *(So when a user asks a question, finding the right paragraph takes milliseconds instead of re-reading every PDF from scratch.)*
2. What breaks if you use two different embedding models for preparing files vs. answering questions? *(Search completely stops matching because the two models use different number maps.)*

---

[← Previous: Fine-Tuning vs RAG](../01-foundations/03-finetuning-vs-rag.md) | [Home](../README.md) | [Next: Chapter 2 — Cutting Files & Searching by Meaning →](./02-chunking-embeddings-vector-db.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
