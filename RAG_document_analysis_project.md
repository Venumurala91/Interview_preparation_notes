# RAG Document Analysis Project

## Overview

This project is a **RAG-based Document Analysis System** that implements Retrieval-Augmented Generation for multi-document understanding, comparison, and Q&A using LLMs and FAISS embeddings.

---

### 🧩 Architecture Summary (from the PDF)

The diagram and flow in your PDF show:

1. **📄 File Ingestion Layer**
   * Accepts multiple file formats (`pdf, doc, txt, md, xlsx, pptx, csv`).
   * Uses loaders such as `PyPDFLoader`, `Docx2txtLoader`, `UnstructuredPowerPointLoader`, `UnstructuredExcelLoader`, etc.
   * → *(Typical preprocessing step in a RAG pipeline)*

2. **🔍 Text Extraction**
   * Extracts text content from each document.
   * Generates structured metadata (JSON).
   * Supports **multi-document analysis and comparison**.

3. **🧠 LLM Layer**
   * Uses an LLM for text understanding, comparison, and structured output generation.
   * This corresponds to the **"Generation"** phase in RAG.

4. **🗂️ Embedding + Vector Store (FAISS)**
   * Chunks documents into segments.
   * Converts them into embeddings and stores in a **FAISS Vector Database**.
   * On user queries, retrieves **top-k relevant chunks**.
   * Passes these retrieved chunks to the **LLM for contextual answering**.
   * → *(This is the "Retrieval" part of RAG)*

5. **💬 Multi-Document Chat**
   * Supports chatting over multiple uploaded documents.
   * Combines query embedding retrieval + contextual LLM response.

---

### 📊 System Architecture Diagram

```
          ┌────────────────────────┐
          │      File Upload        │
          │ (PDF, DOCX, CSV, etc.) │
          └────────────┬───────────┘
                       │
             Text Extraction Layer
                       │
                Structured JSON
                       │
          ┌────────────▼───────────┐
          │  Embedding Generation  │
          │ (OpenAI / HF / Gemini) │
          └────────────┬───────────┘
                       │
                FAISS Vector Store
                       │
          ┌────────────▼───────────┐
          │  Retrieval (Top-K)     │
          │  + Context Injection   │
          └────────────┬───────────┘
                       │
                LLM Generation
                       │
          ┌────────────▼───────────┐
          │ Structured Answers     │
          │ & Comparisons (JSON)   │
          └────────────────────────┘
```

---

### 🧠 Example Overall Flow

1. 📥 Upload Documents
2. 📄 Extract Text from Multiple Formats
3. 🔢 Generate Embeddings and Store in FAISS
4. 🔍 Retrieve Top-k Similar Chunks for Query
5. 🧠 Use LLM to Generate Contextual Answer
6. 💬 Chat or Compare Multi-Document Insights

---

### 🧰 Tech Stack

| Category                 | Tools / Libraries                                 |
| ------------------------ | ------------------------------------------------- |
| **Programming Language** | Python                                            |
| **Frameworks**           | FastAPI / Flask                                   |
| **Vector DB**            | FAISS                                             |
| **Embedding Models**     | OpenAI / Hugging Face / Gemini                    |
| **LLMs**                 | Groq / OpenAI / Gemini / Claude / Ollama          |
| **Libraries**            | LangChain, PyMuPDF, Unstructured, FAISS, Pydantic |
| **Deployment**           | Docker / Cloud / Localhost                        |

---

### ✅ Conclusion

Yes — this project is **a RAG-based Document Analysis System**.

**It implements all key components of a RAG pipeline:**

| Step         | Description                                                         |
| ------------ | ------------------------------------------------------------------- |
| Retrieval    | Uses FAISS Vector DB for semantic search and context retrieval.     |
| Augmentation | Retrieved text chunks are passed to LLM to provide context.         |
| Generation   | LLM produces answers, structured metadata, or document comparisons. |

---

## 📚 RAG Interview Questions & Answers

### 11. What is context window issue in RAG?

LLMs have a token limit, so retrieved data must be compressed or filtered before sending.

**Key Points:**
* Most LLMs have limited context windows (e.g., 4K, 8K, 16K, 32K tokens)
* Retrieved chunks may exceed this limit
* Solutions include:
  - Chunk filtering and selection
  - Summarization of retrieved content
  - Re-ranking to prioritize most relevant chunks
  - Using LLMs with larger context windows

---

### 12. What is re-ranking in RAG?

Re-ranking improves results by reordering retrieved chunks to ensure the most relevant information is sent to the LLM.

**What Re-ranking Does:**

Re-ranking in RAG is the process of reordering retrieved documents using cross-encoders or LLMs to improve relevance before sending context to the LLM.

**Common Re-ranking Methods:**

1. **Cross-encoders**
   * Models that score query-document pairs jointly
   * More accurate than bi-encoders for relevance scoring
   * Examples: `cross-encoder/ms-marco-MiniLM-L-12-v2`

2. **LLM-based scoring**
   * Use LLMs to evaluate and score retrieved chunks
   * Can provide more nuanced relevance assessment
   * Higher computational cost but better accuracy

---

### 🧠 In short:

> The **"Document Analyzer"** in your PDF is a **Retrieval-Augmented Generation (RAG)** system designed for **multi-document understanding, comparison, and Q&A** using **LLMs + FAISS embeddings**.

---

## LangChain and LangGraph

In LangGraph, **State** is the shared data object that carries context across the workflow.

**Nodes** are individual functions that read and update this state.

**StateGraph** is the orchestration layer that defines how the state flows between nodes, including order, branching, and termination.

Together, they enable building stateful, multi-step AI agents.

---

### Example Code

```python
from langgraph.graph import StateGraph

# 1. Define state structure
class MyState(dict):
    pass

# 2. Define nodes
def add_node(state):
    state["value"] += 1
    return state

def multiply_node(state):
    state["value"] *= 2
    return state

# 3. Build StateGraph
graph = StateGraph(MyState)
graph.add_node("add", add_node)
graph.add_node("multiply", multiply_node)

graph.set_entry_point("add")
graph.add_edge("add", "multiply")
graph.set_finish_point("multiply")

app = graph.compile()

# Run
print(app.invoke({"value": 3}))  # {'value': 8}
```

---

### 📝 One-Line Interview Summary

| Concept        | Definition                   |
| -------------- | ---------------------------- |
| **State**      | Shared data dictionary       |
| **Node**       | Function that modifies state |
| **StateGraph** | Controls execution flow      |

---

### What this proves in an interview

* State flows between nodes
* Each node transforms state
* StateGraph controls execution order


