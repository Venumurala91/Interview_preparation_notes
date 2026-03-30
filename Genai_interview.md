Use cosine similarity when direction (meaning) matters, Euclidean distance when physical distance matters, and dot product when embeddings are normalized and speed is critical.


What is a Vector?
📌 Definition (Interview Answer)

A vector is a list of numbers that represents data in a mathematical space.
One-Line Interview Summary ⭐

A vector is a numerical representation, and an embedding is a vector that captures semantic meaning of data.

simaliry search  ( ANN) 
similarity metrics used 

Cosine similarity 
    We use cosine similarity when semantic meaning matters more than vector magnitude.

Euclid Distance 
Euclidean Distance – Physical Distance
    📌 What it measures

    Straight-line distance

    Considers both magnitude and direction
When to Use Euclidean Distance

    Image embeddings

    Audio embeddings

    Spatial data

    Face recognition

    Clustering

Dot product 

Dot Product – Fast & Efficient
📌 What it measures

Alignment × magnitude

Larger value = more similar


What is hallucination?

Answer:
When a model generates confident but incorrect information, it's called hallucination.
what is MCP 

MCP (Model Context Protocol) is an open protocol that defines how AI models (LLMs) communicate with external tools, data sources, and services in a standard, secure, and reusable way.
What is a Transformer?

Answer:
Transformer is a neural network architecture based on self-attention, allowing models to understand context across long text sequences efficiently.


how CHATGPT works

ChatGPT converts user input into tokens, processes them through a transformer-based neural network using attention, predicts the next most likely tokens, and generates a response one token at a time based on learned patterns from training data.

or 

When a user asks a question, ChatGPT tokenizes the input, converts tokens into embeddings, processes them using a transformer architecture with self-attention to understand context, and generates a response one token at a time based on probability distributions learned during training.

What is Self-Attention? (Short Interview Answer)

Self-attention allows a model to look at all words in a sentence at once and decide which words are important for understanding each word.

Why Do We Need Self-Attention?

Traditional models read text left to right and forget long-range context.

Self-attention allows the model to:

    Understand context

    Handle long sentences

    Capture relationships between words

what is encoder and decoder 

In transformer architectures, the encoder processes the input to create a context-aware representation, and the decoder uses this representation to generate output token by token. This separation allows models to both understand and generate language effectively.


Types of Attention (Interview Important)
1️⃣ Self-Attention

    Words attend to each other

    Used inside transformers

    Core of ChatGPT

2️⃣ Cross-Attention

    Decoder attends to encoder output

    Used in translation & summarization

3️⃣ Multi-Head Attention

    Multiple attention layers run in parallel

    Each head captures different relationships


what is context in prompt engineering 
    context is crucial in promt engineering because it helps AI understands the background and intent behind the request . providing context can lead to more accurate and relevant responses also AI can better grasp what the user is looking for 

How to handle ambigouse prompts 
    To handle ambigouse prompts you can clarify the request by asking follow-up questions or providing examples 
what is prompt and query 
what is STAR method in prompting 
what is keyword search and semantic search 
what is model Quantization

what are Guardrails in GenAI 

Guardrails are validation and control mechanisms applied before and after LLM execution to ensure safe, accurate, and structured outputs.”