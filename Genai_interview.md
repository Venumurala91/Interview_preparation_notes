# 🤖 GenAI & LLM Interview Preparation Notes

> A comprehensive reference for GenAI, LLM, RAG, and Prompt Engineering interview questions.

---

## 📚 Table of Contents

- [Vectors &amp; Embeddings](#vectors--embeddings)
- [Similarity Search (ANN)](#similarity-search-ann)
- [RAG Evaluation](#rag-evaluation)
- [Hallucination](#hallucination)
- [MCP – Model Context Protocol](#mcp--model-context-protocol)
- [Transformer Architecture](#transformer-architecture)
- [Attention Mechanisms](#attention-mechanisms)
- [Encoder &amp; Decoder](#encoder--decoder)
- [Prompt Engineering](#prompt-engineering)
- [LLM Settings &amp; Parameters](#llm-settings--parameters)
- [Guardrails in GenAI](#guardrails-in-genai)
- [Real-World Experience](#real-world-experience)

---

## Vectors & Embeddings

### What is a Vector?

> **One-Line Answer:** A vector is a numerical representation, and an embedding is a vector that captures the semantic meaning of data.

A **vector** is a list of numbers that represents data in a mathematical space.

An **embedding** is a special type of vector that captures the *semantic meaning* of data (text, image, audio, etc.), making it possible to compare concepts by distance or similarity.

---

## Similarity Search (ANN)

Approximate Nearest Neighbor (ANN) search relies on **similarity metrics** to find the most relevant vectors. The three primary metrics are:

### 1. 🔵 Cosine Similarity — *When Meaning Matters*

Measures the **angle** between two vectors, ignoring magnitude.

- ✅ Use when **semantic meaning** matters more than vector size
- ✅ Best for: text embeddings, document search, NLP tasks

```
Cosine Similarity = (A · B) / (|A| × |B|)
Range: -1 (opposite) to 1 (identical)
```

### 2. 📏 Euclidean Distance — *Physical Distance*

Measures the **straight-line distance** between two points in space.

- Considers both **magnitude and direction**
- ✅ Best for: image embeddings, audio embeddings, spatial data, face recognition, clustering

```
Euclidean Distance = √(Σ(Aᵢ - Bᵢ)²)
```

### 3. ⚡ Dot Product — *Fast & Efficient*

Measures **alignment × magnitude**. Larger value = more similar.

- ✅ Best for: **normalized embeddings** where speed is critical
- Used in large-scale retrieval systems

---

> 💡 **Quick Rule:**
>
> - **Cosine** → direction (meaning) matters
> - **Euclidean** → physical/spatial distance matters
> - **Dot Product** → embeddings are normalized and speed is critical

---

## RAG Evaluation

### How to Evaluate RAG Answers?

Three main approaches:

---

### 1. RAGAS Framework

**RAGAS** is the most popular framework for automated RAG evaluation using LLM-as-a-judge.

**Input format:**

```json
{
  "question": "What is AI?",
  "answer": "AI stands for Artificial Intelligence",
  "contexts": ["Artificial Intelligence is the simulation of human intelligence"],
  "ground_truth": "Artificial Intelligence is the simulation of human intelligence"
}
```

**Output scores:**

```json
{
  "scores": {
    "faithfulness": 0.92,
    "answer_relevancy": 0.95,
    "context_precision": 0.90
  }
}
```

**Interview Answer:**

> *"We pass question, generated answer, retrieved context, and ground truth into RAGAS. It uses LLM-based evaluation to compute metrics like faithfulness and relevance. These metrics help us detect hallucinations and improve retrieval quality."*

---

### 2. LangChain Evaluation

```python
from langchain.evaluation.qa import QAEvalChain
from langchain.evaluation.criteria import CriteriaEvalChain  # For RAG with context
```

**Interview Answer:**

> *"Using LangChain, we evaluate RAG systems with `QAEvalChain` for correctness and `CriteriaEvalChain` for custom metrics like faithfulness and relevance. These chains use LLM-as-a-judge to score responses, helping us detect hallucinations and improve system quality."*

---

### 3. TruLens

Another popular evaluation framework for tracking and evaluating LLM application quality.

---

### 4. Human Evaluation

Manual review by domain experts — the gold standard but expensive and slow.

---

## Hallucination

### What is Hallucination?

> When a model generates **confident but incorrect information**, it is called **hallucination**.

Hallucinations are a core challenge in LLM-based systems, which is why RAG evaluation frameworks (RAGAS, TruLens) include **faithfulness scores** to detect them.

---

## MCP – Model Context Protocol

### What is MCP?

> **MCP (Model Context Protocol)** is an open protocol that defines how AI models (LLMs) communicate with external tools, data sources, and services in a **standard, secure, and reusable** way.

Think of it as a **universal connector** — instead of building custom integrations for every tool, MCP provides a single standard for LLMs to interact with external systems.

---

## Transformer Architecture

### What is a Transformer?

> A **Transformer** is a neural network architecture based on **self-attention**, allowing models to understand context across long text sequences efficiently.

### How Does ChatGPT Work?

> *"When a user asks a question, ChatGPT **tokenizes** the input, converts tokens into **embeddings**, processes them using a **transformer architecture with self-attention** to understand context, and generates a response **one token at a time** based on probability distributions learned during training."*

**Step-by-step:**

1. User input → **Tokenization**
2. Tokens → **Embeddings** (numerical vectors)
3. Embeddings → **Transformer layers** (self-attention + feed-forward)
4. Model predicts **next token** based on learned probabilities
5. Repeat until response is complete

---

## Attention Mechanisms

### What is Self-Attention?

> Self-attention allows a model to **look at all words in a sentence at once** and decide which words are important for understanding each word.

**Why is it needed?**
Traditional models (RNNs) read left-to-right and struggle with long-range dependencies. Self-attention solves this by allowing every token to attend to every other token simultaneously.

---

### Types of Attention

| Type                           | Description                                                                       | Used In                    |
| ------------------------------ | --------------------------------------------------------------------------------- | -------------------------- |
| **Self-Attention**       | Words attend to each other within the same sequence                               | Core of GPT, BERT          |
| **Cross-Attention**      | Decoder attends to encoder output                                                 | Translation, Summarization |
| **Multi-Head Attention** | Multiple attention layers run in parallel, each capturing different relationships | All transformer models     |

---

## Encoder & Decoder

### What are Encoder and Decoder?

> *"In transformer architectures, the **encoder** processes the input to create a context-aware representation, and the **decoder** uses this representation to generate output token by token."*

| Component                   | Role                                             | Example Models |
| --------------------------- | ------------------------------------------------ | -------------- |
| **Encoder only**      | Understanding tasks (classification, embeddings) | BERT           |
| **Decoder only**      | Generation tasks                                 | GPT, LLaMA     |
| **Encoder + Decoder** | Seq-to-seq tasks (translation, summarization)    | T5, BART       |

---

## Prompt Engineering

### What is Context in Prompt Engineering?

> Context is crucial in prompt engineering because it helps the AI understand the **background and intent** behind the request. Providing context leads to more accurate and relevant responses.

---

### How to Handle Ambiguous Prompts?

- Ask clarifying follow-up questions
- Provide examples (few-shot prompting)
- Break the prompt into smaller, specific sub-questions
- Use structured formats like JSON or bullet points to constrain output

---

### Key Concepts to Know

| Concept                      | Description                                                                                 |
| ---------------------------- | ------------------------------------------------------------------------------------------- |
| **Prompt**             | The instruction or input given to the model                                                 |
| **Query**              | The specific question or search term within a prompt                                        |
| **STAR Method**        | Structure: Situation → Task → Action → Result (used in prompts for structured responses) |
| **Keyword Search**     | Matches exact words/terms in documents                                                      |
| **Semantic Search**    | Matches based on meaning using embeddings (ANN similarity search)                           |
| **Model Quantization** | Reducing model precision (e.g., FP32 → INT8) to shrink size and improve inference speed    |

---

## LLM Settings & Parameters

| Parameter                          | What It Controls                                                  | Example                                |
| ---------------------------------- | ----------------------------------------------------------------- | -------------------------------------- |
| **Max Tokens**               | Maximum response length (like a word limit)                       | `max_tokens = 512`                   |
| **Temperature**              | Randomness of output. Low = focused/factual, High = creative      | `0.2` (factual) / `0.8` (creative) |
| **Stop Sequences**           | Stops generation when a specific string is found                  | `stop = ["\n", "END"]`               |
| **Top-p (Nucleus Sampling)** | Only picks from tokens whose cumulative probability exceeds `p` | `top_p = 0.9`                        |
| **Top-k Sampling**           | Only picks from top `k` most probable next tokens               | `top_k = 50`                         |
| **Frequency Penalty**        | Discourages repeating words already used                          | Reduces word repetition                |
| **Presence Penalty**         | Discourages revisiting topics already mentioned                   | Encourages new ideas                   |

> 💡 **Key Distinction:**
>
> - `Frequency Penalty` = avoids **word** repetition
> - `Presence Penalty` = avoids **topic** repetition

---

## Guardrails in GenAI

### What are Guardrails?

> **Guardrails** are validation and control mechanisms applied **before and after LLM execution** to ensure safe, accurate, and structured outputs.

**Examples of guardrails:**

- Input filtering (block harmful prompts)
- Output validation (ensure structured JSON, detect hallucinations)
- PII detection (prevent leaking personal data)
- Toxicity classifiers (block offensive content)

**Popular libraries:** `Guardrails AI`, `NeMo Guardrails` (NVIDIA), `LLM Guard`

---

## Real-World Experience

### Challenges Faced Using AI Tools (Claude, Copilot, etc.)

**Problem:** When generating code using Claude AI, the API response contained unwanted symbols. Claude's suggested fix was to create an **entirely new post-processing function** just to strip the symbols — an unnecessarily complex solution.

**Key Lesson:**

> AI tools sometimes over-engineer solutions. The right approach was to fix the **root cause** (the prompt or API call configuration) rather than adding a separate cleaning step. Always review AI-generated solutions critically and prefer **minimal, targeted fixes** over adding new layers of code.

---


RAGAS (Retrieval Augmented Generation Assessment) is an open-source evaluation framework specifically for RAG systems.

It measures 4 core metrics:

• **Faithfulness** — Does the generated answer stick to the retrieved context, or does it hallucinate? Score: 0–1.
• **Answer Relevance** — Is the answer actually relevant to the user question? Measured by reverse-engineering the question from the answer.
• **Context Precision** — Of the retrieved chunks, how many were actually useful?
• **Context Recall** — Were all the necessary chunks retrieved?


What is HyDE and when would you use it?

HyDE = Hypothetical Document Embeddings.

Instead of embedding the raw user query (which may be short and ambiguous), you ask the LLM to generate a hypothetical answer to the query first. Then embed that hypothetical answer and use it for retrieval.

## 📝 Quick Revision Cheatsheet

```
Vectors        → List of numbers representing data
Embeddings     → Vectors capturing semantic meaning
Cosine Sim     → Angle between vectors (meaning matters)
Euclidean      → Straight-line distance (magnitude matters)
Dot Product    → Alignment × magnitude (fast, normalized vectors)
RAGAS          → RAG evaluation: faithfulness, relevancy, precision
Hallucination  → Model generates confident but wrong info
MCP            → Standard protocol for LLM ↔ tools communication
Transformer    → Self-attention based neural network architecture
Self-Attention → Every token attends to every other token
Guardrails     → Pre/post LLM controls for safe, structured output
Temperature    → Controls randomness (low=factual, high=creative)
Top-p          → Cumulative probability threshold for token sampling
Top-k          → Limit next token choice to top k candidates
```

---

*Last updated: 2025 | Focus: GenAI, LLM, RAG, Prompt Engineering*
