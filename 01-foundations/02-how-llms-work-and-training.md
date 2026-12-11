# Chapter 2: How LLMs Work & The Training Lifecycle (Pre-training, SFT, RLHF)

> **Goal:** Understand core LLM concepts (tokens, weights, context window, temperature, hallucination) and see right beside the diagram where **dataset training, accuracy checks, SFT, and RLHF** fit.

---

## 1. The 3-Stage LLM Training Lifecycle (Side-by-Side)

<table>
  <tr>
    <td width="48%" valign="top">
      <h3>How an LLM Is Built</h3>
      <ol>
        <li><strong>Pre-training → Base Model:</strong> Reads massive internet text &amp; code to predict the next token. Knows language &amp; code, <em>but doesn't follow chat instructions yet</em>.</li>
        <li><strong>SFT (Supervised Fine-Tuning) → Instruct Model:</strong> Trained on your curated <code>(Question → Ideal Answer)</code> dataset while evaluating accuracy. Teaches format, domain rules &amp; instructions.</li>
        <li><strong>RLHF / DPO (Alignment) → Chat-Ready LLM:</strong> Learns from human preference rankings (👍 vs 👎) so answers are helpful, safe, and aligned.</li>
      </ol>
      <p><strong>Key Takeaway:</strong> All 3 stages <strong>update the model's weights</strong> (changes the brain itself — needs datasets &amp; GPUs). <strong>RAG</strong> is different: it leaves weights untouched!</p>
    </td>
    <td width="52%" valign="middle">
      <img src="../assets/images/02-llm-training-lifecycle.jpg" alt="How an LLM is Trained: Pre-training, SFT and RLHF" width="100%" />
    </td>
  </tr>
</table>

---

## 2. How an LLM Generates Text (In 10 Seconds)

At its core, an LLM repeats **one loop**: *given input text, predict the most likely next token.*

```text
Input:   "The capital of France is"
Model:   Probabilities -> "Paris" (98.7%), "Lyon" (0.4%), ...
Output:  "Paris"
```

---

## 3. Five Essential LLM Building Blocks

| Term | Plain-English Definition | Practical Example |
| :--- | :--- | :--- |
| **Tokens** | Small text pieces an LLM reads/writes (`1 token ≈ 3/4 word`). | `"Hello world!"` = 3 tokens (`["Hello", " world", "!"]`). Pricing & speed are measured in tokens. |
| **Parameters (Weights)** | Billions of learned numbers inside the neural network (e.g., 8B, 70B). | Training/SFT/RLHF updates weights; **RAG never changes weights**. |
| **Context Window** | Max tokens the model can see in one request (like working RAM). | `System Prompt + Retrieved RAG Docs + Chat History + Output`. |
| **Temperature** | Randomness dial (`0.0` = factual, `0.8+` = creative). | Use `temperature = 0.0` for RAG, SQL, and JSON extraction. |
| **Hallucination** | Confidently inventing plausible-sounding false facts. | Asking about an internal API created yesterday → model guesses a fake URL. |

---

## 4. Training vs. RAG at a Glance

| Stage | Input Data | Main Goal | Updates Weights? |
| :--- | :--- | :--- | :---: |
| **1. Pre-training** | Trillions of raw tokens | Learn language & world knowledge | Yes |
| **2. SFT** | Curated `(Input, Ideal Output)` pairs | Follow instructions, domain format & task accuracy | Yes |
| **3. RLHF / DPO** | Preference pairs `(Chosen vs Rejected)` | Align with human quality, safety & tone | Yes |
| **4. RAG (Next!)** | External documents / DB at query time | Inject live, private, verifiable facts | **No** |

---

## 5. Quick Self-Check

1. Why does a Base Model (after Pre-training only) struggle as a chatbot? *(It only predicts text continuations—SFT + RLHF teach it to answer instructions.)*
2. What `temperature` should you start with in a factual RAG system? *(`0.0` to `0.2`.)*
3. Does SFT modify the model weights? *(Yes.)*

---

[← Previous: Chapter 1 — AI vs LLM vs GPT](./01-ai-vs-llm-vs-gpt.md) | [Home](../README.md) | [Next: Chapter 3 — Fine-Tuning vs RAG →](./03-finetuning-vs-rag.md)
