# Hands-On Python Scripts (From Zero Setup to Real Vector DB)

This folder includes **3 small, readable Python scripts** — starting with zero extra installs and building up to a real vector database with user permissions and automatic scoring.

---

## 1. Simple RAG From Scratch (Runs Immediately!)

```bash
python3 03-hands-on-code/minimal_rag_from_scratch.py
```

* **What you need:** Only Python (no installs, no API key).
* **What you'll see:** Cutting 3 sample policies into overlapping chunks → turning text into searchable numbers → finding the top matching chunks → printing the exact grounded prompt → safely saying *"I don't know"* on a question that isn't in the docs.

---

## 2. Automatic RAG Scorecard (Runs Immediately!)

```bash
python3 03-hands-on-code/evaluate_rag.py
```

* **What you need:** Only Python (no installs, no API key).
* **What you'll see:** Runs 7 test cases (5 real policy questions + 2 unanswerable traps), scores **Recall@2**, **MRR**, **Keyword Grounding**, and **Refusal Accuracy**, and prints a **PASS / FAIL** gate.

---

## 3. Real Vector Database Example (ChromaDB + Permissions + Smart Updates)

```bash
pip install -r 03-hands-on-code/requirements.txt
python3 03-hands-on-code/production_rag_chroma.py
```

* **Optional real LLM replies:** Set `export OPENAI_API_KEY="sk-..."` before running. Even without an API key, it still runs real meaning-based search (`"money back"` ↔ `"refund"`) and permission checks locally!
* **What you'll see:**
  * Real meaning-based embeddings (`sentence-transformers/all-MiniLM-L6-v2`)
  * Saved local Vector Database (`ChromaDB`)
  * **Smart Updates (SHA-256)** — skips unchanged files and cleanly replaces updated ones
  * **Permission Filter (RBAC)** — blocks regular employees from retrieving confidential HR salary notes

---

[← Back to Home](../README.md) | [Play the 24-Question Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
