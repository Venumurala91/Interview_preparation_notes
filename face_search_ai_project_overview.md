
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

