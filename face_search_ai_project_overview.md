
# 🎡 Face Search AI — Theme Park Photo Search & Management System

**Face Recognition Powered Guest-Photo Experience**
*Search, Download & Manage Event Photos Seamlessly with AI.*

---

## 🚀 Overview

This AI-powered system lets guests **find and download their event photos using face recognition.**
Admins can manage image collections, users, and logs — all via a **unified FastAPI backend.**

🧠 **Core Stack**

* **InsightFace** → Face Detection & Embedding
* **Milvus** → Fast Similarity Search
* **SQLAlchemy** → Meta + Audit Data
* **FastAPI** → REST Backend & Authentication

**NumPy** is used for image representation and vector math. OpenCV loads images as NumPy arrays, InsightFace produces embeddings as NumPy vectors, and NumPy handles all linear algebra operations like preprocessing, normalization, and L2 distance computation. Without NumPy, fast numerical processing wouldn't be possible.

---

## ⚙️ Tech Highlights

| Category      | Tool                        | Purpose                         |
| ------------- | --------------------------- | ------------------------------- |
| Backend       | **FastAPI**                 | API & Web Endpoints             |
| DB Layer      | **SQLAlchemy**              | ORM + Audit Logging             |
| Face AI       | **InsightFace (buffalo_l)** | Detection & Embedding (512-d)   |
| Vector Search | **Milvus / pymilvus**       | Similarity Search (L2 distance) |
| Imaging       | **OpenCV, NumPy**           | Read, Preview, Watermark        |
| Config        | **dotenv**                  | Environment Management          |

---

## 👤 Guest Flow

1. **Login:** Guest enters name + mobile (auto registration for new users).
2. **Search Photos:** Upload a selfie → Face embedding → Milvus search (L2 threshold=1.0).
3. **Preview Matches:** Shows top matched photos.
4. **Download/Email:** Download as ZIP or email selected photos (async background task).
5. **Logout:** Session cookie cleared.

---

## 🧑‍💼 Admin Flow

1. **Login:** Secure admin authentication.
2. **Manage Collections:** Upload, sync, or delete image folders; view stats.
3. **User Management:** View or bulk-delete guests.
4. **Activity Logs:** Track all logins, searches, downloads.
5. **Admin Control:** Add admins, prevent self-deletion.
6. **Guest Impersonation:** Temporarily log in as guest for support/debugging.

---

## 🧩 API Overview

### 🔐 Authentication

| Endpoint        | Method | Description  | Auth   |
| --------------- | ------ | ------------ | ------ |
| `/login`        | POST   | Guest login  | Public |
| `/guest/logout` | POST   | Guest logout | Guest  |
| `/admin/login`  | POST   | Admin login  | Public |
| `/admin/logout` | POST   | Admin logout | Admin  |

### 👤 Guest APIs

| Endpoint                   | Method | Description            |
| -------------------------- | ------ | ---------------------- |
| `/api/collections`         | GET    | List photo collections |
| `/api/search/{collection}` | POST   | Face search            |
| `/api/download-selected`   | POST   | Download ZIP           |
| `/api/send-email`          | POST   | Email selected photos  |

### 🧑‍💼 Admin APIs

| Endpoint                              | Method | Description       |
| ------------------------------------- | ------ | ----------------- |
| `/api/admin/collections`              | GET    | Collection stats  |
| `/api/admin/update-collection/{name}` | POST   | Add/update images |
| `/api/admin/sync-collection/{name}`   | POST   | Sync collection   |
| `/api/admin/guests`                   | GET    | List guest users  |
| `/api/admin/activities`               | GET    | Activity logs     |
| `/api/admin/create-admin`             | POST   | Create new admin  |
| `/api/admin/login-as-guest/{id}`      | POST   | Impersonate guest |

---

## 🧠 Face Matching Workflow

```
[Image Upload]
      |
      v
[OpenCV + InsightFace] → Face Detection + 512D Embedding
      |
      v
[Milvus Vector DB] ←→ [New Query Embedding]
      |
[Vector Search: L2 Distance < 1.0]
      |
[Matched Previews Displayed to User]
```

7. What index type do you use in Milvus and why?

IVF_FLAT — provides balanced performance and accuracy for medium-large datasets.

🚀 What is IVF_FLAT in Milvus?

IVF_FLAT stands for Inverted File Index with Flat (brute-force) search inside each cluster.

It works in two steps:

Clusters the vector space into many buckets (nlist clusters).

At search time, it only searches a few relevant clusters (nprobe), instead of scanning the whole database.
------------------------------------------------------------------------------------------------------------
metric_type tells Milvus how to measure similarity between two embeddings.

Face embeddings (like from InsightFace) are just vectors.
To know whether two faces match, Milvus needs a way to compute "how close" two vectors are.

This is what metric_type controls.

⭐ The 3 most common metric types
1) L2 (Euclidean Distance)

Measures straight-line distance between two vectors.

Smaller = more similar

Used when embeddings are not normalized.
metric_type decides how vector similarity is calculated. Without it, Milvus wouldn't know how to find matching faces.

------------------------------------------------------------------------------------------------------------
Great — here is a **very clear, short, step-by-step real example** showing:

* how an **input image** becomes an **embedding**
* how this embedding is **compared** with **stored embeddings**
* which **library** does what
* and a tiny numeric example so you finally *see* how matching works.

This will make the whole pipeline crystal clear.

---

# 🖼️ **Example Scenario**

You have three images stored in the system:

```
A.jpg → embedding A
B.jpg → embedding B
C.jpg → embedding C
```

You now upload:

```
query.jpg
```

Your system must find which stored image matches the query.

---

# 🔥 Full Step-by-Step (with libraries)

## **Step 1 — Read image → NumPy array**

**Library:** OpenCV (`cv2`)

```python
img = cv2.imread("query.jpg")
```

OpenCV loads image as a **NumPy array**:

```
shape: (height, width, 3)
dtype: uint8
```

---

## **Step 2 — Detect face in the image**

**Library:** InsightFace (FaceAnalysis)

```python
faces = model.get(img)
face = faces[0]
```

InsightFace gives:

* bounding box (where the face is)
* aligned crop internally
* landmarks
* **embedding (`face.normed_embedding`)**

---

## **Step 3 — Extract embedding for the face**

**Library:** InsightFace

```python
embedding_q = face.normed_embedding
```

Here is a **tiny fake example of an embedding** (shortened to 6-dim for demonstration):

```
Query embedding:
[0.12, -0.33, 0.88, 0.55, -0.21, 0.44]
```

Actual InsightFace outputs **512-dim** vectors.

---

## **Step 4 — Milvus stores embeddings for all images**

Stored embeddings example (made short for explanation):

```
A.jpg → [0.13, -0.30, 0.87, 0.53, -0.20, 0.43]
B.jpg → [-0.55, 0.12, -0.44, 0.10, 0.23, -0.15]
C.jpg → [0.02, 0.50, 0.12, -0.77, 0.33, 0.08]
```

Inside Milvus collection, each row looks like:

| pk_id | image_path   | embedding (float_vector) |
| ----- | ------------ | ------------------------ |
| 1     | images/A.jpg | vector(512 floats)       |
| 2     | images/B.jpg | vector(512 floats)       |
| 3     | images/C.jpg | vector(512 floats)       |

**Library:** `pymilvus`

---

## **Step 5 — Send query embedding to Milvus**

Your code:

```python
result = collection.search([embedding_q], anns_field="embedding", limit=100)
```

Milvus now does this:

### 🔍 Search = compare query embedding with ALL stored embeddings

Comparison uses **metric_type** (L2 or IP).

---

# 💥 Let's do a small real numeric comparison example

### Query:

```
Q = [0.12, -0.33, 0.88, 0.55, -0.21, 0.44]
```

### Stored:

```
A = [0.13, -0.30, 0.87, 0.53, -0.20, 0.43]
B = [-0.55, 0.12, -0.44, 0.10, 0.23, -0.15]
C = [0.02, 0.50, 0.12, -0.77, 0.33, 0.08]
```

---

# 📏 **Step 6 — Calculate distance (example using L2)**

### L2 distance(Q, A)

```
= sqrt((0.12-0.13)^2 + (-0.33+0.30)^2 + ...)
= sqrt(0.0001 + 0.0009 + ... )
= 0.05   ← very small → VERY similar
```

### L2 distance(Q, B)

```
= 2.1  ← far
```

### L2 distance(Q, C)

```
= 1.8  ← far
```

---

# 🧠 Milvus search returns results sorted by distance:

```
1) A.jpg  distance=0.05
2) C.jpg  distance=1.8
3) B.jpg  distance=2.1
```

This is exactly what your code receives:

```python
for hit in results:
    print(hit.entity.get("image_path"), hit.distance)
```

---

# 🎯 **Step 7 — Apply Distance Threshold**

You set:

```
DISTANCE_THRESHOLD = 1.0
```

Check each distance:

| Image | Distance | < 1.0 ? | Match?       |
| ----- | -------- | ------- | ------------ |
| A.jpg | 0.05     | YES     | ✅ True Match |
| C.jpg | 1.8      | NO      | ❌ Ignore     |
| B.jpg | 2.1      | NO      | ❌ Ignore     |

So the only valid match is:

👉 **A.jpg**

---

# 🎉 Final Output Returned to the User

Your API returns:

```json
{
  "status": "1 potential match found",
  "results": [
    {
      "image_path": "images/A.jpg",
      "distance": 0.05,
      "web_path": "/images_preview/collection/A.jpg"
    }
  ]
}
```

---

# 🧱 **Here’s exactly which library handled each step**

| Step              | What happens                           | Library                  |
| ----------------- | -------------------------------------- | ------------------------ |
| Read Image        | JPEG → NumPy array                     | **OpenCV (cv2)**         |
| Detect Face       | Find face in image                     | **InsightFace**          |
| Extract Embedding | Convert face to 512-D vector           | **InsightFace**          |
| Normalize Vector  | common for ArcFace                     | **InsightFace**          |
| Store Embedding   | Insert into DB                         | **Milvus (pymilvus)**    |
| Search Embedding  | Compare vector with all stored vectors | **Milvus search engine** |
| Sort & Filter     | Remove bad matches                     | Your Python code         |
| Return Results    | JSON API response                      | **FastAPI**              |

---

# 🔥 One-sentence summary

**Your input image → InsightFace creates embedding → Milvus compares it with all stored embeddings → smallest distance means closest match → threshold filters good vs bad matches.**

---

If you want, I can draw a **diagram** showing the full pipeline visually.


---

## ⚡ Quick Data Flow Table

| Step           | Library/Model  | Metric       | Output         |
| -------------- | -------------- | ------------ | -------------- |
| Image Reading  | OpenCV / NumPy | -            | NumPy Array    |
| Face Detection | InsightFace    | 512-d        | Embedding      |
| Storage        | Milvus         | IVF_FLAT, L2 | Indexed Vector |
| Matching       | Milvus         | L2 < 1.0     | Match List     |
| Preview        | OpenCV         | JPG Quality  | UI Image       |

---

## 🔒 Security & Sessions

* All endpoints require **auth (except login)**
* **HTTP-only cookies** for sessions
* **Hashed passwords** for admins
* Full **audit logging** (logins, searches, downloads)

---

## 🧱 Internal Modules

| Module                     | Description                                  |
| -------------------------- | -------------------------------------------- |
| `database`                 | Models, sessions, password utils, audit logs |
| `dependencies`             | Auth dependencies for routes                 |
| `face_search_logic_milvus` | Core face embedding & search logic           |
| `payment`                  | Email + ZIP download handling                |
| `email_utils`              | Email sending logic                          |

---

## 🛰️ Special Services

* **Reverse Geocoding:** Tag collections by location
* **BackgroundTasks:** Async email + ZIP processing

---

## 📁 Static & Asset Paths

```
/static              → Guest assets  
/admin_static        → Admin dashboard assets  
/images, /preview    → Image & Preview Storage  
```

---

## 📸 Screenshot (Optional)

*Add UI screenshot or flow diagram here for quick visual impact.*

---

## 🧾 Quick Setup

```bash
git clone https://github.com/yourusername/face-search-ai.git
cd face-search-ai
pip install -r requirements.txt
uvicorn app:app --reload
```

> 🧩 Requires: Milvus running instance, .env file with DB creds, email config, etc.

---

## 🧠 Key Features Summary

✅ AI-powered photo retrieval
✅ Fast vector search with Milvus
✅ Admin dashboard & logging
✅ Guest auto-registration
✅ Email & ZIP downloads (async)
✅ Fully modular FastAPI backend

---

