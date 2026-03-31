
# 🧠 Python & Full Stack Interview Preparation

A comprehensive and structured collection of Python concepts, frameworks, interview questions, and practical notes — curated for technical interviews and backend development roles.

---

## 👋 Self Introduction

Briefly introduce yourself, your background, and your professional journey.
Include your technical stack, project experience, and motivation for switching roles.

---

## 💻 Projects

## 🧩 Roles and Responsibilities

## ⚙️ Challenges Faced and How You Overcame Them

* Faced deployment issues and environment conflicts — resolved using Docker and virtual environments.
* Handled model performance bottlenecks — optimized code and used threading/multiprocessing.
* Overcame API rate-limiting challenges using request throttling and caching mechanisms.

---

## 🎯 Why You Are Looking to Switch

Looking for better career growth, advanced technical challenges, and opportunities to work with modern technologies in a collaborative environment.

---

## 🧰 Development Tools

| Tool               | Purpose                                   |
| ------------------ | ----------------------------------------- |
| **Replit**         | Build apps and sites with AI              |
| **Gitpod**         | Cloud-based development environment       |
| **Stackblitz**     | Instant full-stack development in browser |
| **Grok**           | AI-powered development assistant          |
| **GitHub Copilot** | AI pair programming tool                  |

---

## 🐍 Python Interview Questions

### 🧾 Basics

**What is Python?**
Python is a high-level, interpreted, general-purpose programming language known for its simplicity, readability, and large standard library.

**Interpreter vs Compiler**

* **Interpreter:** Executes code line by line (Python uses this).
* **Compiler:** Translates entire code to machine language at once.

**Data Types:** int, float, str, list, tuple, dict, set, bool, None

**Operators:** Arithmetic, Logical, Comparison, Assignment, Bitwise, Membership, Identity

**Conditional & Looping Statements:** if, elif, else, while, for

**Functions:** Used to encapsulate reusable logic using the `def` keyword.

**OOPs:** Encapsulation, Inheritance, Polymorphism, Abstraction

**Exception Handling:** try, except, else, finally

**File Handling:** open(), read(), write(), close()

---

## ⚡ Advanced Python Topics

| Topic                        | Description                                                                             |
| ---------------------------- | --------------------------------------------------------------------------------------- |
| **.py vs .pyc**              | `.py` is source code, `.pyc` is compiled bytecode.                                      |
| **List vs Tuple**            | List is mutable; Tuple is immutable.                                                    |
| **List Inbuilt Functions**   | append(), extend(), pop(), sort(), reverse(), etc.                                      |
| **Local vs Global Variable** | Local variables are inside functions; global variables are defined outside.             |
| **Lambda**                   | Anonymous single-line function using the `lambda` keyword.                              |
| ***args and **kwargs**       | Used to pass variable number of arguments into functions.                               |
| **Decorator**                | A function that modifies another function’s behavior without changing its code.         |
| **Generator**                | Produces values one at a time using `yield`.                                            |
| **Iterator**                 | Object implementing `__iter__()` and `__next__()` methods.                              |
| **Memory Management**        | Python uses automatic memory management with reference counting and garbage collection. |
| **Garbage Collection**       | Reclaims unused memory automatically.                                                   |
| **Namespace**                | A container mapping names to objects.                                                   |
| **Pickling and Unpickling**  | Serialize and deserialize Python objects using the `pickle` module.                     |

---

## 🧱 OOPs in Python

**Class & Object**
A class is a blueprint; an object is an instance of that class.

**Inheritance and Its Types:**
Single, Multiple, Multilevel, Hierarchical, Hybrid

**Class vs Instance Variables**

* **Class variable:** Shared across all instances.
* **Instance variable:** Unique to each object.

**Class Method & Static Method**

* **Class Method:** Uses `@classmethod`, takes `cls` as parameter.
* **Static Method:** Uses `@staticmethod`, no reference to class or instance.

**Access Modifiers**

* Public, Protected (`_var`), Private (`__var`)

---

## 🧩 Frameworks in Python

### 🧠 Flask

**What is Flask?**
A lightweight micro web framework for building APIs and web applications quickly.

**Flask vs Django**

* Flask: Lightweight and flexible.
* Django: Full-featured and includes ORM, admin, and authentication.

**What is env and virtual env?**

* `env`: Environment variable setup.
* `virtualenv`: Isolated Python environment for dependency management.

**What is Routing?**
Mapping URLs to specific functions or endpoints using the `@app.route()` decorator.

---

### 🦄 Django

**What is Django?**
A high-level web framework that encourages rapid development and clean, pragmatic design.

**What are Django Signals?**
Allow different parts of the app to communicate when certain actions occur.
Example: Notify when a model is saved or a user logs in.

**What is MEDIA_ROOT?**
A directory on the server where user-uploaded files are stored.

**What is Caching and Its Types?**
Improves performance by storing frequently accessed data.
Types:

* File-based
* Memory-based
* Database caching
* Memcached

**Common Libraries:**
`DRF`, `Django`, `Django-cors-headers`, `DRF-simplejwt`, `Django-filter`, `pytest-django`

**Django-cors-headers:**
Allows cross-origin API calls between frontend and Django server.

**ORM Example:**

```python
from django.db.models import Q

books = Book.objects.filter(Q(author="John Doe") & Q(published_year__gt=2020))
Book.objects.filter(id=1).update(title="Advanced Django")
```

---

## ⚡ FastAPI

### 📄 Rate Limiting

```python
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
```

**Explanation:**
`IP/remote_address` tracks how many requests come from each IP.
The limiter checks the number of requests per minute (e.g., 3/min).
If exceeded, it blocks the IP and raises a “Rate Limit Exceeded” error.

---

## 🖼️ Image or PDF Data Extraction

### 🧠 Using Google APIs (Free)

**Working with Image (jpg, jpeg, png):**

```python
from io import BytesIO
from PIL import Image
```

* `image.read()` → Reads image bytes (binary form).
* `BytesIO(Image_data)` → Converts byte stream into an image object.
* `Image.open()` → Opens image for further processing.

**Example Flow:**

```
📥 Upload an Image
🧾 Read as Bytes
🖼️ Convert to Image Object
🔍 Process with OCR
```

---

### 📄 Extract Data from PDF

**Steps:**

1. Receive PDF upload
2. Convert pages to images for OCR
3. Extract text from PDF without saving to disk

**Final Flow:**

```
📥 Upload a PDF
📄 Extract the First Page
🖼️ Convert to High-Resolution Image
🔍 Send to OCR (e.g., Tesseract or Gemini Vision)
```

---

## 🗃️ ORM Queries Reference

```python
students = Student.query.all()
student = Student.query.get(1)
Student.query.filter_by(name='Alice').first()

books = Book.objects.filter(author="John Doe")
books = Book.objects.get(title="Django for Beginners")

books = Book.objects.select_related('author').all()
products = Product.objects.prefetch_related('categories').all()

emp.objects.values('salary').distinct().order_by('-salary')
```

**To Find Maximum Salary (SQL Logic):**

```sql
SELECT sal
FROM emp e1
WHERE (
  SELECT COUNT(DISTINCT sal)
  FROM emp e2
  WHERE e2.sal > e1.sal
) = N - 1;
```

---

## 🧩 Summary

This repository serves as a **complete Python + Full Stack interview preparation guide**, including theory, frameworks, ORM, FastAPI, and real-world examples.

---

✅ **Perfect for:**
Backend Developers | Full Stack Developers | Python Engineers | Django/Flask Developers

--


when working Devops code migrations automations we got one error 
it is blocking office url with HTTPS and i changes this to HTTP then it works for me 

Forced HTTP Protocol: The migrator will now ignore any "HTTPS" requests from the server and strictly use your defined http://192.168.0.31 address. This will bypass any SSL handshake or certificate errors you've been seeing.
Audit Match: If your .env starts with http://, your clone commands will now start with http://.


