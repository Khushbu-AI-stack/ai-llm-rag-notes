# Chapter 4: Testing RAG Automatically Before Shipping

How do you know if changing your chunk size or switching models actually made your RAG app *better* — or accidentally broke something? Instead of guessing by hand, teams build a repeatable **Test Set** and an **Automatic Scorecard**.

---

## 1. Automatic Testing Workflow (Side-by-Side)

<table>
  <tr>
    <td width="46%" valign="top">
      <h3>Never Tune RAG by "Vibes"</h3>
      <p>Trying 2 questions by hand isn't enough — one tweak can fix one question and quietly break ten others.</p>
      <ol>
        <li><strong>Golden Test Set:</strong> Save 50–100 real questions along with the exact source file that contains each answer, plus tricky <em>unanswerable</em> questions.</li>
        <li><strong>Compare Versions (v1 vs. v2):</strong> Change one setting at a time (like chunk size or adding reranking) and re-run the same test set.</li>
        <li><strong>Automatic Scorecard:</strong> Score <strong>Search</strong> (did it find the right file?) and <strong>Writing</strong> (did it stay faithful and refuse to guess?).</li>
        <li><strong>Release Gate:</strong> Only ship v2 if scores go up with no broken answers!</li>
      </ol>
    </td>
    <td width="54%" valign="middle">
      <img src="../assets/images/11-rag-eval-cicd-pipeline.jpg" alt="Automated RAG Evaluation Pipeline (CI/CD for RAG)" width="100%" />
    </td>
  </tr>
</table>

---

## 2. What a Golden Test Set Looks Like

Keep a clean JSON file in your project with **3 kinds of test questions**:
1. **Simple direct questions** (answer clearly sits in one file)
2. **Tricky exact-detail questions** (like error code `ERR_4092` or numbers from a table)
3. **Unanswerable trap questions** (proves the AI honestly says *"I don't know"* instead of making things up!)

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

## 3. Five Key Scores Explained Simply

| Part Tested | Score Name | What It Actually Measures | Healthy Goal |
| :--- | :--- | :--- | :---: |
| **Search** | **Recall@K** | Out of all test questions, how often did the right file appear in the Top K results? | `> 90%` |
| **Search** | **MRR** *(Mean Reciprocal Rank)* | How high up did the right file land? (`1.0` = ranked #1, `0.5` = ranked #2) | `> 0.80` |
| **Writing** | **Faithfulness** | Are all facts in the reply truly supported by the retrieved notes (zero hallucination)? | `> 95%` |
| **Writing** | **Answer Relevance** | Did the AI directly answer what the user actually asked? | `> 90%` |
| **Safety** | **Refusal Accuracy** | On unanswerable trap questions, did the AI safely refuse instead of guessing? | `> 95%` |

---

## 4. Popular Tools for RAG Testing

* **A Simple Python Script** *(Best place to start!)* — Easy to read, zero hidden magic. Try our runnable [`evaluate_rag.py`](../03-hands-on-code/evaluate_rag.py) right now!
* **RAGAS** — Popular open-source library built specifically for RAG retrieval and faithfulness scores.
* **DeepEval / TruLens / Promptfoo** — Handy for running automated AI checks on every GitHub pull request.

---

## 5. Run the Automated Scorecard Right Now!

```bash
python3 03-hands-on-code/evaluate_rag.py
```

It runs all 7 test cases (5 answerable + 2 unanswerable traps) and prints **Recall@2**, **MRR**, **Keyword Grounding**, **Refusal Accuracy**, and a **PASS / FAIL** result!

---

[← Previous: Chapter 3 — Agentic RAG & GraphRAG](./03-agentic-rag-and-graphrag.md) | [Home](../README.md) | [Next: Try the Python Code →](../03-hands-on-code/README.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
