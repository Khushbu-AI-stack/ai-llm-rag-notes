# Chapter 4: Automated RAG Evaluation Pipeline (CI/CD for RAG)

> **Goal:** Bring the exact **scientific accuracy evaluation** mindset you use in SFT/ML training to RAG — build a **Golden Test Set**, score Retrieval & Generation automatically, and gate every change before shipping.

---

## 1. CI/CD Evaluation Workflow for RAG (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Never Tune RAG by "Vibes"</h3>
      <p>Without automated evaluation, changing chunk size or switching embedding models is pure guesswork.</p>
      <ol>
        <li><strong>Golden Test Dataset:</strong> Curate 50–100 real questions with <code>expected_sources</code>, <code>reference_answer</code>, and <em>unanswerable</em> edge cases.</li>
        <li><strong>Run Experiments (v1 vs v2):</strong> Test one change at a time (e.g., Chunk 500 → 300, or adding a Reranker).</li>
        <li><strong>Automated Scorer:</strong> Measure <strong>Retrieval</strong> (<code>Recall@K</code>, <code>MRR</code>) and <strong>Generation</strong> (<code>Faithfulness</code>, <code>Answer Relevance</code> via LLM-as-a-Judge / RAGAS).</li>
        <li><strong>Quality Gate:</strong> Only deploy v2 if scores improve without regressions!</li>
      </ol>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/11-rag-eval-cicd-pipeline.jpg" alt="Automated RAG Evaluation Pipeline (CI/CD for RAG)" width="100%" />
    </td>
  </tr>
</table>

---

## 2. What a Golden RAG Evaluation Dataset Looks Like

Keep a simple JSONL file in your repo (`eval_dataset.jsonl`) with **3 categories of questions**:
1. **Direct factual questions** (answer clearly in 1 doc)
2. **Hard / multi-part / exact-code questions** (e.g., `ERR_4092`, table values)
3. **Unanswerable / out-of-scope questions** (verifies the bot safely says *"I don't know"* instead of hallucinating!)

```json
[
  {
    "question": "How many days do I have to return a laptop?",
    "expected_sources": ["refund_policy.md"],
    "expected_keywords": ["14 days", "original packaging"],
    "should_refuse": false
  },
  {
    "question": "Does the company offer free gym membership?",
    "expected_sources": [],
    "expected_keywords": [],
    "should_refuse": true
  }
]
```

---

## 3. Essential Metrics Cheat Sheet

| Layer | Metric | Formula / Meaning | Target |
| :--- | :--- | :--- | :---: |
| **Retrieval** | **Recall@K** | % of test queries where the right source appears in Top-K | `> 90%` |
| **Retrieval** | **MRR** *(Mean Reciprocal Rank)* | Average of `1 / rank_of_first_correct_doc` (`1.0` = always #1, `0.5` = #2) | `> 0.80` |
| **Generation** | **Faithfulness** | % of claims in the answer supported strictly by `<context>` (no hallucination) | `> 95%` |
| **Generation** | **Answer Relevance** | Did the LLM directly answer what the user asked? | `> 90%` |
| **Safety** | **Refusal Accuracy** | % of unanswerable queries where the LLM correctly refused to guess | `> 95%` |

---

## 4. Popular Open-Source RAG Evaluation Frameworks

* **Custom Python Eval Script** *(Start here!)* — Fast, transparent, zero magic. Try our runnable [`evaluate_rag.py`](../03-hands-on-code/evaluate_rag.py) right now!
* **RAGAS** — Industry-standard library for Context Precision, Context Recall, Faithfulness, and Answer Relevancy.
* **DeepEval / TruLens / Promptfoo** — Great for integrating LLM-as-a-Judge tests directly into GitHub Actions CI/CD.

---

## 5. Run the Automated Evaluator in This Repo!

```bash
python3 03-hands-on-code/evaluate_rag.py
```

It runs a full Golden Test Set against our RAG pipeline and prints **Recall@K**, **MRR**, **Refusal Accuracy**, and a **PASS/FAIL quality gate**!

---

[← Previous: Chapter 3 — Agentic RAG & GraphRAG](./03-agentic-rag-and-graphrag.md) | [Home](../README.md) | [Next: Hands-On Code & Real ChromaDB RAG →](../03-hands-on-code/README.md)
