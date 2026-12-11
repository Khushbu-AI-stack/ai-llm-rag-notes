# AI, LLM & RAG Notes — Visual Guide From Scratch

> **New to AI or non-technical?** Start with the **[5-Minute Zero-Jargon Story (No Math, No Code) →](./00-start-here-plain-english.md)** first, then come back here for the visual diagrams and Python code!
>
> **Test your knowledge anytime (24 Questions):** Open **[quiz/index.html](./quiz/index.html)** in your browser (zero install, instant plain-English explanations & mastery breakdown) or run `python3 quiz/quiz_cli.py` in your terminal!
>
> **Learn smoothly without clicking back and forth:** Every concept below pairs its **plain-English notes & examples** right beside its **visual diagram**.

---

## Part 1: AI & LLM Foundations

### 1. AI Model vs. LLM vs. GPT vs. ChatGPT
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Is GPT an LLM or an AI Model? Both!</strong></p>
      <ul>
        <li><strong>AI Model (Vehicle):</strong> Any trained brain (fraud detector, spam filter, vision model, chatbot).</li>
        <li><strong>ML &amp; Deep Learning (Motor Vehicle):</strong> Learning patterns from data via neural networks.</li>
        <li><strong>LLM (Car):</strong> A <em>specific type</em> of AI model built for text &amp; code.</li>
        <li><strong>GPT-4 (Tesla Model 3):</strong> OpenAI's LLM brand (others: Claude, Gemini, Llama).</li>
        <li><strong>ChatGPT (Uber App):</strong> The user-facing app built around GPT.</li>
      </ul>
      <p><a href="./01-foundations/01-ai-vs-llm-vs-gpt.md">Deep dive, examples &amp; quiz →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/01-ai-llm-gpt-hierarchy.jpg" alt="AI Model vs LLM vs GPT vs ChatGPT" width="100%" />
    </td>
  </tr>
</table>

---

### 2. How LLMs Are Trained (Pre-training → SFT → RLHF)
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>The 3-Stage Lifecycle That Builds an LLM:</strong></p>
      <ol>
        <li><strong>Pre-training → Base Model:</strong> Reads huge text/code corpora to predict the next token.</li>
        <li><strong>SFT (Supervised Fine-Tuning) → Instruct Model:</strong> Trains on curated <code>(Question → Ideal Answer)</code> datasets and checks accuracy.</li>
        <li><strong>RLHF / DPO (Alignment) → Chat-Ready LLM:</strong> Learns from human preference rankings (👍 / 👎) to be helpful &amp; safe.</li>
      </ol>
      <p><strong>Important:</strong> All 3 stages <strong>change the model's weights</strong> (needs datasets &amp; GPUs).</p>
      <p><a href="./01-foundations/02-how-llms-work-and-training.md">Tokens, context window, temperature &amp; quiz →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/02-llm-training-lifecycle.jpg" alt="How an LLM is Trained: Pre-training, SFT and RLHF" width="100%" />
    </td>
  </tr>
</table>

---

### 3. Fine-Tuning (SFT / RLHF) vs. RAG
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Closed-Book Exam vs. Open-Book Exam:</strong></p>
      <ul>
        <li><strong>Fine-Tuning (Closed-Book):</strong> Answers only from memory baked into weights. Best for <strong>HOW</strong> to behave (tone, format, style). Slow to update facts.</li>
        <li><strong>RAG (Open-Book):</strong> Keeps weights frozen. Searches your live docs first, passes the exact snippet to the LLM, and cites sources. Best for <strong>WHAT</strong> to know (live &amp; private facts).</li>
      </ul>
      <p><strong>Production tip:</strong> Combine <strong>SFT/RLHF + RAG</strong> for both great behavior and live accuracy!</p>
      <p><a href="./01-foundations/03-finetuning-vs-rag.md">Full comparison table &amp; decision flowchart →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/03-finetuning-vs-rag.jpg" alt="Fine-Tuning vs RAG: Closed-Book vs Open-Book Exam" width="100%" />
    </td>
  </tr>
</table>

---

## Part 2: RAG From Scratch

### 4. End-to-End RAG Architecture
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Every RAG system has 2 separate pipelines:</strong></p>
      <ul>
        <li><strong>Phase 1 — Ingestion (Offline):</strong> Load Docs → Chunk → Embedding Model → Store in Vector DB.</li>
        <li><strong>Phase 2 — Query (Online):</strong> Embed User Question → Similarity Search finds Top-K chunks → Augmented Prompt → LLM → Grounded Answer + Citations.</li>
      </ul>
      <p><strong>Golden Rule:</strong> Use the <strong>exact same Embedding Model</strong> in Phase 1 and Phase 2.</p>
      <p><a href="./02-rag-from-scratch/01-rag-architecture.md">Step-by-step refund policy walkthrough →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/04-rag-architecture.jpg" alt="End-to-End RAG Architecture" width="100%" />
    </td>
  </tr>
</table>

---

### 5. Chunking, Embeddings & Vector Search
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>How RAG Searches by Meaning (Not Just Exact Words):</strong></p>
      <ol>
        <li><strong>Chunking with Overlap:</strong> Split docs into 400–800 token chunks with 10–20% overlap so context isn't cut in half.</li>
        <li><strong>Embeddings:</strong> Convert text into vectors like <code>[0.82, -0.14, 0.55, ...]</code> capturing semantic meaning.</li>
        <li><strong>Vector Search (Cosine Similarity):</strong> Matches <em>"How to get a refund?"</em> with <em>"Return money"</em> (0.94) while ignoring <em>"Office Wi-Fi"</em>.</li>
      </ol>
      <p><a href="./02-rag-from-scratch/02-chunking-embeddings-vector-db.md">Chunking strategies, math &amp; Vector DB guide →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/05-chunking-embeddings-vectors.jpg" alt="How Chunking, Embeddings and Vector Search Work" width="100%" />
    </td>
  </tr>
</table>

---

### 6. Prompt Augmentation & Grounding
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Stopping Hallucinations Before They Happen:</strong></p>
      <ul>
        <li><strong>1. System Rules:</strong> Answer <em>only</em> from <code>&lt;context&gt;</code>, cite sources, and say <em>"I don't know"</em> if missing.</li>
        <li><strong>2. Retrieved <code>&lt;context&gt;</code> Chunks:</strong> Exact Top-K snippets + metadata from your Vector DB.</li>
        <li><strong>3. User Question + <code>temperature=0.0</code>:</strong> Produces a factual, cited response with zero guessing.</li>
      </ul>
      <p><a href="./02-rag-from-scratch/03-retrieval-augmentation-generation.md">Production prompt template &amp; Top-K tips →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/07-prompt-augmentation-grounding.jpg" alt="Prompt Augmentation and Grounding" width="100%" />
    </td>
  </tr>
</table>

---

### 7. Production RAG & Evaluation Triad
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Upgrading Toy RAG to Production Accuracy:</strong></p>
      <ul>
        <li><strong>Query Rewriting:</strong> Clarifies vague multi-turn questions.</li>
        <li><strong>Hybrid Search (BM25 + Vector):</strong> Matches exact IDs/codes <em>and</em> semantic meaning.</li>
        <li><strong>Reranker (Cross-Encoder):</strong> Re-scores Top 20 → picks sharpest Top 3–5.</li>
        <li><strong>RAG Evaluation Triad:</strong> Measure <em>Context Relevance</em>, <em>Faithfulness</em>, and <em>Answer Relevance</em> separately.</li>
      </ul>
      <p><a href="./02-rag-from-scratch/04-advanced-rag-and-evaluation.md">Metadata filtering &amp; debugging checklist →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/06-advanced-rag-and-eval.jpg" alt="Production RAG: Improving Accuracy and Evaluation" width="100%" />
    </td>
  </tr>
</table>

---

## Part 3: Production & Next-Gen RAG (Complete 100% Mastery)

### 8. Real-World Document Parsing (PDFs, Tables, OCR & Charts)
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>50% of real RAG bugs happen BEFORE chunking!</strong></p>
      <ul>
        <li><strong>Naive PDF dump:</strong> Scrambles 2-column pages &amp; breaks tables into unreadable gibberish.</li>
        <li><strong>Structure-aware parsing:</strong> Tools like <code>Docling</code>, <code>PyMuPDF</code>, and <strong>Vision LLMs</strong> preserve Markdown tables, headings, chart captions, and page metadata.</li>
      </ul>
      <p><a href="./04-production-and-nextgen-rag/01-document-parsing-pdfs-tables.md">Parsing guide &amp; tool comparison →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/08-messy-document-parsing.jpg" alt="Document Parsing: Why Messy PDFs Break RAG" width="100%" />
    </td>
  </tr>
</table>

---

### 9. Production RAG Ops — Sync, Security (RBAC) & Speed
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Engineering RAG Safely at Scale:</strong></p>
      <ul>
        <li><strong>Incremental Sync:</strong> Track SHA-256 content hashes — delete stale chunks and re-embed <em>only</em> changed files.</li>
        <li><strong>Security &amp; RBAC:</strong> Enforce user permissions inside the <strong>Vector DB filter</strong>, redact PII, and defend against Indirect Prompt Injection.</li>
        <li><strong>Speed &amp; Cost:</strong> Add Semantic Caching, token streaming, and context compression.</li>
      </ul>
      <p><a href="./04-production-and-nextgen-rag/02-production-ops-sync-security.md">Sync patterns, RBAC code &amp; caching tips →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/09-production-rag-ops-security.jpg" alt="Production RAG: Sync, Security and Speed" width="100%" />
    </td>
  </tr>
</table>

---

### 10. Next-Gen RAG — Agentic RAG & GraphRAG
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>When Single-Shot Vector Search Isn't Enough:</strong></p>
      <ul>
        <li><strong>Agentic RAG:</strong> An LLM router chooses between Vector DB, SQL DB, or APIs, <em>grades</em> retrieved chunks, and rewrites &amp; retries if results are weak.</li>
        <li><strong>GraphRAG:</strong> Connects entities across files (<code>Incident #402 → Postgres DB → Project Phoenix → Platform Team</code>) to answer multi-hop &amp; big-picture questions.</li>
      </ul>
      <p><a href="./04-production-and-nextgen-rag/03-agentic-rag-and-graphrag.md">Agentic routing, CRAG &amp; GraphRAG guide →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/10-agentic-rag-and-graphrag.jpg" alt="Next-Gen RAG: Agentic RAG vs GraphRAG" width="100%" />
    </td>
  </tr>
</table>

---

### 11. Automated RAG Evaluation Pipeline (CI/CD for RAG)
<table>
  <tr>
    <td width="46%" valign="top">
      <p><strong>Measure Every Change Like ML Model Accuracy:</strong></p>
      <ol>
        <li><strong>Golden Test Set:</strong> 50–100 curated questions + expected sources + unanswerable cases.</li>
        <li><strong>Automated Scorer:</strong> Tracks <code>Recall@K</code>, <code>MRR</code>, <code>Faithfulness</code>, and <code>Refusal Accuracy</code>.</li>
        <li><strong>CI/CD Quality Gate:</strong> Compare v1 vs v2 and block regressions before shipping!</li>
      </ol>
      <p><a href="./04-production-and-nextgen-rag/04-automated-rag-eval-pipeline.md">Eval dataset guide &amp; frameworks →</a></p>
    </td>
    <td width="54%" valign="middle">
      <img src="./assets/images/11-rag-eval-cicd-pipeline.jpg" alt="Automated RAG Evaluation Pipeline (CI/CD for RAG)" width="100%" />
    </td>
  </tr>
</table>

---

## Part 4: Hands-On Code & Quick Reference

* **1. Zero-Dependency RAG From Scratch:** [`03-hands-on-code/minimal_rag_from_scratch.py`](./03-hands-on-code/minimal_rag_from_scratch.py)
  ```bash
  python3 03-hands-on-code/minimal_rag_from_scratch.py
  ```
* **2. Automated RAG Evaluation Scorecard (CI/CD Gate):** [`03-hands-on-code/evaluate_rag.py`](./03-hands-on-code/evaluate_rag.py)
  ```bash
  python3 03-hands-on-code/evaluate_rag.py
  ```
* **3. Production Stack (ChromaDB + Neural Embeddings + Incremental Sync + RBAC):** [`03-hands-on-code/production_rag_chroma.py`](./03-hands-on-code/production_rag_chroma.py) ([Setup Guide](./03-hands-on-code/README.md))
* **A–Z Glossary Cheat Sheet:** [`glossary.md`](./glossary.md)

---

*Tip: View this `README.md` on GitHub or in VS Code Markdown Preview (`Cmd + Shift + V`) to read every note right alongside its visual diagram!*
