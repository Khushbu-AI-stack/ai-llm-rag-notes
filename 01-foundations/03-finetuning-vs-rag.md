# Chapter 3: Fine-Tuning (SFT / RLHF) vs. RAG

> **Goal:** Understand **why** you need RAG even when you already do SFT/RLHF—using the **Closed-Book vs. Open-Book Exam** comparison right next to the diagram.

---

## 1. Closed-Book Exam vs. Open-Book Exam (Side-by-Side)

<table>
  <tr>
    <td width="48%" valign="top">
      <h3>Fine-Tuning vs. RAG</h3>
      <p>Imagine asking: <em>"What is our December 2026 refund policy?"</em></p>
      <ul>
        <li><strong>Fine-Tuning (Closed-Book Exam):</strong> Knowledge is baked into weights during training. If policy changes from 30 days to 14 days today, the model guesses the old answer until you retrain!</li>
        <li><strong>RAG (Open-Book Exam):</strong> Model weights stay frozen. At query time, your app <strong>searches your docs</strong>, grabs the exact snippet (<code>14-day refund</code>), and hands it to the LLM to answer with citations.</li>
      </ul>
      <p><strong>Simple Rule:</strong></p>
      <ul>
        <li>Use <strong>Fine-Tuning</strong> to teach <strong>HOW</strong> to behave (style, tone, format).</li>
        <li>Use <strong>RAG</strong> to give <strong>WHAT</strong> to know (live, private, verifiable facts).</li>
        <li>In production, teams often <strong>combine both</strong>!</li>
      </ul>
    </td>
    <td width="52%" valign="middle">
      <img src="../assets/images/03-finetuning-vs-rag.jpg" alt="Fine-Tuning vs RAG: Closed-Book vs Open-Book Exam" width="100%" />
    </td>
  </tr>
</table>

---

## 2. Detailed Comparison Table

| Dimension | Fine-Tuning (SFT / RLHF) | RAG |
| :--- | :--- | :--- |
| **Updates Model Weights?** | Yes (new checkpoint) | No (uses existing LLM as-is) |
| **Data Freshness** | Stale after training; requires retraining | Real-time / instant updates |
| **Hallucination Control** | Still prone to guessing facts | Strongly reduced via grounding + citations |
| **Source Citations** | Hard ("black box" memory) | Easy (links to exact file & page) |
| **User Access Control** | Very hard (data merged in weights) | Easy (filter search by `user_role`) |
| **Upfront Cost & Effort** | High (datasets + GPUs + evals) | Low to Medium (index + vector DB) |

---

## 3. Decision Flowchart: Which Should You Pick?

```text
                     Start: LLM isn't giving the right answer
                                        │
                                        ▼
               Does it just need clearer instructions / examples?
                     ├── YES ──► PROMPT ENGINEERING first (fastest & cheapest)
                     └── NO
                          │
                          ▼
             Is it missing PRIVATE, LIVE, or VERIFIABLE FACTS?
                     ├── YES ──► Use RAG (Open-Book Exam)
                     └── NO
                          │
                          ▼
       Does it struggle with DOMAIN STYLE, FORMAT, or SPECIALIZED SKILL?
                     ├── YES ──► Use FINE-TUNING (SFT / RLHF / DPO)
                     └── BOTH? ─► COMBINE THEM! (Fine-Tuned LLM + RAG)
```

---

## 4. Real-World Examples

1. **Internal HR & IT Helpdesk Bot** → **RAG** *(policies change often and need source links)*.
2. **Strict Medical/Legal JSON Extractor** → **Fine-Tuning (SFT)** *(needs fast, consistent schema output)*.
3. **Enterprise Customer Support AI** → **Fine-Tuning + RAG** *(SFT/RLHF for brand voice + RAG for live order status and return policy)*.

---

## 5. Quick Self-Check

1. Product prices change every Friday. Fine-tune every Friday or use RAG? *(RAG — update the index instantly.)*
2. Can RAG and Fine-Tuning be used together? *(Yes — Fine-Tuning for behavior/style, RAG for live facts.)*

---

[← Previous: Chapter 2 — How LLMs Work & Training](./02-how-llms-work-and-training.md) | [Home](../README.md) | [Next: Part 2 — RAG Architecture Overview →](../02-rag-from-scratch/01-rag-architecture.md)
