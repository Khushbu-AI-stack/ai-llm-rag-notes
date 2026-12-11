# AI, LLM & RAG Glossary (Quick Cheat Sheet)

> A fast A–Z reference of every important term you will encounter as an LLM / RAG Software Engineer.

| Term | Plain-English Definition | Everyday Analogy |
| :--- | :--- | :--- |
| **Agentic RAG** | RAG where an LLM agent decides which DB/tool to search, grades retrieved chunks, and retries if results are weak. | A researcher who checks multiple books and double-checks answers |
| **AI (Artificial Intelligence)** | Broad field of making machines perform smart tasks (vision, speech, decisions, text). | Transportation |
| **AI Model** | A trained program made of learned numbers (weights) that maps inputs to predictions/outputs. | Any Vehicle |
| **BM25** | Classic keyword-based ranking algorithm (great for exact IDs, codes, names). | Book index at the back |
| **Chunking** | Splitting long documents into smaller, overlapping text pieces before indexing. | Slicing a book into index cards |
| **Context Window** | Max tokens an LLM can process at once (prompt + retrieved chunks + output). | Working desk size / RAM |
| **Cosine Similarity** | Math formula (`-1` to `1`) measuring how similar two embedding vectors are in meaning. | Measuring the angle between two arrows |
| **CRAG (Corrective RAG)** | Self-correcting RAG pattern that grades retrieved chunks and rewrites/retries if relevance is low. | Checking if you opened the right chapter before answering |
| **Docling / Layout Parser** | Structure-aware parser that turns messy PDFs, tables, and multi-column docs into clean Markdown. | Neatly retyping a messy scanned table |
| **DPO (Direct Preference Optimization)** | Simpler alternative to RLHF that aligns models using `(chosen, rejected)` answer pairs. | Showing "good vs bad" examples |
| **Embedding** | A vector (list of numbers) representing the semantic meaning of text. | GPS coordinates for meaning |
| **Faithfulness** | Whether an LLM's answer stays 100% loyal to the retrieved context (no made-up facts). | Quoting only what's in the textbook |
| **Fine-Tuning** | Updating an existing model's weights on a specialized dataset (SFT, LoRA, RLHF). | Studying for a closed-book exam |
| **Golden Dataset** | Curated test set of `(Question, Expected Sources, Reference Answer)` used to measure RAG accuracy in CI/CD. | Answer key for automated grading |
| **GPT** | OpenAI's family of LLMs (*Generative Pre-trained Transformer*). *(ChatGPT is the app!)* | Tesla Model 3 *(Uber is the app)* |
| **GraphRAG** | Combining Knowledge Graphs (entities + relationships) with RAG to answer multi-hop and global questions. | Detective corkboard connecting clues with red string |
| **Grounding** | Anchoring an LLM's answer in verified external source documents. | Showing your work with citations |
| **Hallucination** | When an LLM confidently invents false or unsupported information. | Bluffing on an exam question |
| **Hybrid Search** | Combining Keyword Search (BM25) + Vector Search (Embeddings) for higher retrieval accuracy. | Using both the table of contents and semantic intuition |
| **Incremental Sync** | Updating/deleting only changed documents in a Vector DB using content hashes (avoiding full re-indexing). | Replacing only edited pages in a binder |
| **LLM (Large Language Model)** | A Deep Learning AI model (Transformer) trained on huge text/code corpora to understand and generate language. | A Car (a specific type of vehicle) |
| **Metadata Filtering** | Filtering vector search results by structured fields (`date`, `department`, `user_role`). | Searching only inside one shelf |
| **MRR (Mean Reciprocal Rank)** | Retrieval metric measuring how high up (`1/rank`) the first correct chunk appears. | Bonus points for finding the answer on the first try |
| **Parameters / Weights** | The billions of learned numbers inside a neural network that store its skills. | Synapses in a brain |
| **Pre-training** | Stage 1 of LLM creation: next-token prediction on massive text corpora → creates a Base Model. | Reading the entire library |
| **Prompt Augmentation** | Injecting retrieved context chunks + grounding rules alongside the user's question. | Handing open textbook pages to the student |
| **RAG (Retrieval-Augmented Generation)** | Fetching relevant external docs at query time and feeding them to an LLM to answer accurately. | Open-book exam |
| **RBAC (Role-Based Access Control)** | Enforcing user document permissions inside the Vector DB query filter before the LLM sees any text. | Security badge restricting which rooms you can enter |
| **Recall@K** | % of queries where the ground-truth relevant document appears within the Top-K retrieved chunks. | Did the right page make it onto your desk? |
| **Reranker** | A specialized model that re-scores Top-20 retrieved chunks to pick the sharpest Top 3–5. | A second careful proofreader |
| **RLHF** | *Reinforcement Learning from Human Feedback* — aligning LLM outputs with human preferences. | Coaching with 👍 / 👎 feedback |
| **Semantic Caching** | Caching previous `(query_embedding → answer)` pairs to answer near-identical questions instantly. | Reusing a sticky note for a FAQ |
| **SFT** | *Supervised Fine-Tuning* — training a model on curated `(input, ideal_output)` pairs. | Practicing with an answer key |
| **Temperature** | Controls output randomness (`0.0` = factual/deterministic; `0.8+` = creative). | Creativity dial |
| **Token** | Sub-word piece processed by an LLM (`1 token ≈ 3/4 word`). | Syllables / Lego bricks of text |
| **Vector Database** | Database optimized to store embeddings and run fast similarity search (FAISS, Chroma, pgvector, Qdrant). | Semantic library catalog |

---

[← Back to Home](./README.md)
