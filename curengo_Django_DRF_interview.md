## 🎯 Core Technologies & Frameworks

### 1. Django REST Framework (DRF)
**Interview Questions:**
- Explain serializers, validators, and nested serializers
- Difference between APIView, GenericAPIView, ViewSet, and ModelViewSet
- How does DRF handle authentication and permissions?
- What are mixins in DRF?


### 2. JWT Authentication
**Interview Questions:**
- How does JWT token-based authentication work?
- Explain access tokens vs refresh tokens
- What is token blacklisting and why use it?
- How to implement custom JWT claims?


### 3. Custom User Model & Authentication
**Interview Questions:**
- Why and how to create a custom User model in Django?
- Explain AbstractUser vs AbstractBaseUser
- How to implement multi-factor authentication (OTP)?
- How to handle multiple authentication methods (email, mobile, password)?


### 4. Celery & Asynchronous Tasks
**Interview Questions:**
- What is Celery and when to use it?
- Explain task queues, workers, and brokers
- How to handle task failures and retries?
- What's the difference between Celery and Django background tasks?


### 5. Elasticsearch Integration
**Interview Questions:**
- When to use Elasticsearch vs database queries?
- How to index Django models in Elasticsearch?
- Explain full-text search vs relational database search


---

## 🔐 Security & Best Practices

### 6. Security Implementation
**Interview Questions:**
- How to implement CORS in Django?
- What is IP whitelisting?
- How to secure file uploads/downloads?
- Explain CSRF protection


---

## 📊 API Design & Documentation

### 7. RESTful API Design
**Interview Questions:**
- REST API best practices
- How to version APIs?
- Pagination strategies
- Error handling in APIs


### 8. PDF Generation
**Interview Questions:**
- How to generate PDFs in Django?
- WeasyPrint vs ReportLab?


---

## 🔥 High-Priority Interview Questions for This Project

- Explain the complete authentication flow in this application (JWT + OTP)
- How does the organization-based multi-tenancy work?
- Walk me through creating a bill for a patient (transaction handling, services)
- How would you optimize slow queries in the patient listing?
- Explain the permission system and how to add a new role
- How does file upload/download work with S3?
- What's the difference between IP and OP admissions in the system?
- How would you implement search across patients? (Elasticsearch)
- Explain how Celery tasks are configured and used
- How to ensure data isolation between different organizations?


---

## 📚 Recommended Study Areas

- Django ORM mastery - Complex queries, optimization
- DRF serializers - Nested, custom validation
- Authentication patterns - JWT, OAuth, MFA
- Async processing - Celery, message queues
- Cloud services - AWS S3, storage strategies
- API security - CORS, permissions, rate limiting
- Database design - Healthcare domain modeling
- Search optimization - Elasticsearch basics


------

## 📝 IMPORTANT INTERVIEW QUESTIONS & ANSWERS
**Based on your actual codebase, here are critical questions with detailed answers:**


### 1. Q: Explain the complete authentication system in this application

**Answer:**
This application has 4 authentication methods:

**A) Email + Password Login:**

**B) Mobile + Password Login:**

**C) OTP-Based Login (Mobile):**
```python
# Flow in OTPLogin view:
1. User provides mobile number
2. System generates 6-digit OTP using secrets.choice(range(100000, 999999))
3. OTP saved in database with unique token (UUID)
4. SMS sent via external API (Fast2SMS)
5. User verifies OTP with token
6. Returns JWT access + refresh tokens
```

**D) Email Verification + Password:**

**JWT Configuration:**
```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=3),
    'BLACKLIST_AFTER_ROTATION': True,
    'SIGNING_KEY': JWT_SECRET_KEY,
}
```


---

### 2. When to use Elasticsearch vs Database?

**Elasticsearch:**
- Full-text search across multiple fields
- Fuzzy matching (typos, partial names)
- Searching large datasets (1000+ patients)
- Complex search queries with relevance scoring


---

### 3. Explain the soft delete pattern. Where is it used?

Soft delete in Django means not actually removing a record from the database, but marking it as deleted so it:

- ❌ does not appear in normal queries
- ✅ can be restored later
- ✅ keeps history, relations, and audit data intact


---

### 4. What is token blacklisting? Why is it needed for JWT?

Token Blacklisting is a mechanism to invalidate JWT tokens before they naturally expire.

**Scenario:**
1. User logs in → Gets JWT valid for 1 day
2. User logs out after 1 hour
3. JWT is still valid for 23 hours! ⚠️
4. If token stolen, attacker can use it

**Without Blacklisting:**
1. User logs in → Gets tokens
2. User logs out → Backend says "OK, logged out"
3. Attacker steals the old token from user's device/browser
4. Attacker uses the token → Still works! 🚨
   Because the token is valid until expiry (1-3 days)


---

### 5. How does JWT signature verification work?

```python
# Your settings
SIMPLE_JWT = {
    'SIGNING_KEY': JWT_SECRET_KEY,  # Secret key
}

# Library does:
header = base64encode({"alg": "HS256", "typ": "JWT"})
payload = base64encode({"user_id": 123, "exp": 1639587600})
signature = HMACSHA256(header + "." + payload, JWT_SECRET_KEY)

jwt_token = header + "." + payload + "." + signature
```


---

## 1. MODEL DEFINITION BASICS

### Q: How do you create a Django model?

**Answer with your code:**
```python
# From accounts/models.py

# 1. Basic Model
class Organization(Base):
    name = models.CharField(max_length=100, unique=True, null=True, blank=True)
    email = models.EmailField(unique=True, null=True, blank=True)
    phone = models.CharField(max_length=100, null=True, blank=True)
    
    def __str__(self):
        return self.name
```

The `__str__` method defines the string representation of the model instance. When you convert an Organization object to a string, it returns the organization's name.

```python
org = Organization.objects.get(id=1)
print(org)  # Output: "Acme Corp" instead of "<Organization object>"
```

**In simple words:** `__str__` is used to convert python object to string


---

### Q: Explain Field Types and Parameters

```python
class Patient(Base):
    # CharField - text with max length
    first_name = models.CharField(max_length=100, blank=True)
    
    # EmailField - validates email format
    email = models.EmailField(null=True, blank=True)
    
    # IntegerField - whole numbers
    age = models.IntegerField(null=True, blank=True)
    
    # TextField - unlimited text
    notes = models.TextField(null=True, blank=True)
    
    # DateTimeField - timestamp
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # BooleanField - True/False
    is_active = models.BooleanField(default=True)
    
    # FloatField - decimal numbers
    total_amount = models.FloatField(default=0.00)
    
    # JSONField - store JSON data
    experience = models.JSONField(null=True, blank=True)
    
    # Choices - dropdown options
    gender = models.CharField(
        max_length=10, 
        choices=GENDER,  # [('M', 'Male'), ('F', 'Female')]
        null=True
    )
```


---

## Django Relationships

### 1. ForeignKey (Many-to-One)

```python
class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    # Many books → One author


author = Author.objects.create(name="J.K. Rowling")
book1 = Book.objects.create(title="Harry Potter 1", author=author)
book2 = Book.objects.create(title="Harry Potter 2", author=author)

# Access forward: book → author
book1.author.name  # "J.K. Rowling"

# Access reverse: author → books (adds "_set")
author.book_set.all()  # QuerySet of all books
```


---

### 2. OneToOneField (One-to-One)

```python
class User(models.Model):
    username = models.CharField(max_length=100)

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField()

user = User.objects.create(username="john_doe")
profile = Profile.objects.create(user=user, bio='Developer')

# Access forward: profile → user
profile.user.username  # "john_doe"

# Access reverse: user → profile
user.profile.bio  # "Developer"
```


---

## 🔄 TWO-WAY TRANSLATION

### Direction 1: Python → JSON (Serialization)

```python
# Python Object (Model)
user = User.objects.get(id=1)
# User(id=1, email='john@example.com', mobile='1234567890')

# ❌ Can't send this to browser!

# ✅ Use Serializer
serializer = UserSerializer(user)
print(serializer.data)

# Output: JSON (can send to browser!)
{
    'id': 1,
    'first_name': 'John',
    'last_name': 'Doe',
    'email': 'john@example.com',
    'mobile': '1234567890'
}
```


---

### Direction 2: JSON → Python (Deserialization)

```python
# JSON from browser
request_data = {
    'email': 'jane@example.com',
    'mobile': '9876543210',
    'first_name': 'Jane'
}

# ❌ Can't save this directly to database!

# ✅ Use Serializer
serializer = UserSerializer(data=request_data)
if serializer.is_valid():
    user = serializer.save()  # Creates User object in database
```


---

### Example Serializer

```python
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User  # ← Connected to User model
        fields = ['id', 'first_name', 'last_name', 'email', 'mobile']
```


---

### 📊 COMPARISON TABLE

| Without Serializer | With Serializer |
|-------------------|----------------|
| Manual JSON conversion | Automatic |
| Manual validation | Built-in validation |
| Error-prone | Type-safe |
| Lots of code | Minimal code |
| Hard to maintain | Easy to maintain |


---

### Q: Difference between Serializer and ModelSerializer?

**A:**
- **Serializer:** Standalone, custom fields, no database connection
- **ModelSerializer:** Connected to model, auto-generates fields from model, can save/update database


---

### Q: Why use serializers?

**A:**
- **Validation** - Ensure data integrity
- **Conversion** - Python ↔ JSON
- **Security** - Control what fields are exposed
- **Code reuse** - Same serializer for multiple views


---

## Middlewares

```python
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',           # 1
    'django.contrib.sessions.middleware.SessionMiddleware',    # 2
    'django.middleware.common.CommonMiddleware',               # 3
    'corsheaders.middleware.CorsMiddleware',                   # 4
    'django.middleware.csrf.CsrfViewMiddleware',               # 5
    'django.contrib.auth.middleware.AuthenticationMiddleware', # 6
    'django.contrib.messages.middleware.MessageMiddleware',    # 7
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # 8
    # 'accounts.whitelisting_middleware.IPWhitelistingMiddleware', # 9 (disabled)
]
```


---

### 'django.contrib.sessions.middleware.SessionMiddleware'

**What it does:**
- Creates a session ID for each visitor
- Stores session data in database/cache
- Sends session cookie to browser

```
First Request from Browser:
Browser → Django
Django creates session: session_id = "abc123xyz"
Django ← Browser (Sets Cookie: sessionid=abc123xyz)

Next Request:
Browser → Django (Cookie: sessionid=abc123xyz)
Django recognizes: "Oh, this is the same user!"
```


---

### 'django.middleware.common.CommonMiddleware'

```
User types: https://yoursite.com/api/patients
Middleware redirects to: https://yoursite.com/api/patients/
(Notice the trailing slash)
```


---

### 'corsheaders.middleware.CorsMiddleware'

```python
CORS_ALLOW_ALL_ORIGINS = True  # Any website can call your API
CORS_ALLOW_ALL_METHODS = True  # GET, POST, PUT, DELETE allowed
CORS_ALLOW_ALL_HEADERS = True  # Any header allowed
```


---

### 'django.middleware.csrf.CsrfViewMiddleware'

- Generates CSRF token for forms
- Validates token on POST/PUT/DELETE requests
- Rejects requests without valid token


---

### 'django.contrib.auth.middleware.AuthenticationMiddleware'

- Looks at session/JWT token
- Finds corresponding user in database
- Attaches user to request object


---

### Middleware Flow Diagram

```
Browser Request: GET /api/patients/
        ↓
┌─────────────────────────────────────┐
│ 1. SecurityMiddleware                │ → Adds security headers
├─────────────────────────────────────┤
│ 2. SessionMiddleware                 │ → Loads session (for admin)
├─────────────────────────────────────┤
│ 3. CommonMiddleware                  │ → Adds trailing slash
├─────────────────────────────────────┤
│ 4. CorsMiddleware                    │ → Adds CORS headers
├─────────────────────────────────────┤
│ 5. CsrfViewMiddleware                │ → Checks CSRF token
├─────────────────────────────────────┤
│ 6. AuthenticationMiddleware          │ → Sets request.user from JWT
├─────────────────────────────────────┤
│ 7. MessagesMiddleware               │ → Loads messages
├─────────────────────────────────────┤
│ 8. XFrameOptionsMiddleware           │ → Prevents iframe embedding
└─────────────────────────────────────┘
        ↓
   Your View (PatientList)
   returns Response
        ↓
┌─────────────────────────────────────┐
│ Go back through middleware          │
│ (in reverse order)                  │
└─────────────────────────────────────┘
        ↓
   Browser gets Response
```


---

## DJANGO REST FRAMEWORK - API VIEWS

### 1. API View Types

```python
# Base Views
APIView                          # Full control, define all methods manually

# Generic Views  
generics.ListAPIView             # GET - list all
generics.CreateAPIView           # POST - create new
generics.RetrieveAPIView         # GET - get single object
generics.UpdateAPIView           # PUT/PATCH - update object
generics.DestroyAPIView          # DELETE - delete object

# Combined Generic Views
generics.ListCreateAPIView       # GET (list) + POST (create)
generics.RetrieveUpdateAPIView   # GET + PUT/PATCH
generics.RetrieveDestroyAPIView  # GET + DELETE
generics.RetrieveUpdateDestroyAPIView  # GET + PUT/PATCH + DELETE

# ViewSets (Advanced)
ModelViewSet                     # All CRUD operations automatically
ReadOnlyModelViewSet             # Only GET operations
```


---

### Example: Class-Based View

```python
class PatientList(APIView):
    permission_classes = [IsAuthenticated]  # Shared across methods
    serializer_class = PatientSerializer
    
    def get(self, request):
        # GET logic
    
    def post(self, request):
        # POST logic
```

**Pros:**
- ✅ Code reuse through inheritance
- ✅ Multiple HTTP methods in one class
- ✅ Generic views (CRUD in 3 lines)
- ✅ Built-in authentication, permissions, serialization
- ✅ Best for large projects (100+ endpoints)

**Cons:**
- ❌ More boilerplate for simple APIs
- ❌ Steeper learning curve


---

### Flask/FastAPI (Function-Based)

```python
@app.get("/api/patients/")
```python
@app.get("/api/patients/")
async def get_patients():
    # GET logic
    return {"patients": [...]}


@app.post("/api/patients/")
async def create_patient(patient: PatientSchema):
    # POST logic
    return {"id": 1}
```

**Pros:**
- ✅ Simpler, less code
- ✅ Easier to learn
- ✅ Faster for small projects
- ✅ FastAPI has auto-docs + type hints

**Cons:**
- ❌ No inheritance/reuse
- ❌ Repeat auth/validation in every function
- ❌ Manual CRUD implementation


---

### Key Differences

| Feature | Django DRF | Flask/FastAPI |
|---------|-----------|---------------|
| Style | Class-based | Function-based |
| Code Reuse | Inheritance | Copy-paste |
| CRUD | Built-in (generics) | Manual |
| Best For | Large projects | Small/Microservices |
| Learning Curve | Steeper | Easier |
| Boilerplate | More | Less |


---

### When to Use What?

**Django DRF:**
- Large monolithic applications
- Complex business logic
- Need ORM, admin panel, built-in auth
- Enterprise healthcare/banking systems

**Flask:**
- Simple REST APIs
- Need full control
- Lightweight microservices

**FastAPI:**
- Modern async APIs
- Auto-generated docs (OpenAPI)
- Type-safe with Pydantic
- High-performance microservices


---

### Code Comparison Example

```python
# Flask - 3 separate functions
@app.get("/patients/<id>")
def get_patient(id): pass

@app.put("/patients/<id>")
def update_patient(id): pass

@app.delete("/patients/<id>")
def delete_patient(id): pass

# DRF - 1 class, all methods
class PatientDetail(APIView):
    def get(self, request, id): pass
    def put(self, request, id): pass
    def delete(self, request, id): pass

# DRF Generic - 1 line!
class PatientDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Patient.objects.all()
    serializer_class = PatientSerializer
```


---

## 🎓 INTERVIEW ANSWER

### Q: What is Django Channels and why use it?

**A:** "Django Channels is an extension that enables Django to handle WebSockets and other async protocols beyond HTTP, providing real-time, bidirectional communication.

**Why use it:**
- **Real-time updates** - Push data to clients instantly without polling
- **WebSocket support** - Persistent connections for live features
- **Efficiency** - One connection vs thousands of HTTP requests
- **Bidirectional** - Server can push updates to clients


---

### 🆚 CHANNELS vs REST API

| Feature | REST API | Django Channels |
|---------|----------|----------------|
| Communication | Request-Response | Persistent Connection |
| Direction | Client → Server | ↔ Bidirectional |
| Real-time | ❌ Must poll | ✅ Instant push |
| Efficiency | ❌ Multiple requests | ✅ One connection |
| Use Case | CRUD operations | Real-time updates |
| Protocol | HTTP | WebSocket/HTTP2 |
| Your Project | ✅ Currently using | ❌ Not using |


---

### 💡 YOUR PROJECT USE CASES

**Where Channels Would Add Value:**
- **ICU Dashboard** - Real-time vital signs monitoring
- **Emergency Notifications** - Instant alerts to doctors
- **Bed Availability** - Live updates on bed status
- **Appointment Queue** - Live waiting room display
- **Doctor-Patient Chat** - Real-time messaging
- **Lab Results** - Instant notification when ready
- **Surgery Status** - Live updates to family

**Currently you have:** REST API + Celery (async tasks)  
**Could add:** Channels (real-time communication)


---

### Architecture Comparison

```
Without Channels (Your Current):
Frontend → REST API → Django → Database
         (HTTP Request/Response)

With Channels:
Frontend ↔ WebSocket ↔ Django Channels ↔ Database
         (Persistent Connection)    ↕
                              Redis/Channel Layer
                                    ↕
                            Other Connected Clients
```


---

## 🚦 WHAT IS THROTTLING?

**Throttling = Rate Limiting** = Controlling how many requests a user can make in a time period


---

## 🔥 WHAT IS CELERY?

**Celery = Background Task Worker**

Runs time-consuming tasks outside the main request/response cycle so your API stays fast.


---

## 📦 WHAT IS REDIS?

**Redis = Message Queue (Broker)**

Acts as the middleman between Django and Celery workers. Stores task queue in memory (super fast).


---

## 🔄 HOW IT WORKS IN YOUR PROJECT

```
Django API Request
    ↓
"Generate patient medications for next 24 hours"
    ↓
Add task to Redis queue (returns immediately)
    ↓
Celery Worker picks up task
    ↓
Processes in background (takes 5 minutes)
    ↓
Done! (User doesn't wait)
```

**Summary:**  
Celery is a distributed task queue for running background jobs. Redis acts as the message broker. We use it to:
- **Scheduled tasks** - Auto-generate medication/diet/vitals schedules every X minutes
- **Long-running tasks** - Process heavy operations without blocking API response
- **Async processing** - Keep API fast while tasks run in background

**Bottom Line:** Celery + Redis = Fast API + Background Jobs. Essential for your healthcare scheduling system!