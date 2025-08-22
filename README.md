# Family Contacts REST API 🏠

A simple, clean, and easy-to-understand REST API for managing family member contacts built with FastAPI.

## 🌟 Features

- **Create** new family contacts
- **Read** all contacts or specific contacts by ID
- **Update** existing contact information
- **Delete** contacts
- **Search** contacts by name
- **Automatic validation** of data
- **Interactive API documentation** (Swagger UI)
- **SQLite database** (simple file-based storage)

## 🚀 Quick Start

### 1. Install Dependencies

First, make sure you have Python 3.7+ installed, then install the required packages:

```bash
pip install -r requirements.txt
```

### 2. Run the API

Start the API server:

```bash
python main.py
```

Or alternatively:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 3. Access the API

- **API Base URL**: http://localhost:8000
- **Interactive Documentation**: http://localhost:8000/docs
- **Alternative Documentation**: http://localhost:8000/redoc

## 📚 API Endpoints

### Root & Health Check
- `GET /` - Welcome message
- `GET /health` - Health check

### Contact Management
- `POST /contacts/` - Create a new contact
- `GET /contacts/` - Get all contacts (with pagination)
- `GET /contacts/{contact_id}` - Get a specific contact
- `PUT /contacts/{contact_id}` - Update a contact
- `DELETE /contacts/{contact_id}` - Delete a contact
- `GET /contacts/search/{name}` - Search contacts by name

## 💡 Usage Examples

### Create a New Contact

```bash
curl -X POST "http://localhost:8000/contacts/" \
     -H "Content-Type: application/json" \
     -d '{
       "first_name": "John",
       "last_name": "Doe",
       "phone": "123-456-7890",
       "email": "john.doe@example.com",
       "relationship": "Father",
       "address": "123 Main St, City, State 12345",
       "birthday": "01/15/1970",
       "notes": "Loves gardening and cooking"
     }'
```

### Get All Contacts

```bash
curl "http://localhost:8000/contacts/"
```

### Get a Specific Contact

```bash
curl "http://localhost:8000/contacts/1"
```

### Update a Contact

```bash
curl -X PUT "http://localhost:8000/contacts/1" \
     -H "Content-Type: application/json" \
     -d '{
       "phone": "987-654-3210",
       "notes": "Updated notes"
     }'
```

### Delete a Contact

```bash
curl -X DELETE "http://localhost:8000/contacts/1"
```

### Search Contacts by Name

```bash
curl "http://localhost:8000/contacts/search/John"
```

## 🏗️ Project Structure

```
family-contacts-api/
├── main.py          # Main FastAPI application with endpoints
├── database.py      # Database configuration and session management
├── models.py        # Database table structure (SQLAlchemy models)
├── schemas.py       # Data validation schemas (Pydantic models)
├── crud.py          # Database operations (Create, Read, Update, Delete)
├── requirements.txt # Python dependencies
└── README.md        # This file
```

## 🔧 How It Works

### 1. **main.py** - The API Server
- Creates the FastAPI application
- Defines all the API endpoints (routes)
- Handles HTTP requests and responses
- Connects endpoints to CRUD functions

### 2. **database.py** - Database Connection
- Sets up SQLite database connection
- Manages database sessions
- Provides database access to other parts of the application

### 3. **models.py** - Database Structure
- Defines the `contacts` table structure
- Each field becomes a column in the database
- Handles data types and constraints

### 4. **schemas.py** - Data Validation
- Ensures incoming data is correct format
- Validates email addresses, phone numbers, etc.
- Provides clear error messages for invalid data

### 5. **crud.py** - Database Operations
- Small, focused functions for each database operation
- Handles creating, reading, updating, and deleting contacts
- Manages database transactions safely

## 📊 Database Schema

The `contacts` table has these columns:

| Column | Type | Description |
|--------|------|-------------|
| `id` | Integer | Unique identifier (auto-increment) |
| `first_name` | String(50) | Contact's first name |
| `last_name` | String(50) | Contact's last name |
| `phone` | String(20) | Contact's phone number |
| `email` | String(100) | Contact's email address |
| `address` | Text | Contact's address |
| `relationship` | String(50) | Relationship to you |
| `birthday` | String(20) | Contact's birthday |
| `notes` | Text | Additional notes |
| `created_at` | DateTime | When contact was created |
| `updated_at` | DateTime | When contact was last updated |

## 🎯 Key Concepts Explained

### **FastAPI**
- Modern Python web framework for building APIs
- Automatically generates interactive documentation
- Built-in data validation and error handling

### **SQLAlchemy**
- Python's most popular database toolkit
- ORM (Object-Relational Mapping) for database operations
- Handles SQL queries in a Python-friendly way

### **Pydantic**
- Data validation library
- Ensures data is correct before processing
- Provides clear error messages

### **CRUD Operations**
- **C**reate: Add new contacts
- **R**ead: Retrieve contact information
- **U**pdate: Modify existing contacts
- **D**elete: Remove contacts

### **API Endpoints**
- URLs that your API responds to
- Each endpoint handles a specific type of request
- Uses HTTP methods (GET, POST, PUT, DELETE)

## 🚨 Common Issues & Solutions

### Port Already in Use
If you get "port already in use" error:
```bash
# Find what's using port 8000
lsof -i :8000

# Kill the process or use a different port
uvicorn main:app --reload --port 8001
```

### Database File Not Found
The database file (`family_contacts.db`) will be created automatically when you first run the application.

### Import Errors
Make sure all files are in the same directory and you're running the application from the project folder.

## 🔍 Testing the API

1. **Start the server**: `python main.py`
2. **Open your browser**: Go to http://localhost:8000/docs
3. **Try the endpoints**: Use the interactive documentation to test all features
4. **Check the database**: The `family_contacts.db` file will be created in your project folder

## 🎉 What You've Learned

By building this API, you've learned:

- How to create a REST API with FastAPI
- Database operations with SQLAlchemy
- Data validation with Pydantic
- API endpoint design and HTTP methods
- Database relationships and models
- Error handling and status codes
- API documentation generation

## 🚀 Next Steps

Once you're comfortable with this API, you could:

- Add user authentication
- Implement contact categories/groups
- Add profile pictures
- Create a web frontend
- Deploy to the cloud
- Add more search filters
- Implement contact import/export

## 🤝 Need Help?

If you have questions or run into issues:

1. Check the error messages carefully
2. Look at the interactive documentation at `/docs`
3. Verify your database file exists
4. Make sure all dependencies are installed

Happy coding! 🎯