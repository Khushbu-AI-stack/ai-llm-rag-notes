# AI, LLM & RAG — A Visual Guide Anyone Can Understand

Welcome! This guide explains **AI, LLMs, and RAG** from scratch using simple language, real-life examples, side-by-side diagrams, and runnable Python code.

> **Quick Links:**
> - **New to AI?** Read the **[5-Minute Story Overview →](./00-start-here-plain-english.md)**
> - **Test yourself (24 Questions):** **[Play the Live Interactive Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)** *(or try the [in-GitHub Markdown Quiz](./quiz/QUIZ.md) / `python3 quiz/quiz_cli.py`)*
> - **Quick definitions:** Check the **[A–Z Glossary](./glossary.md)**

---

## Part 1: AI & LLM Basics

### 1. AI vs. LLM vs. GPT vs. ChatGPT
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Is GPT an LLM or an AI? It's both!</strong></p>
      <ul>
        <li><strong>AI (Any Vehicle):</strong> Any smart computer program — spam filters, Face ID, fraud alerts, or chatbots.</li>
        <li><strong>Machine Learning &amp; Deep Learning (Engine):</strong> Programs that learn patterns from examples instead of fixed manual rules.</li>
        <li><strong>LLM (Car):</strong> A type of AI specifically built to read and write text and code.</li>
        <li><strong>GPT-4 (Tesla Model 3):</strong> OpenAI's brand of LLM. Other brands include Claude, Gemini, and Llama.</li>
        <li><strong>ChatGPT (Uber App):</strong> The website/app where you actually chat with GPT.</li>
      </ul>
      <p><a href="./01-foundations/01-ai-vs-llm-vs-gpt.md">Read Chapter 1 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/01-ai-llm-gpt-hierarchy.jpg" alt="AI Model vs LLM vs GPT vs ChatGPT" width="100%" />
    </td>
  </tr>
</table>

---

### 2. How an LLM Learns (3 Simple Stages)
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>How a raw program becomes a helpful assistant:</strong></p>
      <ol>
        <li><strong>Pre-training (Reading the Library):</strong> Reads billions of pages of text and code to learn how language works by predicting the next word.</li>
        <li><strong>SFT — Supervised Fine-Tuning (Practicing With Good Examples):</strong> Learns from curated <code>Question → Good Answer</code> pairs so it follows instructions cleanly.</li>
        <li><strong>RLHF (Learning From Feedback):</strong> Humans rate which answers are better and safer (👍 vs. 👎) so the AI becomes polite, accurate, and trustworthy.</li>
      </ol>
      <p><strong>Key point:</strong> All 3 stages change the AI's internal memory (its <em>weights</em>), which takes large datasets and heavy computers.</p>
      <p><a href="./01-foundations/02-how-llms-work-and-training.md">Read Chapter 2 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/02-llm-training-lifecycle.jpg" alt="How an LLM is Trained: Pre-training, SFT and RLHF" width="100%" />
    </td>
  </tr>
</table>

---

### 3. Fine-Tuning vs. RAG (Closed-Book vs. Open-Book Exam)
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>How do you teach an AI about your company's private files?</strong></p>
      <ul>
        <li><strong>Fine-Tuning (Closed-Book Exam):</strong> The AI memorizes facts into its brain ahead of time. Great for teaching <strong>HOW</strong> to talk (tone, style, format), but slow to update when facts change.</li>
        <li><strong>RAG (Open-Book Exam):</strong> The AI's brain stays unchanged. Every time you ask a question, your app looks up the exact page in your live files, hands it to the AI, and asks it to cite the source. Great for <strong>WHAT</strong> to know (live and private facts).</li>
      </ul>
      <p><strong>In real apps:</strong> Teams often use <strong>both</strong> — Fine-Tuning for style and RAG for up-to-date facts.</p>
      <p><a href="./01-foundations/03-finetuning-vs-rag.md">Read Chapter 3 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/03-finetuning-vs-rag.jpg" alt="Fine-Tuning vs RAG: Closed-Book vs Open-Book Exam" width="100%" />
    </td>
  </tr>
</table>

---

## Part 2: How RAG Works Step by Step

### 4. The Big Picture of RAG
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Every RAG app has two simple steps:</strong></p>
      <ul>
        <li><strong>Step 1 — Prepare Your Files (Done Once Offline):</strong> Split long PDFs into small pieces, turn each piece into searchable meaning-numbers, and save them in a search database.</li>
        <li><strong>Step 2 — Answer a Question (Happens Live):</strong> Turn the user's question into meaning-numbers, grab the top matching pieces, hand them to the AI, and get an answer with sources.</li>
      </ul>
      <p><strong>Golden Rule:</strong> Use the <strong>exact same</strong> meaning-converter (embedding model) in both Step 1 and Step 2.</p>
      <p><a href="./02-rag-from-scratch/01-rag-architecture.md">Read Chapter 1 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/04-rag-architecture.jpg" alt="End-to-End RAG Architecture" width="100%" />
    </td>
  </tr>
</table>

---

### 5. Cutting Documents & Searching by Meaning
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>How RAG finds the right paragraph even when you use different words:</strong></p>
      <ol>
        <li><strong>Chunking (Index Cards):</strong> Cut long files into small paragraphs with a little overlap at the edges so no sentence gets chopped in half.</li>
        <li><strong>Embeddings (Meaning Coordinates):</strong> Turn each paragraph into a list of numbers that represents its <em>meaning</em>.</li>
        <li><strong>Vector Search:</strong> Finds paragraphs with similar meaning — so <em>"How do I get my money back?"</em> still finds a paragraph about <em>"14-day refund policy"</em> while ignoring <em>"Office Wi-Fi"</em>.</li>
      </ol>
      <p><a href="./02-rag-from-scratch/02-chunking-embeddings-vector-db.md">Read Chapter 2 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/05-chunking-embeddings-vectors.jpg" alt="How Chunking, Embeddings and Vector Search Work" width="100%" />
    </td>
  </tr>
</table>

---

### 6. Stopping the AI From Making Things Up (Grounding)
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Once we find the best 3–5 paragraphs, we send the AI three clear parts:</strong></p>
      <ul>
        <li><strong>1. Strict Rules:</strong> Answer <em>only</em> from the provided notes, cite the file name, and say <em>"I don't know"</em> if the answer isn't there.</li>
        <li><strong>2. The Matching Notes:</strong> The exact paragraphs found in your files.</li>
        <li><strong>3. The User's Question:</strong> Sent with creativity turned down (<code>temperature = 0</code>) so the AI sticks strictly to the facts.</li>
      </ul>
      <p><a href="./02-rag-from-scratch/03-retrieval-augmentation-generation.md">Read Chapter 3 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/07-prompt-augmentation-grounding.jpg" alt="Prompt Augmentation and Grounding" width="100%" />
    </td>
  </tr>
</table>

---

### 7. Making RAG Accurate & Testing It
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Four upgrades that turn a basic demo into a reliable real-world app:</strong></p>
      <ul>
        <li><strong>Query Rewriting:</strong> Rewrites vague follow-up questions (<em>"What about laptops?"</em>) into clear full questions before searching.</li>
        <li><strong>Hybrid Search:</strong> Searches by <strong>exact words</strong> (for IDs like <code>ERR_4092</code>) <em>and</em> by <strong>meaning</strong> at the same time.</li>
        <li><strong>Reranking:</strong> Grabs the top 20 matches, then double-checks them carefully to keep only the sharpest 3–5.</li>
        <li><strong>3-Part Quality Check:</strong> Check (1) Did we find the right notes? (2) Did the AI make anything up? (3) Did it actually answer the question?</li>
      </ul>
      <p><a href="./02-rag-from-scratch/04-advanced-rag-and-evaluation.md">Read Chapter 4 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/06-advanced-rag-and-eval.jpg" alt="Production RAG: Improving Accuracy and Evaluation" width="100%" />
    </td>
  </tr>
</table>

---

## Part 3: Real-World Production RAG

### 8. Handling Messy PDFs, Tables & Charts
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Half of real RAG mistakes happen before search even begins!</strong></p>
      <ul>
        <li><strong>Basic text copy-paste:</strong> Scrambles 2-column PDFs and mashes tables into unreadable lines, causing wrong numbers.</li>
        <li><strong>Smart document readers:</strong> Tools like <code>Docling</code>, <code>PyMuPDF</code>, and image-reading AIs keep headings, tables, chart descriptions, and page numbers clean.</li>
      </ul>
      <p><a href="./04-production-and-nextgen-rag/01-document-parsing-pdfs-tables.md">Read Chapter 1 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/08-messy-document-parsing.jpg" alt="Document Parsing: Why Messy PDFs Break RAG" width="100%" />
    </td>
  </tr>
</table>

---

### 9. Keeping Files Fresh, Private & Fast
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Running RAG safely for a real company:</strong></p>
      <ul>
        <li><strong>Smart Updates:</strong> Check each file's fingerprint so you delete old paragraphs and re-read <em>only</em> files that changed.</li>
        <li><strong>Privacy &amp; Safety:</strong> Filter search by user permissions so private files (like HR salaries) never appear for unauthorized users, hide sensitive personal info, and block hidden prompt tricks inside PDFs.</li>
        <li><strong>Speed &amp; Lower Cost:</strong> Cache common answers and stream replies word-by-word.</li>
      </ul>
      <p><a href="./04-production-and-nextgen-rag/02-production-ops-sync-security.md">Read Chapter 2 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/09-production-rag-ops-security.jpg" alt="Production RAG: Sync, Security and Speed" width="100%" />
    </td>
  </tr>
</table>

---

### 10. Next-Level RAG: Agentic RAG & GraphRAG
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>When one quick search isn't enough:</strong></p>
      <ul>
        <li><strong>Agentic RAG (Smart Researcher):</strong> The AI chooses the right tool (Documents, SQL database, or live API), checks if the first search results are good, and tries a better search if they aren't.</li>
        <li><strong>GraphRAG (Connecting the Dots):</strong> Maps how people, projects, and systems connect across many files so it can answer multi-step and big-picture questions.</li>
      </ul>
      <p><a href="./04-production-and-nextgen-rag/03-agentic-rag-and-graphrag.md">Read Chapter 3 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/10-agentic-rag-and-graphrag.jpg" alt="Next-Gen RAG: Agentic RAG vs GraphRAG" width="100%" />
    </td>
  </tr>
</table>

---

### 11. Automatic Testing Before Every Release
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Never guess whether an update made your AI better or worse:</strong></p>
      <ol>
        <li><strong>Test Set:</strong> Keep 50–100 real questions, their right source files, and tricky unanswerable questions.</li>
        <li><strong>Auto Scorecard:</strong> Measure whether the right file was found, whether facts stayed accurate, and whether the AI refused to guess.</li>
        <li><strong>Release Gate:</strong> Only ship changes when the score improves with no broken cases.</li>
      </ol>
      <p><a href="./04-production-and-nextgen-rag/04-automated-rag-eval-pipeline.md">Read Chapter 4 →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/11-rag-eval-cicd-pipeline.jpg" alt="Automated RAG Evaluation Pipeline (CI/CD for RAG)" width="100%" />
    </td>
  </tr>
</table>

---

## Part 4: Try the Code & Quiz Yourself

* **Interactive Quiz (24 Questions):** **[Play Live in Your Browser →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)** · [In-GitHub Click-to-Reveal Quiz](./quiz/QUIZ.md) · Terminal:
  ```bash
  python3 quiz/quiz_cli.py
  ```
* **1. Minimal RAG From Scratch (No Installs Needed):** [`03-hands-on-code/minimal_rag_from_scratch.py`](./03-hands-on-code/minimal_rag_from_scratch.py)
  ```bash
  python3 03-hands-on-code/minimal_rag_from_scratch.py
  ```
* **2. Automated RAG Scorecard (No Installs Needed):** [`03-hands-on-code/evaluate_rag.py`](./03-hands-on-code/evaluate_rag.py)
  ```bash
  python3 03-hands-on-code/evaluate_rag.py
  ```
* **3. Real Production Example (ChromaDB + Permissions + Smart Updates):** [`03-hands-on-code/production_rag_chroma.py`](./03-hands-on-code/production_rag_chroma.py) ([Setup Guide](./03-hands-on-code/README.md))
* **A–Z Quick Glossary:** [`glossary.md`](./glossary.md)
