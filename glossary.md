# A–Z Glossary (Quick Cheat Sheet)

A simple, everyday-English reference for every AI, LLM, and RAG word used in this handbook.

| Term | Simple Definition | Everyday Analogy |
| :--- | :--- | :--- |
| **Agentic RAG** | RAG where an AI agent picks the right source (docs, SQL, or API), checks if the search results are good, and tries again if they aren't. | A careful researcher who checks multiple books and double-checks answers |
| **AI (Artificial Intelligence)** | Broad field of making computers do smart tasks (reading text, spotting fraud, recognizing faces). | Transportation |
| **AI Model** | A trained program made of learned numbers (weights) that turns inputs into predictions or answers. | Any Vehicle |
| **BM25** | Exact-word search scoring (great for error codes like `ERR_4092`, IDs, and product names). | The index at the back of a book |
| **Chunking** | Cutting long files into smaller overlapping paragraphs before saving them for search. | Turning a textbook into index cards |
| **Context Window** | The maximum amount of text an AI can look at in a single conversation turn. | The size of your working desk |
| **Cosine Similarity** | A score from `-1` to `1` showing how close two pieces of text are in meaning. | Checking how closely two arrows point in the same direction |
| **CRAG (Corrective RAG)** | A self-checking RAG loop that grades retrieved paragraphs and rewrites the search if they look off-topic. | Checking if you opened the right chapter before writing your answer |
| **Docling / Layout Parser** | A smart document reader that turns messy PDFs, columns, and tables into clean structured text. | Neatly retyping a messy scanned table |
| **DPO** | A simpler alternative to RLHF that teaches an AI using pairs of `(Better Answer vs. Worse Answer)`. | Showing side-by-side good vs. bad examples |
| **Embedding** | A list of numbers representing the *meaning* of a piece of text. | GPS coordinates for meaning |
| **Faithfulness** | Whether every claim in the AI's reply is truly backed by the retrieved notes (zero made-up facts). | Writing only what is actually in the open textbook |
| **Fine-Tuning** | Updating an AI's internal memory (weights) with your own training examples. | Studying for a closed-book exam |
| **Golden Test Set** | A saved list of test questions, expected source files, and unanswerable traps used to score RAG automatically. | The teacher's answer key |
| **GPT** | OpenAI's family of language models. *(ChatGPT is the app built around GPT!)* | Tesla Model 3 *(Uber is the app)* |
| **GraphRAG** | Combining a map of connected facts (Knowledge Graph) with RAG to answer multi-step and big-picture questions. | A detective board linking clues with red string |
| **Grounding** | Tying an AI's reply strictly to real source documents instead of letting it guess. | Showing your work with page numbers |
| **Hallucination** | When an AI sounds completely confident while making up a false fact. | Bluffing on an exam question |
| **Hybrid Search** | Combining exact-word search (BM25) + meaning search (Vectors) for higher accuracy. | Using both exact Ctrl+F and searching by meaning |
| **Incremental Sync** | Updating or deleting only files that changed (using file fingerprints) instead of re-indexing everything. | Swapping only edited pages in a binder |
| **LLM (Large Language Model)** | An AI trained on huge amounts of text and code to understand and write human language. | A Car (one specific kind of vehicle) |
| **Metadata Filtering** | Filtering search results by tags like `department`, `year`, or `user_role` before picking top matches. | Searching only inside one labeled shelf |
| **MRR (Mean Reciprocal Rank)** | A search score rewarding how high up the first right file appears (`1.0` = #1, `0.5` = #2). | Extra credit for finding the right page on the very first try |
| **Parameters / Weights** | The billions of learned numbers inside an AI that store its knowledge and skills. | Connections in a brain |
| **Pre-training** | Stage 1 of building an AI: reading billions of pages to learn language patterns. | Reading every book in the library |
| **Prompt Augmentation** | Putting the retrieved notes + strict "don't guess" rules right next to the user's question. | Handing the open textbook pages to the student |
| **RAG** | *Retrieval-Augmented Generation* — searching your live files first and handing the matching notes to the AI before it answers. | An open-book exam |
| **RBAC (Permissions)** | Restricting search results based on who is logged in so private docs never leak. | A security badge controlling which rooms you can enter |
| **Recall@K** | How often the right document shows up inside the Top K retrieved results. | Did the right page make it onto your desk? |
| **Reranker** | A second, more careful checker that re-orders the Top 20 search matches to keep the sharpest Top 3–5. | A careful proofreader picking the best references |
| **RLHF** | *Reinforcement Learning from Human Feedback* — improving an AI using human thumbs-up / thumbs-down preferences. | Coaching with human feedback |
| **Semantic Cache** | Saving answers to common questions so near-identical future questions return almost instantly. | Keeping a sticky note for frequently asked questions |
| **SFT** | *Supervised Fine-Tuning* — training an AI on clean `(Question → Good Answer)` examples. | Practicing with a solved workbook |
| **Temperature** | A creativity dial (`0.0` = strictly factual; `0.8+` = more creative/varied). | A creativity slider |
| **Token** | A small word piece processed by an AI (`1 token ≈ 3/4 of a word`). | Syllables or Lego bricks of text |
| **Vector Database** | A search database built to store meaning coordinates (embeddings) and find close matches fast. | A meaning-sorted library catalog |

---

[← Back to Home](./README.md) | [Play the 24-Question Quiz →](https://khushbu-ai-stack.github.io/ai-llm-rag-notes/quiz/)
