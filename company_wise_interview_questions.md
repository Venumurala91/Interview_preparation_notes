

# 💼 Company-wise Python & AI Interview Questions

---

## 🏢 **Algo Fusion Technologies – Interview Notes**

### 🧩 **Topics Discussed**

1. **Project Discussions**
   - Detailed explanation of projects handled.
   - Technologies, architecture, and scalability.

2. **JWT Authentication**
   - **Modules Used:**  
     `djangorestframework-simplejwt`, `rest_framework`, and `jwt`  
   - Used for secure token-based authentication in Django REST APIs.

3. **Python Slicing (Coding Problem – 1)**
   - Used for accessing subsets of lists, strings, or tuples.  
     Example:  
     ```python
     arr = [1, 2, 3, 4, 5]
     print(arr[1:4])  # [2, 3, 4]
     ```

4. **Decorator (Coding Problem – 1)**
   - A function that wraps another function to modify its behavior.  
     Example:  
     ```python
     def deco(func):
         def wrapper():
             print("Before")
             func()
             print("After")
         return wrapper

     @deco
     def greet():
         print("Hello")

     greet()
     # Output:
     # Before
     # Hello
     # After
     ```

5. **Validations**
   - Implemented at serializer and model level in Django REST Framework to ensure data integrity.

6. **Serializers**
   - Used to convert complex data types (like QuerySets or Models) into JSON.  
     Example: `from rest_framework import serializers`

7. **Django Libraries Used**
   - `djangorestframework`  
   - `django-cors-headers`  
   - `django-filter`  
   - `rest_framework_simplejwt`  
   - `Pillow` (for image handling)

8. **NumPy & Pandas – Brief**
   - **NumPy:** Used for numerical computations and array manipulations.  
   - **Pandas:** Used for data analysis and handling tabular data using `DataFrame`.

9. **MySQL Queries (Using Joins & Clauses)**
   ```sql
   -- INNER JOIN
   SELECT employees.name, departments.dept_name
   FROM employees
   INNER JOIN departments ON employees.dept_id = departments.id;

   -- WHERE clause
   SELECT * FROM employees WHERE salary > 50000;
   ```

10. **Inheritance and Its Types**

    * **Single Inheritance:** One class inherits another.
    * **Multiple Inheritance:** A class inherits from multiple classes.
    * **Multilevel Inheritance:** Inheritance chain across multiple levels.
    * **Hierarchical Inheritance:** Multiple classes inherit from one base class.

11. **Singleton Architecture**

    * Design pattern ensuring only one instance of a class exists.
      Example:

      ```python
      class Singleton:
          _instance = None
          def __new__(cls):
              if cls._instance is None:
                  cls._instance = super().__new__(cls)
              return cls._instance
      ```

---



## 🧩 Special Methods in Python

### `__repr__` (stands for *representation*)

`__repr__` is a special method in Python that defines how an object is represented as a string — mainly for **debugging** and **developer readability**.

**🎯 Purpose:**  
To return a readable string showing the object’s key information.

**Without `__repr__`:**
```
<__main__.Candidate object at 0x0000028B5F8D3A90>
```

**With `__repr__`:**
```
<Candidate(id=1, name='John Doe', status='Shortlisted')>
```

---

### `__str__`

`__str__` is a special method in Python that defines the **human-readable string representation** of an object — typically what users see when printed.

---

### 🧠 In One Line

> `__repr__` → for **developers** (debugging)  
> `__str__` → for **users** (display)

---

| Method     | Purpose                                  | Example Output                                             |
| ----------- | ---------------------------------------- | ---------------------------------------------------------- |
| `__repr__` | Developer/debug representation of object | `<Candidate(id=1, name='John Doe', status='Shortlisted')>` |
| `__str__`  | User-friendly display representation     | `John Doe - Shortlisted`                                   |

> 🧩 **In short:**  
> `__repr__` → for developers (debugging)  
> `__str__` → for users (display)

---

## 📅 **01-10-2025 – Nehish Technologies (Pune) Interview**

### 🧩 **AI & LLM Focused Questions**

1. **Explain your Face Search AI Project**

   * Explained architecture, embedding generation, Milvus integration, and search flow.

2. **How Image Embeddings Work**

   * Each image is converted into a numeric vector representation using deep learning models like `Insightface` or `ResNet`.

3. **How You Get All Embeddings**

   * By iterating through all images, encoding them via a pretrained model, and storing in a vector database.

4. **What Embedding Model You Used**

   * Used **`insightface(buffalo_l)`** face recognition model (based on ResNet architecture).

5. **Why You Chose Milvus Database**

   * Optimized for **vector similarity search** — efficient for finding similar embeddings quickly.

6. **How You Created Schema in Milvus**

   ```python
   fields = [
                FieldSchema(name="pk_id", dtype=DataType.INT64, is_primary=True, auto_id=True),
                FieldSchema(name="image_path", dtype=DataType.VARCHAR, max_length=1024),
                FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=VECTOR_DIMENSION)
            ]
            schema = CollectionSchema(fields, f"Face search collection: {self.collection_name}")
            self.collection = Collection(name=self.collection_name, schema=schema)
            index_params = {"metric_type": METRIC_TYPE, "index_type": "IVF_FLAT", "params": {"nlist": 1024}}
            self.collection.create_index(field_name="embedding", index_params=index_params)
   ```

7. **What Is RAG (Retrieval-Augmented Generation)**

   * Combines **retrieval** (fetching context from documents) + **generation** (LLM response).  
     Helps LLMs answer from external knowledge sources.

8. **When Passing a PDF – How Text Converts to Embeddings**

   * Steps:
     1. Extract text using OCR or PDF parser.
     2. Split text into chunks.
     3. Convert chunks into vector embeddings using a model like `text-embedding-3-large`.
     4. Store vectors in a vector DB (Milvus, Pinecone, FAISS).

9. **What Is a Token & Why Convert Text to Tokens**

   * Tokens are **basic text units (words/subwords)** that models understand.  
   * Text is converted to tokens before being fed into an LLM.

10. **What Is Chunking & Chunk Overlap**

    * **Chunking:** Splitting text into smaller parts (like paragraphs) for processing.  
    * **Overlap:** A small repeated section between chunks to preserve context continuity.

11. **Output of This Code**
    ```python
    func = []
    for i in range(3):
        func.append(lambda: i)
    print([f() for f in func])
    ```

    **Output:**
    ```
    [2, 2, 2]
    ```

    🧠 **Explanation:**  
    Each lambda closes over the same `i` (which becomes 2 after loop ends).

---

## 🧾 **Summary Table**

| Company                        | Focus Area            | Topics Covered                                 |
| ------------------------------- | --------------------- | ---------------------------------------------- |
| **Algo Fusion Technologies**   | Backend + Python Core | JWT, Threading, Decorators, Django REST, MySQL |
| **Nehish Technologies (Pune)** | AI + LLMs + Vector DB | RAG, Embeddings, Milvus, Chunking, Tokens      |

---
