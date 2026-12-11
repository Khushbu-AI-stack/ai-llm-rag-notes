# Chapter 2: How LLMs Work & How They Are Trained

How does a computer program go from knowing nothing to holding a natural conversation and writing code? Here is the full lifecycle in simple steps.

---

## 1. The 3 Stages of Building an LLM (Side-by-Side)

<table>
  <tr>
    <td width="48%" valign="top">
      <h3>How an LLM Learns</h3>
      <ol>
        <li><strong>Pre-training (Reading the Library):</strong> The model reads billions of pages of books, websites, and code to practice predicting the next word. After this step it knows language, <em>but doesn't know how to act like a helpful assistant yet</em>.</li>
        <li><strong>SFT — Supervised Fine-Tuning (Practicing With Good Examples):</strong> Humans train it on thousands of clean <code>Question → Good Answer</code> pairs so it learns to follow instructions clearly.</li>
        <li><strong>RLHF (Learning From Feedback):</strong> Humans compare answers and give 👍 to helpful, honest, safe replies and 👎 to bad ones — teaching the AI good judgment.</li>
      </ol>
      <p><strong>Remember:</strong> All 3 steps change the model's internal memory (its <em>weights</em>). <strong>RAG</strong> is different — it never touches the model's weights!</p>
    </td>
    <td width="52%" valign="middle">
      <img src="../assets/images/02-llm-training-lifecycle.jpg" alt="How an LLM is Trained: Pre-training, SFT and RLHF" width="100%" />
    </td>
  </tr>
</table>

---

## 2. How an LLM Writes a Reply (In 10 Seconds)

Under the hood, an LLM repeats **one simple loop**: *look at all the words so far, and pick the most likely next piece of text.*

```text
Input:   "The capital of France is"
Model:   "Paris" (98.7% likely), "Lyon" (0.4% likely), ...
Output:  "Paris"
```

---

## 3. Five Key Words You Will Hear Everywhere

| Word | What It Really Means | Everyday Example |
| :--- | :--- | :--- |
| **Tokens** | Small word pieces the AI reads and writes (`1 token ≈ 3/4 of a word`). | `"Hello world!"` splits into 3 small pieces. Speed and API cost depend on how many tokens you send. |
| **Weights (Parameters)** | Billions of saved numbers inside the AI that store everything it learned. | Training updates these numbers. RAG leaves them completely unchanged. |
| **Context Window** | The maximum amount of text the AI can look at in one message (like the size of your desk). | Holds your instructions + retrieved documents + chat history + reply. |
| **Temperature** | A creativity dial (`0.0` = strictly factual, `0.8+` = more creative/varied). | Set to `0.0` for company Q&A so the AI sticks to the facts. |
| **Hallucination** | When the AI sounds 100% confident while making up a false fact. | Asking about a private policy created yesterday → the AI guesses a fake answer. |

---

## 4. Training vs. RAG at a Glance

| Stage | What You Give It | Main Purpose | Changes the AI's Brain? |
| :--- | :--- | :--- | :---: |
| **1. Pre-training** | Billions of raw web & book pages | Learn language and general knowledge | Yes |
| **2. SFT** | Clean `(Question, Ideal Answer)` examples | Follow instructions and specific formats | Yes |
| **3. RLHF** | Pairs of `(Better Answer vs. Worse Answer)` | Be helpful, polite, honest, and safe | Yes |
| **4. RAG (Next!)** | Live company files searched at question time | Answer using private, up-to-date facts | **No** |

---

## 5. Quick Self-Check

1. Why doesn't Pre-training alone make a good chatbot? *(It only predicts how text continues — SFT and RLHF teach it to answer questions helpfully.)*
2. What `temperature` works best for factual company Q&A? *(`0.0` to `0.2`, so it doesn't invent things.)*
3. Does RAG change the AI's weights? *(No — RAG only hands the AI fresh notes to read right before answering.)*

---

[← Previous: Chapter 1 — AI vs LLM vs GPT](./01-ai-vs-llm-vs-gpt.md) | [Home](../README.md) | [Next: Chapter 3 — Fine-Tuning vs RAG →](./03-finetuning-vs-rag.md) | [Play Live Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
