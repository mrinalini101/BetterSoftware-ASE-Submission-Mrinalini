# Task Management System

A full-stack web application for managing tasks and comments. Built with Flask (Python) backend and React frontend with a beautiful pastel lavender design.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0.0-green.svg)](https://flask.palletsprojects.com/)
[![React](https://img.shields.io/badge/React-18.2.0-blue.svg)](https://react.dev/)
[![Tests](https://img.shields.io/badge/Tests-16%20Passing-brightgreen.svg)](backend/test_comments.py)

## 📋 Table of Contents

- [Features](#-features)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [What It Does](#-what-it-does)
- [API Documentation](#-api-documentation)
- [Installation & Setup](#️-installation--setup)
- [Testing](#-testing)
- [Database Schema](#-database-schema)
- [Technical Architecture](#️-technical-architecture)
- [Design Philosophy](#-design-philosophy)
- [Development Roadmap](#-development-roadmap)
- [API Examples](#-api-examples)
- [Assessment Completion](#-assessment-completion)
- [Known Limitations](#️-known-limitations)

---

## 🎯 Features

- ✅ **Task Management**: Create, read, update, and delete tasks
- ✅ **Comment System**: Full CRUD operations for task comments
- ✅ **Real-time Updates**: UI updates immediately after actions
- ✅ **Status Tracking**: Track tasks as pending, in-progress, or completed
- ✅ **Cascade Delete**: Comments automatically removed when parent task is deleted
- ✅ **Input Validation**: Client and server-side validation
- ✅ **Error Handling**: Comprehensive error messages and user feedback
- ✅ **Responsive Design**: Works on desktop and mobile
- ✅ **Automated Testing**: 16 comprehensive test cases
- ✅ **Beautiful UI**: Modern pastel lavender theme

## 📁 Project Structure

```
Better Software/
├── backend/
│   ├── app.py                 # Flask application with REST API
│   ├── test_comments.py       # Comprehensive test suite (16 tests)
│   ├── requirements.txt       # Python dependencies
│   └── database.db           # SQLite database (auto-generated)
│
├── frontend/
│   ├── public/
│   │   └── index.html        # HTML template
│   ├── src/
│   │   ├── App.js            # Main application component
│   │   ├── TaskForm.js       # Task creation/editing form
│   │   ├── CommentSection.js # Comment management component
│   │   ├── api.js            # API service layer (Axios)
│   │   ├── index.js          # React entry point
│   │   └── index.css         # Styling with pastel theme
│   ├── package.json          # Node dependencies
│   └── package-lock.json
│
├── README.md                  # This file
├── QUICKSTART.md             # Quick setup guide
├── NOTES.md                  # Development notes
└── .gitignore
```

## 🚀 Quick Start

**Option 1: Run Both Servers**

Terminal 1 - Backend:
```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -r requirements.txt
python app.py
```

Terminal 2 - Frontend:
```bash
cd frontend
npm install
npm start
```

Then open http://localhost:3000 in your browser.

**Option 2: Backend Only**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Test with curl, Postman, or any HTTP client at http://localhost:5000

## 💡 What It Does

### Backend API (Task #1)
- Complete CRUD operations for comments on tasks
- RESTful API design with proper HTTP methods and status codes
- Data validation and error handling
- SQLite database with SQLAlchemy ORM
- Cascade delete - comments removed automatically when task is deleted
- Comprehensive test suite with 16 tests

### Frontend Interface (Task #2 - Bonus)
- Modern React application using functional components and hooks
- Task management UI with create, edit, delete operations
- Comment system integrated with tasks
- Inline editing for both tasks and comments
- Confirmation dialogs for destructive actions
- Beautiful pastel lavender design theme
- Responsive layout for all screen sizes
- Loading states and error handling

## 📡 API Documentation

### Task Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| GET | `/api/tasks` | Get all tasks | - |
| GET | `/api/tasks/<id>` | Get single task | - |
| POST | `/api/tasks` | Create new task | `{title, description?, status?}` |
| PUT | `/api/tasks/<id>` | Update task | `{title?, description?, status?}` |
| DELETE | `/api/tasks/<id>` | Delete task | - |

### Comment Endpoints (Task #1)

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| GET | `/api/tasks/<task_id>/comments` | Get all comments for a task | - |
| POST | `/api/tasks/<task_id>/comments` | Create new comment | `{content, author}` |
| GET | `/api/comments/<id>` | Get single comment | - |
| PUT | `/api/comments/<id>` | Update comment | `{content?, author?}` |
| DELETE | `/api/comments/<id>` | Delete comment | - |

### Response Formats

**Task Object:**
```json
{
  "id": 1,
  "title": "Complete project",
  "description": "Finish the task management system",
  "status": "in-progress",
  "created_at": "2025-11-06T10:30:00",
  "updated_at": "2025-11-06T15:45:00",
  "comments": [...]
}
```

**Comment Object:**
```json
{
  "id": 1,
  "content": "This is a great task!",
  "author": "John Doe",
  "task_id": 1,
  "created_at": "2025-11-06T11:00:00",
  "updated_at": "2025-11-06T11:00:00"
}
```

**Error Response:**
```json
{
  "error": "Error message describing what went wrong"
}
```

## 🛠️ Installation & Setup

### System Requirements
- **Python**: 3.8 or higher (tested on 3.12)
- **Node.js**: 14 or higher
- **npm**: 6 or higher
- **OS**: Windows, macOS, or Linux

### Backend Installation

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment** (recommended):
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment:**
   - **Windows PowerShell**: `.\venv\Scripts\Activate.ps1`
   - **Windows CMD**: `venv\Scripts\activate.bat`
   - **Mac/Linux**: `source venv/bin/activate`

4. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
   
   This installs:
   - Flask 3.0.0 - Web framework
   - Flask-SQLAlchemy 3.1.1 - Database ORM
   - Flask-CORS 4.0.0 - Cross-origin support
   - pytest 7.4.3 - Testing framework

5. **Start the Flask server:**
   ```bash
   python app.py
   ```
   
   Server runs on **http://localhost:5000**
   
   You should see:
   ```
   * Running on http://127.0.0.1:5000
   * Press CTRL+C to quit
   ```

### Frontend Installation

1. **Open a new terminal** and navigate to frontend:
   ```bash
   cd frontend
   ```

2. **Install Node dependencies:**
   ```bash
   npm install
   ```
   
   This installs:
   - React 18.2.0
   - Axios 1.6.0 - HTTP client
   - react-scripts 5.0.1 - Build tools

3. **Start the React development server:**
   ```bash
   npm start
   ```
   
   Opens automatically at **http://localhost:3000**
   
   If it doesn't open, manually visit http://localhost:3000

### Troubleshooting

**Port 5000 already in use:**
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# Mac/Linux
lsof -ti:5000 | xargs kill -9
```

**Port 3000 already in use:**
```bash
# Set different port
set PORT=3001 && npm start  # Windows CMD
$env:PORT=3001; npm start   # Windows PowerShell
PORT=3001 npm start         # Mac/Linux
```

**Module not found errors:**
```bash
# Backend
pip install -r requirements.txt --force-reinstall

# Frontend
rm -rf node_modules package-lock.json
npm install
```

## 🧪 Testing

### Running Tests

Navigate to the backend folder and run:

```bash
cd backend

# Run all tests
pytest

# Run with detailed output
pytest -v

# Run specific test file
pytest test_comments.py

# Run with coverage report
pytest --cov=app test_comments.py

# Run specific test
pytest test_comments.py::TestCommentAPI::test_create_comment_success
```

### Test Coverage

The test suite includes **16 comprehensive tests** covering:

✅ **Create Operations:**
- Create comment successfully
- Create with missing content
- Create with missing author
- Create for non-existent task

✅ **Read Operations:**
- Get all comments for a task
- Get empty comment list
- Get single comment by ID
- Get non-existent comment

✅ **Update Operations:**
- Full update (content + author)
- Partial update (content only)
- Update non-existent comment
- Update with empty data

✅ **Delete Operations:**
- Delete comment successfully
- Delete non-existent comment
- Cascade delete verification

✅ **Edge Cases:**
- Timestamp verification
- Data validation
- Error response formats

### Test Results
```
======================== test session starts =========================
collected 16 items

test_comments.py::TestCommentAPI::test_create_comment_success PASSED
test_comments.py::TestCommentAPI::test_create_comment_missing_content PASSED
test_comments.py::TestCommentAPI::test_create_comment_missing_author PASSED
...
======================== 16 passed in 4.42s ==========================
```

All tests use an in-memory SQLite database for fast execution and test isolation.

## Database Schema

### Task Model
```python
{
    'id': Integer (Primary Key),
    'title': String(200) - Required,
    'description': Text - Optional,
    'status': String(50) - Default: 'pending',
    'created_at': DateTime,
    'updated_at': DateTime,
    'comments': Relationship to Comment
}
```

### Comment Model
```python
{
    'id': Integer (Primary Key),
    'content': Text - Required,
    'author': String(100) - Required,
    'task_id': Integer (Foreign Key) - Required,
    'created_at': DateTime,
    'updated_at': DateTime
}
```

## 🏗️ Technical Architecture

### Backend Stack

**Framework & Database:**
- **Flask 3.0.0**: Lightweight Python web framework
- **SQLAlchemy 3.1.1**: ORM for database operations
- **SQLite**: File-based database (easy setup, no configuration)

**Design Patterns:**
- RESTful API architecture
- MVC pattern (Model-View-Controller)
- Repository pattern through SQLAlchemy
- Cascade delete for referential integrity

**Key Features:**
- CORS enabled for cross-origin requests
- Automatic timestamp tracking (created_at, updated_at)
- Request validation and error handling
- Foreign key constraints with cascade delete

### Frontend Stack

**Framework & Libraries:**
- **React 18.2.0**: UI library with hooks
- **Axios 1.6.0**: Promise-based HTTP client
- **CSS3**: Custom styling with gradients and animations

**Design Patterns:**
- Component-based architecture
- Functional components with hooks
- Separation of concerns (UI, API, styling)
- Controlled components for forms

**State Management:**
- Local state with useState
- Side effects with useEffect
- Props for component communication

**UI/UX Features:**
- Inline editing with edit mode toggle
- Confirmation dialogs for destructive actions
- Loading states with animations
- Error messages with user feedback
- Responsive design with CSS Grid/Flexbox

### Project Organization

```
Separation of Concerns:
├── Backend Layer
│   ├── Models (Task, Comment)
│   ├── Routes (API endpoints)
│   └── Database (SQLAlchemy)
│
├── Frontend Layer
│   ├── Components (App, TaskForm, CommentSection)
│   ├── Services (API calls via Axios)
│   └── Styles (CSS with theme)
│
└── Testing Layer
    └── Unit tests with pytest
```

## 🎨 Design Philosophy

### Color Scheme
The application uses a **pastel lavender theme** that's easy on the eyes:
- Primary: Lavender purples (#7c3aed, #8b5cf6, #a78bfa)
- Background: Soft gradients (#f5f3ff to #e8e0ff)
- Accents: Complementary pastels (yellow, pink, green)
- Cards: White to off-white with subtle shadows

### User Experience
- **Intuitive**: Clear actions and immediate feedback
- **Forgiving**: Confirmation dialogs prevent mistakes
- **Responsive**: Works on all screen sizes
- **Aesthetic**: Beautiful gradients and smooth animations
- **Accessible**: Good contrast and readable fonts

## 🚦 Development Roadmap

### Current Features (v1.0)
- ✅ Task CRUD operations
- ✅ Comment CRUD operations
- ✅ Cascade delete
- ✅ Status tracking
- ✅ Comprehensive tests
- ✅ Beautiful UI

### Planned Enhancements (v2.0)

**Security & Authentication:**
- User authentication (JWT tokens)
- Role-based access control
- API rate limiting
- Input sanitization

**Database:**
- PostgreSQL for production
- Database migrations with Alembic
- Connection pooling
- Backup strategy

**Features:**
- Task due dates and reminders
- File attachments
- Task priority levels
- Tags and categories
- Search functionality
- Advanced filtering
- Sorting options
- Pagination for large datasets

**UI/UX:**
- Dark mode toggle
- Keyboard shortcuts
- Drag-and-drop task reordering
- Rich text editor for descriptions
- Task templates
- Bulk operations

**Technical:**
- Redis caching
- WebSocket for real-time updates
- GraphQL API option
- Docker containerization
- CI/CD pipeline
- Performance monitoring
- Error tracking (Sentry)

**Export/Import:**
- Export to CSV/PDF
- Import from JSON
- Backup/restore functionality

## Development Approach

This project was built with:
- **Clean Code Principles** - Readable, maintainable code structure
- **RESTful Best Practices** - Consistent API design
- **Test-Driven Development** - Comprehensive test coverage
- **Component-Based Architecture** - Reusable React components
- **Separation of Concerns** - Clear boundaries between layers

## 🔍 API Examples

### Using curl

**Create a Task:**
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Build feature", "description": "Add new functionality", "status": "pending"}'
```

**Create a Comment:**
```bash
curl -X POST http://localhost:5000/api/tasks/1/comments \
  -H "Content-Type: application/json" \
  -d '{"content": "Great progress!", "author": "Jane Smith"}'
```

**Get All Comments:**
```bash
curl http://localhost:5000/api/tasks/1/comments
```

**Update a Comment:**
```bash
curl -X PUT http://localhost:5000/api/comments/1 \
  -H "Content-Type: application/json" \
  -d '{"content": "Updated text", "author": "Jane Smith"}'
```

**Delete a Comment:**
```bash
curl -X DELETE http://localhost:5000/api/comments/1
```

### Using Python

```python
import requests

BASE_URL = "http://localhost:5000/api"

# Create task
task = requests.post(f"{BASE_URL}/tasks", json={
    "title": "New Task",
    "description": "Task details",
    "status": "pending"
})
task_id = task.json()["id"]

# Add comment
comment = requests.post(f"{BASE_URL}/tasks/{task_id}/comments", json={
    "content": "First comment",
    "author": "John Doe"
})

# Get comments
comments = requests.get(f"{BASE_URL}/tasks/{task_id}/comments")
print(comments.json())
```

### Using JavaScript (Frontend)

```javascript
import axios from 'axios';

const API_BASE = 'http://localhost:5000/api';

// Create task
const task = await axios.post(`${API_BASE}/tasks`, {
  title: 'New Task',
  description: 'Task details',
  status: 'pending'
});

// Add comment
const comment = await axios.post(`${API_BASE}/tasks/${task.data.id}/comments`, {
  content: 'First comment',
  author: 'John Doe'
});

// Get comments
const comments = await axios.get(`${API_BASE}/tasks/${task.data.id}/comments`);
console.log(comments.data);
```

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

This is an assessment project, but feedback and suggestions are welcome!

### Areas for Contribution:
- Additional test cases
- UI/UX improvements
- Performance optimizations
- Documentation enhancements
- Bug fixes

## 📞 Support

For questions about the project:
1. Check the **QUICKSTART.md** for setup issues
2. Review **NOTES.md** for development insights
3. See **test_comments.py** for API usage examples

## 🏆 Assessment Completion

### Task #1: Backend Comment CRUD ✅
- All CRUD operations implemented
- 16 comprehensive tests (all passing)
- Proper error handling
- RESTful API design
- Cascade delete functionality

### Task #2: Frontend Interface ✅ (Bonus)
- Complete React application
- Task and comment management
- Modern UI design
- Responsive layout
- User-friendly interactions

## 🛡️ Known Limitations

1. **Database**: SQLite is not suitable for production with high concurrency
2. **Authentication**: No user authentication system implemented
3. **Validation**: Basic validation only (could be more comprehensive)
4. **Pagination**: Loads all records (not suitable for large datasets)
5. **Error Handling**: Could provide more detailed error messages
6. **Security**: No rate limiting or request throttling

These are acknowledged trade-offs for the scope of this assessment project.

## 📚 Additional Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **React Documentation**: https://react.dev/
- **SQLAlchemy Documentation**: https://docs.sqlalchemy.org/
- **Pytest Documentation**: https://docs.pytest.org/

---

**Built with ❤️ using Flask + React**

*Last updated: November 6, 2025*
