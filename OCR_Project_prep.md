## Q: How did you handle MRZ numbers on images of passports or other documents in your OCR project?

A: I used an advanced OCR pipeline that included orientation correction and specific logic for MRZ (Machine Readable Zone) extraction. My approach involved:
- Ensuring the image was properly oriented before text extraction.
- Using a prompt-driven vision model to extract all passport fields, with special attention to MRZ lines and passport numbers.
- Applying rules to distinguish between similar-looking characters (e.g., 'I' vs '1') based on passport number patterns.
- Returning all extracted data in a clean, structured JSON format, with dates strictly in YYYY-MM-DD and missing fields as null.
- Removing all special/non-printable characters for a clean output.
This ensured high accuracy and reliability in extracting MRZ and other key details from passport images.
A Production-ready UAE Document OCR API with:

FastAPI

Gemini Vision OCR

JWT Authentication

Rate limiting

Multi-API-Key load balancing

12+ official document types supported

PDF → image conversion

JSON validation


Here is a **clear, step-by-step explanation** of what happens **after you upload a file** to any of your OCR endpoints (passport, visa, EID, etc.), and **what each library is used for** in the process.

---

# ✅ **WHAT HAPPENS AFTER A USER UPLOADS A FILE (STEP-BY-STEP)**

Below is *exactly* what happens inside your FastAPI OCR service after a user uploads an image or PDF.

---

# 🚀 **STEP 1 — FastAPI Receives the Uploaded File**

Example endpoint:

```python
@app1.post("/extract_passport_details")
async def extract_pass_details(image: UploadFile = File(...), ... )
```

FastAPI gives you an `UploadFile` object containing:

* filename
* content-type
* raw file bytes

If no file → return **400 Bad Request**.

---

# 🚀 **STEP 2 — File Type is Checked**

The extension is extracted:

```python
file_ext = image.filename.lower().split('.')[-1]
```
Client Upload (JPG/PNG/PDF)
         ↓
    Validation
         ↓
   File Type Check
         ↓
    ┌────┴────┐
    ↓         ↓
  Image      PDF
    ↓         ↓
Read Bytes  Read Bytes → Convert to Image (PyMuPDF)
    ↓         ↓
    └────┬────┘
         ↓
   PIL Image Object
         ↓
Google Gemini AI (OCR)
         ↓
  Extracted Data (JSON)
         ↓
   Return to Client


Used ngnix for 

1. Reverse Proxy (Entry Point)

Client Request → Nginx (Port 8000) → FastAPI App (Port 8000)

Single entry point: All client requests go through Nginx first
Hides backend: Clients don't directly access your FastAPI servers
Security layer: Nginx sits between the internet and your application

2. Load Balancing

3. Large File Upload Handling

client_max_body_size 200M;



Internet
    ↓
Nginx (Port 8000)
    ↓ (Load Balancer)
    ├─→ FastAPI App Instance 1 (app:8000)
    ├─→ FastAPI App Instance 2 (app:8000)  ← Can scale with docker-compose
    └─→ FastAPI App Instance 3 (app:8000)

middlewares
	
1. Nginx (receives request)
   ↓
2. FastAPI receives proxied request
   ↓
3. SlowAPIMiddleware (checks rate limit)
   ↓
4. FastAPI built-in middleware (exception handling)
   ↓
5. Your endpoint function
   ↓
6. Response flows back through middleware stack
   ↓
7. Nginx sends response to client

You support four file formats:

| Extension  | Meaning  | Supported              |
| ---------- | -------- | ---------------------- |
| `jpg`      | image    | ✔                      |
| `jpeg`     | image    | ✔                      |
| `png`      | image    | ✔                      |
| `pdf`      | document | ✔                      |
| `doc/docx` | MS Word  | ❌ (commented-out code) |

If the extension is not allowed → return **400 invalid format**.

---

# 🚀 **STEP 3 — File Converted Into an Image**

### ✔ If the file is JPG/JPEG/PNG:

```python
image_data = await image.read()
image = Image.open(BytesIO(image_data))
```

So you load it as a **PIL Image** object.

### ✔ If the file is a PDF:

You extract **the first page of the PDF** and convert it into an image:

```python
pdf_document = fitz.open(stream=pdf_bytes, filetype="pdf")
page = pdf_document.load_page(0)
pix = page.get_pixmap(matrix=fitz.Matrix(2.0,2.0))
img_data = pix.tobytes("png")
image = Image.open(BytesIO(img_data))
```

This gives you a **high-resolution PNG image**.

---

# 🚀 **STEP 4 — The Image Is Sent to Gemini Vision API**

Every endpoint calls one OCR function, for example:

```python
data, status_code = await pass_ocr_extraction(image)
```

Inside it:

### 1. A Gemini model is selected from your model pool

```python
model = initialize_gemini_model()
```

This chooses a **random Google API key** for load balancing.

### 2. A detailed prompt is built

Each document type has a different prompt telling Gemini:

* How to read the text
* What fields to extract
* Format must be **JSON**
* Dates converted to `YYYY-MM-DD`
* If unclear, return `null`

### 3. The API call is made

```python
response = model.generate_content([prompt, image])
```

### 4. Gemini returns JSON inside `json ... `

You strip the backticks and parse:

```python
parsed_data = json.loads(raw_content)
```

### 5. You validate required fields

If required fields are present → success (200)
If missing or incorrect → fail (400)

---

# 🚀 **STEP 5 — Data Is Returned to FastAPI**

Success example:

```json
{
  "data": { ...extracted fields... },
  "sts": 200,
  "msg": "Success"
}
```

Fail example:

```json
{
  "msg": "The provided document is not suitable...",
  "sts": 400
}
```

---

# 🔐 **STEP 6 — Token Verification (Before Extraction)**

Every endpoint is protected:

```python
_: None = Depends(verify_token)
```

FastAPI extracts token → sends to:

```python
verify_token(token)
```

If token invalid → **401 Unauthorized**

If valid → extraction proceeds.

---

# 🛡 STEP 7 — Rate Limiter Checks

Every route is limited:

```python
@limiter.limit("5/minute")
```

If too many requests → **429 Too Many Requests**

---

# 📦 **FULL LIST OF LIBRARIES AND WHY YOU USE EACH ONE**

Below is a very clear explanation of every important library and what role it plays.

---

# 📌 **1. FastAPI**

Used for:

* Web server
* Request handling
* File upload
* Dependency injection (`verify_token`)
* Exception management

---

# 📌 **2. slowapi**

Used for:

* **Rate limiting** (restricting to 5 requests/minute)
* Avoiding API abuse
* Handling IP-based throttling

---

# 📌 **3. jose (python-jose)**

Used for:

* Creating JWT access tokens
* Creating refresh tokens
* Verifying tokens
* Encoding/decoding payloads

---

# 📌 **4. passlib (bcrypt)**

Used for:

* Password hashing
* Password verification

(Not used in OCR, only for login/auth.)

---

# 📌 **5. google.generativeai (Gemini API)**

Used for:

* Calling **Gemini Vision** OCR model
* Handling image + text prompts
* Generating structured JSON output

This is your main OCR engine.

---

# 📌 **6. Pillow (PIL)**

Used for:

* Opening JPG/PNG files
* Loading images from bytes
* Converting PDF pages into PIL images

---

# 📌 **7. fitz (PyMuPDF)**

Used for:

* Opening PDF files
* Extracting pages
* Converting PDF pages → images
* Increasing image resolution

---

# 📌 **8. python-dotenv**

Used for:

* Loading `.env` file
* Loading multiple Google API keys
* Secure configuration

---

# 📌 **9. random**

Used for:

* Randomly selecting which Gemini model to use
  (to distribute load across multiple API keys)

---

# 📌 **10. re (Regular Expressions)**

Used for:

* Cleaning text fields
* Removing special characters
* Policy number extraction

---

# 📌 **11. json**

Used for:

* Parsing JSON from Gemini output
* Returning JSON responses

---

# 📌 **12. uvicorn**

Used to run the FastAPI server.

---

# 📌 **13. BytesIO**

Used for:

* Converting byte streams → images
* Temporary in-memory handling of files

---

# 📌 **14. JWT Token Libraries**

Used for:

* Token creation
* Token verification
* Securing endpoints

---

# 🎯 FINAL SUMMARY

When a user uploads an image or PDF:

1. File arrives at FastAPI route
2. Extension is verified
3. PDF → image conversion if needed
4. Image is sent to Gemini Vision
5. Gemini returns JSON
6. Your code validates and cleans it
7. Response is returned
8. Token + rate-limit checks secure the route

Everything is powered by:

### **FastAPI + Gemini Vision OCR + JWT + SlowAPI rate limiter + PyMuPDF + Pillow**

---
Here is a short, clear list of **all the libraries you are using** and **what they do** — very simple:

---

# ✅ **Libraries Used (Short & Clear)**

### **1. FastAPI**

For creating APIs and handling requests.

### **2. slowapi**

For rate limiting (5 requests per minute).

### **3. python-jose**

For JWT token creation & verification.

### **4. passlib (bcrypt)**

For password hashing & verification.

### **5. google.generativeai**

For calling Gemini Vision API (OCR engine).

### **6. Pillow (PIL)**

For opening and working with images (JPG/PNG).

### **7. PyMuPDF (fitz)**

For reading PDF files and converting PDF pages → images.

### **8. python-dotenv**

For loading `.env` file (API keys).

### **9. re (Regular Expressions)**

For cleaning text and extracting patterns.

### **10. json**

For parsing and generating JSON data.

### **11. uvicorn**

FastAPI server runner (local / production).

### **12. BytesIO**

To convert raw bytes → image objects.

### **13. random**

To randomly select a Gemini model from the pool.

---

If you want, I can prepare a **one-line purpose** for each library in a table.

If you want, I can draw this into a **flowchart**, or convert it into **documentation**, or generate a **diagram** explaining the entire system.


PDF file
 ↓
Read as bytes
 ↓
Open PDF using PyMuPDF
 ↓
Load page
 ↓
Render page as image (high DPI)
        Why Matrix(2.0, 2.0) Is Important 🔥

          Say this if asked:

          “Scaling the PDF page increases resolution, which improves text clarity and OCR accuracy, especially for small fonts.”
 ↓
Convert to PNG bytes
 ↓
Convert to PIL Image
 ↓
OCR processing


For this OCR i have used Openai first all images are converted to base64 and then i have passs