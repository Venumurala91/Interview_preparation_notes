

Absolutely ✅ — here’s your **professionally styled, GitHub-ready, beautifully formatted** markdown version of your technical notes.  
It’s designed to look **clean, modern, and eye-catching** on GitHub — with clear hierarchy, code blocks, highlights, and bullet formatting.

---

```markdown
# 🚀 Resume Parsing Project – Technical Notes

---

## 🧠 **Challenges I Faced**

While extracting text from resumes, I initially used two libraries:  
**`PyPDF2`** and **`Pyresparser`**.

Both libraries worked for text extraction, but the process was **very slow**.  
The **Pyresparser** library, in particular, was time-consuming because it loads **spaCy** and its NLP models before each parse.

---

## ⚙️ **Optimization Approach**

To speed things up, I redesigned the extraction flow as follows:

1. 🏃 **Primary Extraction:**  
   Use **`PyPDF2`** first for faster text extraction.

2. 🧩 **Fallback Mechanism:**  
   If **`PyPDF2`** fails to extract text correctly, fall back to **`Pyresparser`** as a backup.

💡 **Result:**  
This two-step approach **significantly reduced extraction time** while maintaining accuracy.

---

## 🌐 **What Is Nginx?**

**Nginx** is a high-performance web server that also acts as a:

- 🔁 **Reverse Proxy**
- ⚖️ **Load Balancer**
- 🛡️ **Security Layer**

It ensures your backend (Flask/Django/FastAPI) runs **fast, secure, and scalable** in production.

### 🔍 **How It Works**
- Accepts requests from users.  
- Forwards them to your backend app.  
- Sends responses back quickly and efficiently.

### 🧱 **Why Use Nginx**
- Protects backend from direct internet exposure.  
- Handles **thousands of concurrent users** with ease.  
- Balances load across multiple backend instances.  
- Supports HTTPS, caching, and static file serving.

---

## 🧵 **Threading in the Project**

### 💬 **Interview Question**
> **Q:** “Where have you used threading in this project?”

### 🔧 **Example Snippet**
```python
import threading

t1 = threading.Thread(target=func1, args=(...,))
t2 = threading.Thread(target=func2, args=(...,))
```

Or using `ThreadPoolExecutor` for easier and safer management:

```python
from concurrent.futures import ThreadPoolExecutor, as_completed
```

---

### ⚙️ **Why Threading?**

Multithreading allows **multiple tasks to run concurrently** within a single process — ideal for:
- File I/O operations  
- Network or API requests  
- Bulk data processing  

---

## 🧩 **Implementation in Resume Parser**

### 🔄 **Use Case**
We used **threading** to handle **bulk resume uploads** efficiently.

### 🔍 **Workflow**
1. When a user uploads resumes, the **main thread** starts a **background thread** for processing.  
2. The server returns a **`202 Accepted`** response immediately with a `task_id`.  
3. Inside that background thread, a **`ThreadPoolExecutor`** runs to process multiple resumes **in parallel**.

### ⚙️ **Example Configuration**
Using 8 workers:
- Each worker extracts text.
- Sends the data to **Gemini AI API**.
- Collects and stores the response.

⏱ **Result:**  
Processing time reduced by roughly **8x compared to sequential execution**.

---

## 🧩 **Concurrency Safety**

To avoid **race conditions**, a `threading.Lock` is used when updating shared variables like:
- Progress counters  
- Status tracking dictionary  

✅ This ensures thread-safe updates and consistent progress tracking.

---

## ⚡ **Rate Limiting Considerations**

### 🚨 **The Problem**
Initially:
```python
max_workers_resume_processing = 100
```

Running 100 threads at once caused:
- **429 Too Many Requests** errors  
- **Rate limit hits** from Gemini’s API

### ✅ **The Fix**
Reduced the concurrency level:
```python
max_workers_resume_processing = 8
```

🎯 This balance achieved:
- Faster overall performance  
- Zero API rate-limit errors

---

## 🧾 **Summary**

| Feature | Before Optimization | After Optimization |
|----------|---------------------|--------------------|
| Text Extraction | Slower (Pyresparser only) | Faster (PyPDF2 + fallback) |
| Threading | Manual Threads | ThreadPoolExecutor |
| Speed | Sequential (1×) | Parallel (~8× faster) |
| API Stability | Frequent 429 Errors | Stable after limiting to 8 workers |

---

## 🧰 **Key Tech Stack**
- 🐍 **Python 3**
- 📦 **PyPDF2**
- 🧠 **Pyresparser**
- ⚙️ **ThreadPoolExecutor**
- 🌐 **Nginx**
- 🔒 **Flask Backend**
- 🤖 **Gemini AI API**

---

## 🏁 **End of Technical Notes**

> “Efficient design is not just about faster code — it’s about smarter execution.” 💡
```

---
