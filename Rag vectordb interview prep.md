# 🧠 RAG & Vector Database — Interview Q&A

> Mid-level (2–5 yrs) | Quick Revision Format

---

## 📚 Table of Contents

* [RAG Fundamentals](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#rag-fundamentals)
* [Retrieval &amp; Chunking](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#retrieval--chunking)
* [Vector Databases](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#vector-databases)
* [Embeddings](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#embeddings)
* [Similarity Search](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#similarity-search)
* [RAG Evaluation](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#rag-evaluation)
* [Advanced RAG Techniques](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#advanced-rag-techniques)
* [RAG vs Fine-tuning](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#rag-vs-fine-tuning)
* [Real-world Challenges](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#real-world-challenges)
* [Quick Cheatsheet](https://claude.ai/chat/9d0f0e70-0908-4ed4-937a-4635ac459c59#quick-cheatsheet)

---

## RAG Fundamentals

**Q1. What is RAG?**

> RAG (Retrieval-Augmented Generation) is a technique where relevant documents are retrieved from an external knowledge base and passed as context to an LLM to generate accurate, grounded answers — instead of relying solely on the model's training data.

---

**Q2. What problem does RAG solve?**

> LLMs have a knowledge cutoff and hallucinate on domain-specific or recent data. RAG solves this by dynamically injecting relevant, up-to-date context at query time without retraining the model.

---

**Q3. What are the two main components of RAG?**

> **Retriever** — finds the most relevant documents from a knowledge base using similarity search.
> **Generator** — the LLM that reads the retrieved context and produces an answer.

---

**Q4. What is the basic RAG pipeline flow?**

```
User Query
    ↓
Embed the query (query vector)
    ↓
Search vector DB for similar chunks
    ↓
Retrieve top-k chunks
    ↓
Build prompt: [System + Context chunks + User Query]
    ↓
LLM generates answer
```

---

**Q5. What is a knowledge base in RAG?**

> A collection of documents (PDFs, web pages, internal docs) that are pre-processed, chunked, embedded, and stored in a vector database. The retriever searches this at query time.

---

**Q6. What is the difference between open-book and closed-book LLM?**

> **Closed-book** — LLM answers from its training data alone (no external context).
> **Open-book** — LLM uses retrieved external documents (RAG) to answer. More accurate for domain-specific or recent questions.

---

**Q7. When should you use RAG over fine-tuning?**

> Use RAG when: data changes frequently, domain is highly specific, you need source citations, or you have limited GPU budget.
> Use fine-tuning when: you want to change the model's tone/style/behavior, or tasks require specialized reasoning not achievable through prompting.

---

## Retrieval & Chunking

**Q8. What is chunking in RAG?**

> Splitting large documents into smaller, manageable pieces before embedding. Each chunk is embedded and stored separately in the vector DB. At query time, the most relevant chunks are retrieved.

---

**Q9. What chunking strategies exist?**

> * **Fixed-size** — split every N characters/tokens (simple, fast)
> * **Sentence-based** — split at sentence boundaries (preserves meaning)
> * **Paragraph-based** — split at paragraph breaks
> * **Semantic chunking** — group sentences by meaning similarity
> * **Recursive character splitting** — LangChain default; tries multiple separators in order

---

**Q10. What is chunk overlap and why is it used?**

> A small overlap (e.g. 50–100 tokens) between consecutive chunks ensures that context spanning a chunk boundary is not lost. Without overlap, a sentence split across two chunks might be missed by retrieval.

---

**Q11. What is the ideal chunk size?**

> There is no universal answer — it depends on the use case. Typically 256–512 tokens works well. Smaller chunks = more precise retrieval; larger chunks = more context per result. Always test and evaluate.

---

**Q12. What is the difference between sparse and dense retrieval?**

> **Sparse retrieval** (BM25, TF-IDF) — keyword-based, fast, no embeddings needed. Good for exact keyword matches.
> **Dense retrieval** — embedding-based similarity search. Good for semantic meaning. Slower but more powerful.

---

**Q13. What is hybrid retrieval?**

> Combining sparse (BM25) and dense (embedding) retrieval, then merging results. Gives the best of both — keyword precision + semantic understanding. Tools: Weaviate, Pinecone Hybrid, Elasticsearch.

---

**Q14. What is re-ranking in RAG?**

> After initial retrieval, a **cross-encoder** re-scores the top-k results by reading query + document together for higher accuracy. It's slower but significantly improves result quality. Common models: `cross-encoder/ms-marco-MiniLM`.

---

**Q15. What is the difference between top-k and threshold-based retrieval?**

> **top-k** — always returns the k most similar chunks regardless of score.
> **Threshold-based** — only returns chunks whose similarity score exceeds a minimum value. Avoids returning irrelevant results when no good match exists.

---

**Q16. What is a retrieval pipeline vs a reranking pipeline?**

> **Retrieval pipeline** — embed query → ANN search → return top-k chunks.
> **Reranking pipeline** — retrieval pipeline → cross-encoder scores each result → reorder → return top-n. More accurate, used in production RAG.

---

## Vector Databases

**Q17. What is a vector database?**

> A database optimized to store, index, and search high-dimensional vectors (embeddings) efficiently. Unlike traditional DBs that search by exact match, vector DBs search by similarity.

---

**Q18. Name popular vector databases and their key traits.**

| DB                 | Key trait                                        |
| ------------------ | ------------------------------------------------ |
| **Pinecone** | Managed, production-ready, easy to use           |
| **Weaviate** | Open-source, hybrid search, GraphQL              |
| **Qdrant**   | Open-source, Rust-based, fast, filtering         |
| **Chroma**   | Lightweight, great for local/dev use             |
| **FAISS**    | Facebook library, in-memory, no persistence      |
| **Milvus**   | Scalable, cloud-native, open-source              |
| **pgvector** | PostgreSQL extension, good for existing PG users |

---

**Q19. What is an index in a vector database?**

> A data structure that organizes vectors to enable fast approximate nearest neighbor (ANN) search. Without an index, you'd compare the query against every vector (brute-force), which is too slow at scale.

---

**Q20. What is HNSW and why is it popular?**

> **Hierarchical Navigable Small World** — a graph-based ANN index. Builds a layered graph where each node connects to nearby vectors. Very fast search with high recall. Default index in most vector DBs (Pinecone, Qdrant, Weaviate).

---

**Q21. What is IVF (Inverted File Index)?**

> Clusters vectors into groups (using k-means). At search time, only the nearest clusters are searched instead of all vectors. Faster than brute-force; used in FAISS. Trade-off: recall drops if the right cluster is missed.

---

**Q22. What is the difference between exact search and ANN search?**

> **Exact** — compares query to every vector, returns guaranteed nearest neighbors. Accurate but O(n) slow.
> **ANN (Approximate Nearest Neighbor)** — uses an index to find *approximate* nearest neighbors much faster. Slight accuracy trade-off, acceptable for RAG at scale.

---

**Q23. What is metadata filtering in vector DBs?**

> Filtering results by structured fields (e.g. `date > 2024`, `department = "finance"`) alongside vector similarity. Allows scoped search — e.g. only retrieve chunks from a specific document or user. Supported in Pinecone, Qdrant, Weaviate.

---

**Q24. What is a namespace in Pinecone?**

> A logical partition within a Pinecone index. Vectors in different namespaces are isolated — queries only search within the specified namespace. Useful for multi-tenant applications (one namespace per customer).

---

**Q25. How do you handle vector DB updates when source documents change?**

> * Delete old vectors by document ID and re-embed + re-insert.
> * Store document metadata (source URL, version) alongside vectors to track what needs updating.
> * Use a scheduled pipeline to detect changed files and refresh their chunks.

---

## Embeddings

**Q26. What is an embedding?**

> A dense numerical vector that represents the semantic meaning of text. Similar texts produce vectors that are close together in vector space. Embeddings are the bridge between language and math.

---

**Q27. What are popular embedding models?**

| Model                            | Notes                             |
| -------------------------------- | --------------------------------- |
| `text-embedding-ada-002`       | OpenAI, 1536 dims, widely used    |
| `text-embedding-3-small/large` | OpenAI, newer, better performance |
| `sentence-transformers`        | Open-source, fast, many variants  |
| `bge-large-en`                 | BAAI, top open-source for English |
| `e5-large`                     | Microsoft, strong multilingual    |
| `Cohere Embed`                 | Good multilingual, API-based      |

---

**Q28. What is embedding dimensionality and why does it matter?**

> The size of the vector (e.g. 768, 1536 dims). Higher dimensionality = more expressive but more memory and slower search. Lower dimensionality = faster but may lose semantic nuance. Match the dimensionality to your scale and accuracy requirements.

---

**Q29. Should you use the same embedding model for indexing and querying?**

> **Yes, always.** If you index with `text-embedding-ada-002` but query with a different model, the vector spaces won't align and similarity scores will be meaningless.

---

**Q30. What is the difference between query embedding and document embedding?**

> Some models (like `e5`, `bge`) are asymmetric — they use different prefixes for queries (`query:`) and documents (`passage:`). This improves retrieval accuracy. Always check your model's documentation for the correct usage pattern.

---

**Q31. What is semantic similarity vs lexical similarity?**

> **Lexical** — based on shared words/tokens (BM25, TF-IDF). "car" and "automobile" would not match.
> **Semantic** — based on meaning via embeddings. "car" and "automobile" would be very similar. RAG uses semantic similarity for better recall.

---

## Similarity Search

**Q32. What are the three main similarity metrics?**

| Metric                       | Measures               | Best for                           |
| ---------------------------- | ---------------------- | ---------------------------------- |
| **Cosine similarity**  | Angle between vectors  | Text/NLP (direction = meaning)     |
| **Euclidean distance** | Straight-line distance | Spatial, image, audio data         |
| **Dot product**        | Alignment × magnitude | Normalized vectors, fast retrieval |

---

**Q33. Why is cosine similarity preferred for text embeddings?**

> Text embeddings encode meaning in the *direction* of the vector, not the magnitude. Cosine similarity ignores magnitude and measures only the angle — so two documents about the same topic score high regardless of their length.

---

**Q34. What does "normalized embedding" mean?**

> A vector whose magnitude (length) equals 1. When embeddings are normalized, dot product and cosine similarity give the same result. Many embedding models output normalized vectors by default.

---

## RAG Evaluation

**Q35. How do you evaluate a RAG system?**

> Use automated frameworks like **RAGAS** or **TruLens** that measure:
>
> * **Faithfulness** — does the answer stick to the retrieved context?
> * **Answer relevancy** — does the answer address the question?
> * **Context precision** — are the retrieved chunks relevant?
> * **Context recall** — did retrieval capture all needed information?

---

**Q36. What is RAGAS?**

> An open-source RAG evaluation framework. You pass `question`, `answer`, `contexts`, and `ground_truth` — it returns LLM-judged scores for faithfulness, relevancy, and precision. Helps detect hallucinations and weak retrieval.

```python
from ragas import evaluate
from datasets import Dataset

data = {
    "question": ["What is RAG?"],
    "answer": ["RAG stands for Retrieval-Augmented Generation"],
    "contexts": [["RAG retrieves documents to ground LLM responses"]],
    "ground_truth": ["RAG is a technique combining retrieval with generation"]
}
result = evaluate(Dataset.from_dict(data))
```

---

**Q37. What is faithfulness in RAG evaluation?**

> Measures whether every claim in the generated answer is supported by the retrieved context. A faithfulness score of 1.0 means no hallucination — the model only stated what the context supports.

---

**Q38. What is context precision vs context recall?**

> **Context precision** — of the chunks retrieved, how many were actually relevant? (quality of retrieval)
> **Context recall** — of all the information needed to answer, how much was captured in the retrieved chunks? (coverage of retrieval)

---

**Q39. What is LLM-as-a-judge?**

> Using an LLM (e.g. GPT-4) to evaluate the quality of another LLM's output. RAGAS uses this internally — it asks the judge model whether the answer is faithful to the context. Cost-effective alternative to human annotation.

---

**Q40. What metrics help detect hallucination in RAG?**

> * **Faithfulness score** (RAGAS) — low score = hallucination
> * **Answer-context entailment** — does the answer logically follow from context?
> * **Human review** — gold standard but expensive
> * **Grounding check** — verify every factual claim maps to a retrieved source

---

## Advanced RAG Techniques

**Q41. What is naive RAG vs advanced RAG?**

> **Naive RAG** — simple pipeline: embed → retrieve → generate. Works for basic use cases.
> **Advanced RAG** — adds query rewriting, re-ranking, multi-step retrieval, parent-child chunking, and self-reflection to handle complex queries and improve accuracy.

---

**Q42. What is query rewriting/expansion?**

> Before searching, the query is rewritten or expanded by an LLM to be more precise or to generate multiple variants. This improves recall when the user's query is vague or uses different vocabulary than the documents.

```
Original: "fix login bug"
Rewritten: "authentication failure, login error, session token issue"
```

---

**Q43. What is HyDE (Hypothetical Document Embedding)?**

> Instead of embedding the user query directly, ask the LLM to generate a *hypothetical* ideal answer first, then embed that answer and use it for retrieval. The hypothesis is often closer in embedding space to the real document than the short user query.

---

**Q44. What is multi-query retrieval?**

> Generate multiple rephrased versions of the query using an LLM, retrieve chunks for each version, then deduplicate and merge results. Improves recall for ambiguous or multi-faceted questions.

---

**Q45. What is parent-child chunking (small-to-big retrieval)?**

> Store small chunks for precise retrieval, but return their larger parent chunks to the LLM for richer context. Retrieval benefits from specificity; generation benefits from context — this technique gives you both.

---

**Q46. What is a sentence window retrieval?**

> Retrieve at the sentence level (small, precise chunks) but expand the context window by also returning the surrounding sentences (e.g. ±2 sentences). Balances precision and context richness.

---

**Q47. What is self-RAG / agentic RAG?**

> The LLM itself decides *when* to retrieve, *what* to retrieve, and *whether* the retrieved content is good enough. Uses reflection tokens like `[Retrieve]`, `[Relevant]`, `[Supported]`. More accurate than fixed retrieval pipelines for complex queries.

---

**Q48. What is a RAG pipeline with memory?**

> Augments RAG with conversation history — previous turns are stored and injected into context so the LLM can answer follow-up questions coherently. Often implemented with a sliding window of recent messages or a summary of older turns.

---

**Q49. What is document hierarchy / knowledge graph RAG?**

> Instead of flat chunks, documents are stored as structured graphs (entities + relationships). Retrieval follows the graph to find related facts. Better for complex multi-hop questions that span multiple documents.

---

**Q50. What is contextual compression?**

> After retrieving chunks, pass them through a compressor (another LLM call) that extracts only the sentences relevant to the query. Reduces prompt size and noise, improving answer quality. Available in LangChain as `ContextualCompressionRetriever`.

---

## RAG vs Fine-tuning

**Q51. RAG vs fine-tuning — when to use which?**

| Criteria                      | RAG         | Fine-tuning |
| ----------------------------- | ----------- | ----------- |
| Data changes often            | ✅          | ❌          |
| Need citations/sources        | ✅          | ❌          |
| Limited GPU budget            | ✅          | ❌          |
| Change model behavior/tone    | ❌          | ✅          |
| Very specific reasoning style | ❌          | ✅          |
| Low latency needed            | ❌ (slower) | ✅          |

---

**Q52. Can you combine RAG and fine-tuning?**

> Yes. Fine-tune the model on domain-specific format/reasoning, then use RAG to supply up-to-date facts at inference time. This is the most powerful approach for production domain-specific assistants.

---

## Real-world Challenges

**Q53. What are common failure modes in RAG?**

> * **Bad chunking** — splitting mid-sentence loses context
> * **Wrong embedding model** — mismatch between query and doc embedding spaces
> * **Retrieval misses** — relevant docs not retrieved (low recall)
> * **Context overflow** — too many chunks exceed LLM context window
> * **Hallucination** — LLM ignores retrieved context and makes up an answer
> * **Stale index** — vector DB not updated when source docs change

---

**Q54. How do you handle large documents in RAG?**

> * Split into smaller chunks with overlap
> * Use hierarchical chunking (parent-child)
> * Summarize sections and embed the summaries
> * Use map-reduce: retrieve and summarize each relevant chunk separately, then combine

---

**Q55. How do you handle multi-hop questions in RAG?**

> Multi-hop questions require combining information from multiple documents. Strategies: iterative retrieval (retrieve → read → retrieve again), knowledge graphs, or agent-based RAG where the LLM plans a multi-step retrieval strategy.

---

**Q56. How do you make RAG production-ready?**

> * Cache frequent query embeddings
> * Use async retrieval to reduce latency
> * Monitor retrieval quality with RAGAS metrics
> * Implement fallback when no relevant context is found
> * Version your embedding model and re-index when switching
> * Add metadata filtering to scope retrieval per user/tenant

---

**Q57. What is the context window challenge in RAG?**

> LLMs have a max context window (e.g. 8k, 32k, 128k tokens). If too many chunks are retrieved, the prompt exceeds the limit. Solutions: retrieve fewer chunks, compress chunks, use a longer-context model, or use map-reduce summarization.

---

**Q58. How do you handle multilingual RAG?**

> * Use a multilingual embedding model (e.g. `multilingual-e5`, `Cohere Embed Multilingual`)
> * Optionally translate queries to the document language before retrieval
> * Store language metadata and filter by it when appropriate

---

**Q59. What is the "lost in the middle" problem?**

> Research shows LLMs pay less attention to information placed in the middle of a long context — they remember the beginning and end better. Mitigation: place the most relevant chunks first or last, or use re-ranking to ensure the best chunk is at the top.

---

**Q60. What is a vector DB vs a traditional DB for RAG?**

> Traditional DBs (SQL) search by exact match or range queries — useless for semantic similarity. Vector DBs use ANN indexes to find nearest neighbors in embedding space efficiently. For RAG, you need a vector DB (or a vector extension like `pgvector` on PostgreSQL).

---

## Quick Cheatsheet

```
RAG Pipeline:
  Query → Embed → ANN Search → top-k chunks → Prompt → LLM → Answer

Chunking:
  Fixed-size | Sentence | Paragraph | Semantic | Recursive

Similarity Metrics:
  Cosine → meaning/direction (text)
  Euclidean → physical distance (images/audio)
  Dot product → normalized vectors (fast)

ANN Indexes:
  HNSW → graph-based, fast, high recall (Pinecone, Qdrant)
  IVF  → cluster-based, scalable (FAISS)

Popular Vector DBs:
  Pinecone (managed) | Weaviate (hybrid) | Qdrant (fast)
  Chroma (local dev) | FAISS (in-memory) | pgvector (Postgres)

Evaluation (RAGAS):
  Faithfulness | Answer relevancy | Context precision | Context recall

Advanced RAG:
  HyDE | Query rewriting | Multi-query | Parent-child chunking
  Sentence window | Self-RAG | Contextual compression

RAG vs Fine-tuning:
  Changing data    → RAG
  Behavior/style   → Fine-tuning
  Best of both     → RAG + Fine-tuning combined
```

---

*Mid-level interview prep | RAG & Vector Databases | 60 Questions*
