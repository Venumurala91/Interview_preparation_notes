# VoIP Project Interview Preparation

## SQLAlchemy Challenges

### Fetching Users: `.first()` vs `.all()`
When checking for users (e.g., during login), specific methods should be used based on whether you need a single record or multiple records.

#### `.first()` - Returns one User object or None
Use this when you expect a unique result, such as searching by a unique username or ID.
```python
user = db.query(User).filter(User.username == "admin").first()
# Result: User object  OR  None
```

#### `.all()` - Returns a list
Use this when you want to retrieve all matching records.
```python
users = db.query(User).filter(User.username == "admin").all()
# Result: [User1, User2, ...]  OR  []
```

---

## Object Inspection
If you have a user object (e.g., `<objectX0123122>`) and want to inspect its contents:

### View all attributes as a dictionary
```python
user.__dict__
```

### Print multiple fields
```python
f"{user.username}, {user.user_email}, {user.user_status}"
```

---

## Security

### Password Hashing
For password generation and hashing, libraries like `hashlib` and `secrets` are used.

#### SHA256 / SHA512
These are cryptographic hash algorithms used to convert passwords into a fixed-length unreadable string.

**Example Flow:**
```mermaid
graph LR
    A[Password: "mypassword123"] -->|SHA512 Algorithm| B[Hash: "3c9909...44c2"]
```
*Note: The hash is a fixed-length string (e.g., 128 chars for SHA512).*

### JWT (JSON Web Tokens)
JWTs are used for secure transmission of information. A JWT consists of three parts:
1.  **Header**: Contains metadata about the token (type and signing algorithm).
2.  **Payload**: Contains the claims (e.g., user ID, expiry).
3.  **Signature**: Generated using the header, payload, and a secret key.

**Key Components:**
*   **Algorithms**: Common algorithm is `HS256`.
*   **Secret**: A secret key known only to the server.
*   **Time Delta**: Used to set the expiration time (`exp`) for access tokens.

---

## Performance Optimization

### Optimizing API Response Time with BackgroundTasks
**Problem:** The Login API was slow because it waited for the audit log to be saved to the database before sending the response to the user.

**Solution:** Use FastAPI's `BackgroundTasks` to run non-critical operations (like saving audit logs) *after* the response has been sent.

**Implementation:**
```python
from fastapi import BackgroundTasks, Depends

@router.post("/login")
def login(background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    # ... auth logic ...
    
    # Add the task to be executed after the response is sent
    background_tasks.add_task(create_audit_log, db=db, action="LOGIN", ...)
    
    return {"access_token": token}  # Returns immediately
```

**Result:**
*   **Response time:** Reduced significantly (e.g., 150ms → 50ms).
*   **Audit log:** Still saved safely in the background.
*   **Throughput:** Non-blocking execution improves overall system performance.


# FreeSWITCH ESL Settings
FREESWITCH_ESL_HOST: str = "127.0.0.1"
FREESWITCH_ESL_PORT: int = 8021
FREESWITCH_ESL_PASSWORD: str = "ClueCon"

# Gateway Webhook Settings (Go Service Integration)
GATEWAY_WEBHOOK_URL: str = "http://host.docker.internal:8080/api/v1/gateway-webhook"
GATEWAY_WEBHOOK_TIMEOUT: int = 10  # seconds
GATEWAY_WEBHOOK_ENABLED: bool = True

FreeSWITCH is a powerful, open-source telephony platform designed to route and manipulate audio, video, and text communication. It acts as the core engine for many Voice over IP (VoIP) systems, including the one you are building.