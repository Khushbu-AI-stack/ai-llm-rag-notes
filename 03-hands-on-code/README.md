# Hands-On RAG Code & Automated Evaluation

This folder gives you **3 progressive, runnable Python scripts** — from pure-Python math all the way to a real ChromaDB + Neural Embeddings + RBAC stack and automated CI/CD evaluation.

---

## 1. Zero-Dependency RAG From Scratch (Run Immediately!)

```bash
python3 03-hands-on-code/minimal_rag_from_scratch.py
```

* **Needs:** Nothing (Python standard library only, zero API keys).
* **Shows:** Overlap chunking → TF-IDF vectors → Cosine Similarity → Grounded `<context>` prompt → Safe *"I don't know"* refusal.

---

## 2. Automated RAG Evaluation Pipeline (Run Immediately!)

```bash
python3 03-hands-on-code/evaluate_rag.py
```

* **Needs:** Nothing (Python standard library only).
* **Shows:** Runs a 7-case **Golden Dataset** (answerable + exact error codes + unanswerable edge cases), computes **Recall@K**, **MRR**, **Keyword Grounding**, and **Refusal Accuracy**, and exits with a CI/CD **PASS/FAIL** quality gate!

---

## 3. Production-Style RAG With ChromaDB, Neural Embeddings & RBAC

```bash
pip install -r 03-hands-on-code/requirements.txt
python3 03-hands-on-code/production_rag_chroma.py
```

* **Optional (real LLM generation):** Set `export OPENAI_API_KEY="sk-..."` before running. Without an API key, it runs in offline retrieval mode so you can still test real neural semantic search (`"money back"` ↔ `"refund"`) and RBAC security!
* **Shows:**
  * Real dense neural embeddings (`sentence-transformers/all-MiniLM-L6-v2`)
  * Persistent Vector DB (`ChromaDB`)
  * **Incremental SHA-256 Sync** (skips unchanged docs, replaces updated docs cleanly)
  * **RBAC Security Filter** (`employee` cannot retrieve `hr_admin` confidential salary docs!)

---

[← Back to Home](../README.md) | [← Part 4: Automated RAG Evaluation](../04-production-and-nextgen-rag/04-automated-rag-eval-pipeline.md)
