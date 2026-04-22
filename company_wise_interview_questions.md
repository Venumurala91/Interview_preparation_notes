# 💼 Company-wise Python & AI Interview Questions

---

## 🏢 Algo Fusion Technologies – Interview Notes

### 🧩 Topics Discussed

#### 1. Project Discussions

- Detailed explanation of projects handled
- Technologies, architecture, and scalability

#### 2. JWT Authentication

**Modules Used:**

- `djangorestframework-simplejwt`
- `rest_framework`
- `jwt`

**Purpose:** Used for secure token-based authentication in Django REST APIs

#### 3. Python Slicing (Coding Problem – 1)

Used for accessing subsets of lists, strings, or tuples.

**Example:**

```python
arr = [1, 2, 3, 4, 5]
print(arr[1:4])  # [2, 3, 4]
```

#### 4. Decorator (Coding Problem – 1)

A function that wraps another function to modify its behavior.

**Example:**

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


#### 5. Validations
Implemented at serializer and model level in Django REST Framework to ensure data integrity.


#### 6. Serializers
Used to convert complex data types (like QuerySets or Models) into JSON.

**Example:** `from rest_framework import serializers`


#### 7. Django Libraries Used
- `djangorestframework`
- `django-cors-headers`
- `django-filter`
- `rest_framework_simplejwt`
- `Pillow` (for image handling)


#### 8. NumPy & Pandas – Brief
**NumPy:**
- Used for numerical computations and array manipulations

**Pandas:**
- Used for data analysis and handling tabular data using `DataFrame`


#### 9. MySQL Queries (Using Joins & Clauses)
   ```sql
   -- INNER JOIN
   SELECT employees.name, departments.dept_name
   FROM employees
   INNER JOIN departments ON employees.dept_id = departments.id;

   -- WHERE clause
   SELECT * FROM employees WHERE salary > 50000;
```

#### 10. Inheritance and Its Types

**Types of Inheritance:**

- **Single Inheritance:** One class inherits another
- **Multiple Inheritance:** A class inherits from multiple classes
- **Multilevel Inheritance:** Inheritance chain across multiple levels
- **Hierarchical Inheritance:** Multiple classes inherit from one base class

#### 11. Singleton Architecture

Design pattern ensuring only one instance of a class exists.

**Example:**

    ``python       class Singleton:           _instance = None           def __new__(cls):               if cls._instance is None:                   cls._instance = super().__new__(cls)               return cls._instance       ``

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

| Method       | Purpose                                  | Example Output                                               |
| ------------ | ---------------------------------------- | ------------------------------------------------------------ |
| `__repr__` | Developer/debug representation of object | `<Candidate(id=1, name='John Doe', status='Shortlisted')>` |
| `__str__`  | User-friendly display representation     | `John Doe - Shortlisted`                                   |

> 🧩 **In short:**
> `__repr__` → for developers (debugging)
> `__str__` → for users (display)

---

## 📅 01-10-2025 – Nehish Technologies (Pune) Interview

### 🧩 AI & LLM Focused Questions

#### 1. Explain your Face Search AI Project

- Explained architecture, embedding generation, Milvus integration, and search flow

#### 2. How Image Embeddings Work

- Each image is converted into a numeric vector representation using deep learning models like `Insightface` or `ResNet`

#### 3. How You Get All Embeddings

- By iterating through all images, encoding them via a pretrained model, and storing in a vector database

#### 4. What Embedding Model You Used

- Used **`insightface(buffalo_l)`** face recognition model (based on ResNet architecture)

#### 5. Why You Chose Milvus Database

- Optimized for **vector similarity search** — efficient for finding similar embeddings quickly

#### 6. How You Created Schema in Milvus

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

#### 7. What Is RAG (Retrieval-Augmented Generation)

- Combines **retrieval** (fetching context from documents) + **generation** (LLM response)
- Helps LLMs answer from external knowledge sources

#### 8. When Passing a PDF – How Text Converts to Embeddings

**Steps:**

1. Extract text using OCR or PDF parser
2. Split text into chunks
3. Convert chunks into vector embeddings using a model like `text-embedding-3-large`
4. Store vectors in a vector DB (Milvus, Pinecone, FAISS)

#### 9. What Is a Token & Why Convert Text to Tokens

- Tokens are **basic text units (words/subwords)** that models understand
- Text is converted to tokens before being fed into an LLM

#### 10. What Is Chunking & Chunk Overlap

**Chunking:**

- Splitting text into smaller parts (like paragraphs) for processing

**Overlap:**

- A small repeated section between chunks to preserve context continuity

#### 11. Output of This Code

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

**🧠 Explanation:**
Each lambda closes over the same `i` (which becomes 2 after loop ends).

---

## 🧾 **Summary Table**

| Company                              | Focus Area            | Topics Covered                                 |
| ------------------------------------ | --------------------- | ---------------------------------------------- |
| **Algo Fusion Technologies**   | Backend + Python Core | JWT, Threading, Decorators, Django REST, MySQL |
| **Nehish Technologies (Pune)** | AI + LLMs + Vector DB | RAG, Embeddings, Milvus, Chunking, Tokens      |

---

## 🏢 Brixbit.io (Chennai) – Interview Questions and Answers

### Q1: What is Python and what are frameworks?

#### What is Python language? 🐍

**Python** is a **programming language**.
It defines **rules and syntax** that let you write instructions for a computer.

**Key features of Python:**

- Easy to read and write
- Interpreted (runs line by line)
- General-purpose (web, data science, AI, automation, games, etc.)
- Large standard library

**Example (Python language):**

```python
print("Hello, world!")
```

This is pure Python code using the language itself.

---

#### What are Python frameworks? 🧩

A **Python framework** is a **set of tools, libraries, and rules built using Python** to help you build applications **faster and more easily**.

**Frameworks provide:**

- Pre-written code
- Project structure
- Built-in solutions for common problems (routing, database, security, etc.)

**Examples of Python frameworks:**

- **Django** – full-stack web framework
- **Flask** – lightweight web framework
- **FastAPI** – modern API framework
- **Pandas** – data analysis framework
- **TensorFlow / PyTorch** – machine learning frameworks

---

#### Difference between Python language and Python frameworks

| Aspect     | Python Language            | Python Framework              |
| ---------- | -------------------------- | ----------------------------- |
| What it is | A programming language     | A tool built using Python     |
| Purpose    | Write programs             | Build applications faster     |
| Dependency | Independent                | Depends on Python             |
| Scope      | Basic logic & syntax       | Provides structure & features |
| Example    | `if`, `for`, functions | Django, Flask, FastAPI        |

---

#### Simple analogy 🚗

- **Python language** = **English grammar**
- **Python framework** = **A book template (novel, newspaper, magazine)**

Grammar lets you write sentences, templates help you write faster and in a structured way.

---

### Q2: What is abstract method in Python?

#### Can we create object of abstract class?

**No ❌ — you cannot create (instantiate) an object of a class that has an abstract method.**

---

#### Why?

A class that contains **at least one abstract method** is considered an **abstract class**.
Python **prevents creating objects** of such classes because they are **incomplete**.

---

#### Example

```python
from abc import ABC, abstractmethod

```python
class Animal(ABC):

    @abstractmethod
    def make_sound(self):
        pass
```

#### Attempt to Create an Object

```python
a = Animal()   # ❌ Not allowed
```

**Error:**

```
TypeError: Can't instantiate abstract class Animal with abstract method make_sound
```

---

#### ✅ When CAN You Create an Object?

You can create an object **only after all abstract methods are implemented** in a subclass.

```python
class Dog(Animal):
    def make_sound(self):
        return "Bark"

d = Dog()   # ✅ Allowed
print(d.make_sound())
```

---

#### Special Case: Abstract Method With Implementation

Even if an abstract method has a body, **you still cannot instantiate the class**:

```python
class Vehicle(ABC):

    @abstractmethod
    def start(self):
        print("Starting...")
```

```python
v = Vehicle()  # ❌ Still not allowed
```

---

#### Summary

| Question                                | Answer                                         |
| --------------------------------------- | ---------------------------------------------- |
| Can we create object of abstract class? | ❌ No                                          |
| Why?                                    | It has unimplemented abstract methods          |
| When allowed?                           | After subclass implements all abstract methods |

---

#### ✅ One-Line Answer (for exams/interviews):

> **No, we cannot create an object of a class containing abstract methods because it is incomplete and meant to be implemented by subclasses.**

---

#### Definition

An Abstract Base Class (ABC) defines methods that must be implemented by its subclasses, ensuring that the subclasses follow a consistent structure. ABCs allow you to define common interfaces that various subclasses can implement while enforcing a level of abstraction.

Python provides the `abc` module to define ABCs and enforce the implementation of abstract methods in subclasses.

---

#### Example

This example shows an abstract class `Animal` with an abstract method `sound()` and a concrete subclass `Dog` that implements it.

**Abstract Methods:**
Abstract methods are methods that are defined in an abstract class but do not have an implementation. They serve as a blueprint for the subclasses, ensuring that they provide their own implementation.

```python
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass 

class Dog(Animal):
    def sound(self):
        return "Bark"

dog = Dog()
print(dog.sound())
```

---

#### Key Characteristics

**An abstract method in Python** is a method that is declared in an abstract class but does not contain an implementation. It is essentially a blueprint for a method that subclasses must implement.

**Key characteristics:**

- Declared using the `@abstractmethod` decorator from the `abc` module
- An abstract class (a class with at least one abstract method) cannot be instantiated directly
- Subclasses must provide concrete implementations for all inherited abstract methods

**Purpose:**
Abstract methods enforce a common interface or contract across a hierarchy of classes, ensuring that all subclasses implement specific functionalities.

---

#### Additional Example: Shape Class with Multiple Abstract Methods

A class that contains **at least one abstract method** is considered an **abstract class**. Python **prevents creating objects** of such classes because they are **incomplete**; they contain methods that have been declared but not yet implemented.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

# Attempt to Create an Object
# s = Shape()   # This would raise a TypeError
```

**Error when attempting to instantiate `Shape`:**

```
TypeError: Can't instantiate abstract class Shape with abstract methods area, perimeter
```

---

#### ✅ When CAN You Create an Object?

You can create an object **only after all abstract methods are implemented** in a concrete subclass.

```python
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

r = Rectangle(10, 5)   # ✅ Allowed
print(f"Rectangle Area: {r.area()}")
print(f"Rectangle Perimeter: {r.perimeter()}")
```

---

#### Special Case: Abstract Method With Implementation

Even if an abstract method has a default body, **you still cannot instantiate the abstract class itself**:

```python
class Logger(ABC):
    @abstractmethod
    def log(self, message):
        print(f"Default log: {message}")

# l = Logger()  # ❌ Still not allowed
```

---

## 🏢 KTree Computer Solutions – Interview Questions

**Topics Covered:**

- What is decorator
- What is generator
- List comprehension
- List vs tuple
- What is Django, Flask, ORM
- What is CSRF, Throttling, Middlewares
- What is rate limiting

### Coding Questions:

**Question 1:**

```python
# a=[1,2,3]
# b=a
# b.append(4)
# print(a)
# print(b)
```

**Question 2:**

```python
def test_fun(a, lis=[]):
    lis = [1, 2]
    lis.append(a)
    return lis

print(test_fun(5))  # [1, 2, 5]
print(test_fun(6))  # [1,2,6]
```

**Question 3:**

```python
# X=10

# def outer():
#     X=20
#     def inner():
#         print(X)
  
#     inner()

# outer()
# print(X)
```

---

## 🏢 Zucol Company – Interview Questions

### 1st Round:

- What is RAG and Django, frameworks in Python and challenges faced
- What are the libraries did you used and why
- What is multiprocessing and multithreading
- What are the AWS you know
- About projects

### 2nd Round:

- Write a code with FastAPI with user creation API

### 3rd Round:

- What is Django, Celery and Redis
- What are the voice tools you have used
- How you connected Twilio (NGROK)
  - **ngrok** is a tool that lets you expose a local server running on your machine to the public internet using a secure tunnel
  - ngrok creates a public URL that forwards traffic to your local application
- What are the channels in Django and middlewares

---

## 🏢 TCS – Interview Questions

**Questions Asked:**

1. What is AI, GenAI, ML and DL
2. What is the difference between GenAI and RAG
3. What is Embedding
4. What is chunking
5. What is chunking overlap
6. What happens if any user's query will get more context when we have only token 2048 but we got 4500 context - how did you handle?
   - **My answer:** We can search few chunks and we will get top k chunks. Remaining chunks also we will have important content then how did you handle
7. What is chunking types and retrieval types
8. What is Vector Database and Vector store and what we can store inside both vector database and store
9. What is Similarity search and what type of similarity search did you use and why
10. What embedding model and chunking library have you used and why
11. What vector database have you used and why
12. Write a Python code to multiply 2 x 2 matrix with normal Python code and using NumPy

TCS telephonic interview

what is encoder
what is decoder
what is attention mechanism
what is cnn , ann
what is vector
what is datascience
What are Q, K, V?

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

---

interview - citimedia

Create one dataframe and print only columns
using set to find duplicates
what is the difference between append and extend
------>append() → adds ONE item
------>extend() → adds MANY items
what is the difference between set and list
list:
✔ Insertion order is preserved
✔ You can access elements by index

set:
✔ Order is not guaranteed
✔ You cannot access by index
what is DNS
what is static and class methods
what is .py and .pyc

Tessolve semiconductor private limited

what is list vs tuple and real time examples used in projects

Sort list of values [2,3,4,1,5] in ascending order  without any built in function

Create a class with two variables and initialize those two variables using constructor.
Create a method to add those 2 variables and return the value.

create a Dataframe with 3 columns and 3 rows and print only columns

Question do avg of c of unique values of b

ans_below :

import pandas as pd

data1 = {
    "a": [1,2,3,4,5],
    "b": [6,7,8,6,10],
    "c": [11,12,13,14,15]
}

df1 = pd.DataFrame(data1)

result = df1.groupby("b")["c"].mean(0)

result = df1,groupby("b")["c"].mean(0)

print(result)

Using matplotlib plot a graph with any Dataframe

PWC interview questions

1. how did we design api using Django and fast api what is the structure
2. How to reduce latency for particular user getting more time other users are very fast responding well
3. What is CI-CD pipeline and what is GitHub actions how we did this deployment in AWS
4. How did you Debug the python code
5. Did you worked cosmo db
   6. How did we connect sqlalchemy with python
   7.what is GIL

LTM mindtree inteview questions

a, *b, c=[1,2,3,4,5]

print(a)
print(b)
print(c)

output :

```
1
[2, 3, 4]
5
```

l = [i*i if i%2==0 else i**i for i in range(10)]
print(l)

case i

**m**= [[**0**]*****3**for**_**in**range(**3**)]

**m**[**0**][**0**] **=**99

[[99, 0, 0], [0, 0, 0], [0, 0, 0]]

case II

m=[[0]*3]*3

m[0][0]=99

```
[[99, 0, 0], [99, 0, 0], [99, 0, 0]]
```

if model is underfitting on training data what we can do to reduce this

what is LSTM and its architecture

what is Geni and ml

what is self attension mechanism and how this works

what is transformer

Phenom cloud company interivew questions second round

Let's say you have created a FastAPI chat app, right, Chatbot. Okay. What it will do is, when you ask a question related to FastAPI, it will fetch the documents and it will give you the answer. Yes, sir. Okay. Now, when user asks that question, right, you need to store it in your chat database so that user can see his chat history even after logout and login. Correct? Okay, yes, sir. So in that scenario, you want user ID where which user asked this question. Okay? Okay. For that, front-end won't send you the user ID. Okay. So how do you get the user ID then using FastAPI?


ANS: We extract the user ID from a **JWT token (or session)** using authentication middleware in **FastAPI**.
