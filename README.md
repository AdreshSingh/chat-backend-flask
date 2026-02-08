# 💬 Chat Application - Flask Backend

A lightweight, full-stack chat application with Flask backend and vanilla JavaScript frontend. Real-time messaging with user authentication and persistent storage.

---

## 🎨 UI Preview

### Authentication Page
![Signup/Login Page](.doc/images/singnup.png)

### Chat Interface
![User 1 Chat](.doc/images/user-1.png)
![User 2 Chat](.doc/images/user-2.png)

---

## 📁 Project Structure

```
chat-backend-flask/
│
├── client/                          # Frontend (Vanilla JavaScript)
│   ├── index.html                   # Chat page (main chat room)
│   ├── login.html                   # Login & Register page
│   ├── script.js                    # JavaScript logic & API calls
│   └── style.css                    # Styling
│
├── server/                          # Flask Backend
│   ├── app.py                       # Application entry point
│   ├── requirements.txt             # Python dependencies
│   │
│   ├── chat_app/                    # Main Flask application package
│   │   ├── __init__.py              # App factory & initialization
│   │   ├── config.py                # Configuration settings
│   │   ├── extensions.py            # Database, JWT, Migrate extensions
│   │   ├── models.py                # User & Message database models
│   │   │
│   │   └── api/                     # API Blueprints
│   │       ├── __init__.py          # Blueprint registration
│   │       ├── auth.py              # /auth endpoints (register, login)
│   │       ├── messages.py          # /messages endpoints (list, create)
│   │       └── users.py             # /users endpoints
│   │
│   ├── migrations/                  # Database migrations (Alembic)
│   │   ├── alembic.ini
│   │   ├── env.py
│   │   └── versions/                # Migration history
│   │       └── cfb5bc977647_initial_migration.py
│   │
│   └── venv/                        # Virtual environment (not included in repo)
│
└── README.md                        # This file
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)

### Installation

1. **Navigate to server directory:**
   ```bash
   cd server
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**
   - Windows:
     ```bash
     venv\Scripts\Activate.ps1
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the Flask server:**
   ```bash
   flask run --debug
   ```
   - Server runs on: `http://localhost:5000`

6. **Open frontend:**
   - Open `client/login.html` in your browser

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.1.2 | Web framework |
| Flask-CORS | 6.0.2 | Cross-Origin Resource Sharing |
| Flask-JWT-Extended | 4.7.1 | JWT authentication |
| Flask-SQLAlchemy | 3.1.1 | ORM for database |
| Flask-Migrate | 4.1.0 | Database migrations |
| SQLAlchemy | 2.0.45 | SQL toolkit |
| PyJWT | 2.10.1 | JWT token encoding/decoding |
| PyMySQL | 1.1.2 | MySQL database driver |
| Werkzeug | 3.1.4 | WSGI utilities |

---

## 🔌 API Endpoints

### Base URL
```
http://localhost:5000/api
```

---

### 🔐 Authentication Endpoints

#### **POST** `/auth/register`
Register a new user account.

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "secure_password123"
}
```

**Response (201 Created):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "name": "John Doe"
}
```

---

#### **POST** `/auth/login`
Login with email and password.

**Request:**
```json
{
  "email": "john@example.com",
  "password": "secure_password123"
}
```

**Response (200 OK):**
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "name": "John Doe"
}
```

**Error Response (401 Unauthorized):**
```json
{
  "error": "invalid credentials"
}
```

---

### 💬 Message Endpoints

#### **GET** `/messages`
Fetch all messages in the chat room.

**Headers:**
```
Authorization: Bearer <token>
```

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "user_id": 1,
    "content": "Hello everyone!",
    "sender": "John Doe",
    "timestamp": "2026-02-08T10:30:45.123456"
  },
  {
    "id": 2,
    "user_id": 2,
    "content": "Hi John!",
    "sender": "Jane Smith",
    "timestamp": "2026-02-08T10:31:12.654321"
  }
]
```

---

#### **POST** `/messages`
Send a new message.

**Headers:**
```
Authorization: Bearer <token>
Content-Type: application/json
```

**Request:**
```json
{
  "content": "Hello everyone!"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "user_id": 1,
  "content": "Hello everyone!",
  "created_at": "2026-02-08T10:30:45.123456"
}
```

**Error Response (401 Unauthorized):**
```json
{
  "error": "Token has expired"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "user not found"
}
```

---

## 🗄️ Database Models

### User Model
```python
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "password_hash": "pbkdf2:sha256:...",
  "created_at": "2026-02-08T10:00:00"
}
```

### Message Model
```python
{
  "id": 1,
  "user_id": 1,
  "content": "Hello everyone!",
  "created_at": "2026-02-08T10:30:45"
}
```

---

## 🔒 Authentication Flow

1. **Register/Login** → Get JWT token
2. **Store Token** → Save in `localStorage` as `chat_token`
3. **Include Token** → Send with each request in `Authorization: Bearer <token>` header
4. **Auto Redirect** → If token expires, redirect to login page

---

## 🌐 CORS Configuration

The backend allows cross-origin requests from the frontend:

```python
CORS(app, resources={r'/api/*': {'origins': '*'}})
```

This enables the frontend to communicate with the Flask API without CORS errors.

---

## 🎨 Frontend Features

- ✅ User Registration
- ✅ User Login
- ✅ Real-time message polling (3-second intervals)
- ✅ Message display with sender name and timestamp
- ✅ Auto-scroll to latest messages
- ✅ Logout functionality
- ✅ Persistent authentication tokens

---

## 🛠️ Development

### Debug Mode
The server runs in debug mode by default:
```bash
flask run --debug
```

This enables:
- Hot reloading on code changes
- Debug toolbar for request inspection
- Detailed error messages

### Database Reset
To reset the database:
```bash
# Delete the database file and recreate it
rm instance/app.db
flask db upgrade
```

---

## 📝 Features

- **JWT Authentication** - Secure token-based authentication
- **Real-time Messaging** - Poll messages every 3 seconds
- **User Profiles** - Each user has a name and email
- **Message History** - All messages are persisted in the database
- **CORS Enabled** - Frontend and backend can communicate freely
- **Database Migrations** - Version control for database schema

---

## 🚨 Error Handling

| Status | Error | Description |
|--------|-------|-------------|
| 400 | Bad Request | Missing required fields |
| 401 | Unauthorized | Invalid/expired token or credentials |
| 404 | Not Found | User or resource not found |
| 409 | Conflict | Email already registered |
| 500 | Server Error | Internal server error |

---

## 📞 Support

For issues or questions, please check:
1. Console logs in browser (F12)
2. Flask terminal output
3. Check API responses in Network tab

---

## 📄 License

This project is open source and available under the MIT License.

---

**Made with ❤️ using Flask & Vanilla JavaScript**
