# Start Here: AI, LLMs & RAG in Plain English (Zero Jargon!)

> **For non-technical readers, beginners, recruiters, and PMs:** Read this 5-minute story first. No math, no code, no confusing buzzwords — just everyday analogies. Once this clicks, every technical chapter in this repo will feel effortless!

---

## 1. AI vs. LLM vs. ChatGPT (The Kitchen Analogy)
People mix these words up all the time, so here's the simplest picture:
- **AI (Cooking in general):** Any computer program that does something smart (spam filter, face unlock, self-driving car, chatbot).
- **LLM — Large Language Model (A Master Word-Chef):** A specific kind of AI that reads and writes **text and code**.
- **GPT / Claude / Gemini (Different Chef Brands):** Different companies' LLMs — just like Toyota, Honda, and Tesla are all cars.
- **ChatGPT (The Restaurant App):** The website/app where you actually talk to the chef.

---

## 2. How an AI Learns (3 Simple Steps)
Before an AI can help you at work, it goes through 3 stages:
1. **Pre-training (Reading the whole internet):** It reads billions of pages to learn grammar, facts, and coding patterns — like a student reading every book in a library.
2. **SFT — Supervised Fine-Tuning (Learning from good examples):** Humans show it thousands of clean *"Good Question → Good Answer"* examples so it learns how to be helpful instead of rambling.
3. **RLHF — Learning From Feedback (Thumbs Up / Thumbs Down):** Humans compare two answers and pick the better, safer one so the AI becomes polite, accurate, and trustworthy.

---

## 3. Why Normal AI "Hallucinates" (Makes Things Up)
Imagine asking a smart friend: *"What is our company's refund policy for opened laptops?"*
- Your friend has **never seen** your company's internal handbook.
- Because AI is trained to always sound confident and helpful, it might **guess** (*"Usually 30 days!"*) — even when your real policy says **14 days**.
- That confident guessing is called a **Hallucination**.

---

## 4. What Is RAG? (The Open-Book Exam!)
You have two ways to teach an AI your company's private policies:
- **Fine-Tuning = Closed-Book Exam:** Force the AI to memorize everything into its brain. Slow, expensive, and outdated the moment a policy changes next week.
- **RAG (Retrieval-Augmented Generation) = Open-Book Exam:** Leave the AI's brain untouched. Every time someone asks a question:
  1. Look up the **exact right paragraph** in your company's live handbook (**Retrieval**).
  2. Hand that exact paragraph to the AI along with the question (**Augmentation**).
  3. Tell the AI: *"Answer ONLY using this paragraph, and cite the page number. If the answer isn't here, say 'I don't know.'"* (**Generation**).

**Result:** Accurate, up-to-date answers with sources — and way fewer made-up facts!

---

## 5. How Does the AI Find the Right Paragraph? (The Magic Library)
You don't hand the AI a 500-page PDF every time someone asks a 1-sentence question. Instead:
1. **Chunking (Index Cards):** You cut long PDFs into small, bite-sized paragraphs ("index cards"), repeating 1–2 sentences at the edges (**overlap**) so no sentence gets awkwardly chopped in half.
2. **Embeddings (Sorting by Meaning, Not Alphabet):** Normally, `Ctrl+F` fails if your document says *"reimbursement"* and the user types *"money back"*. An embedding model converts every index card into a secret "meaning coordinate" so *"money back"* and *"refund"* sit right next to each other.
3. **Vector Database (The Magic Library Shelf):** Stores all those meaning coordinates so when a user asks a question, the librarian pulls the **Top 3–5 matching cards** in milliseconds.

---

## 6. How Do We Know If Our RAG System Is Actually Good?
Even in an open-book exam, **two different things can go wrong** — so good teams test both separately:
1. **Did the librarian pull the right card?** *(Retrieval check — e.g., Recall@K)*  
   If the librarian handed the AI the *Wi-Fi password* card instead of the *Refund policy* card, the AI can't possibly answer right!
2. **Did the student stick strictly to the card?** *(Faithfulness / Hallucination check)*  
   If the card clearly says *"14 days"* and the AI still writes *"30 days"*, the AI hallucinated!
3. **Did the student say "I don't know" when the answer wasn't in the book?** *(Refusal check)*  
   Ask *"What is the Tokyo office Wi-Fi password?"* when it isn't in the docs — a trustworthy AI must refuse instead of guessing!

---

## Where to Go Next
- **Check your understanding right now:** Open **[quiz/index.html](./quiz/index.html)** in your browser (or run `python3 quiz/quiz_cli.py`) for a 24-question interactive quiz with plain-English explanations!
- Want visuals + diagrams? Go back to the **[Visual Guide Home](./README.md)**.
- Want to see this running in **zero-dependency Python**? Jump to **[03-hands-on-code/minimal_rag_from_scratch.py](./03-hands-on-code/minimal_rag_from_scratch.py)** and **[evaluate_rag.py](./03-hands-on-code/evaluate_rag.py)**.
- Stuck on a buzzword? Check the **[Glossary](./glossary.md)**.
