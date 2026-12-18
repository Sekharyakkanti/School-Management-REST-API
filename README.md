# School Management REST API

## Project Description

The School Management REST API is a backend application developed using Python, Django, and Django REST Framework.

This project helps manage schools and students through REST APIs. It supports CRUD operations (Create, Read, Update, and Delete) and demonstrates relationships between Django models.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite
- Postman
- Git and GitHub

## Features

- School Management
- Student Management
- Student Profile Management through model relationships
- Course Management through model relationships
- CRUD operations for schools and students
- REST API development
- JSON request and response handling
- Model serializers
- Foreign Key, One-to-One, and Many-to-Many relationships

## Project Structure

```text
school DataBase/
│
├── school/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── urls.py
│   └── views.py
│
├── schoolproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sekharyakkanti/School-Management-REST-API.git
```

### 2. Open the project folder

```bash
cd School-Management-REST-API
```

### 3. Create a virtual environment

```bash
python -m venv env
```

### 4. Activate the virtual environment (Windows PowerShell)

```powershell
.\env\Scripts\Activate.ps1
```

### 5. Install required packages

```bash
pip install -r requirements.txt
```

### 6. Apply migrations

```bash
python manage.py migrate
```

### 7. Run the development server

```bash
python manage.py runserver
```

Server URL:

http://127.0.0.1:8000/

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET, POST | `/api/schools/` | List and create schools |
| GET, PUT, PATCH, DELETE | `/api/schools/1/` | Retrieve, update and delete a school |
| GET, POST | `/api/students/` | List and create students |
| GET, PUT, PATCH, DELETE | `/api/students/1/` | Retrieve, update and delete a student |
| GET | `/api/student-names/` | List student names |

## Testing APIs

All API endpoints can be tested using Postman.

Base URL:

```text
http://127.0.0.1:8000/api/
```

## Learning Outcomes

- Understanding Django project structure
- Working with Django models and ORM
- Understanding model relationships
- Creating serializers using Django REST Framework
- Building API views
- Implementing CRUD operations
- Testing REST APIs using Postman
- Managing source code using Git and GitHub

## Author

GitHub: https://github.com/Sekharyakkanti

## License

This project is created for learning and educational purposes.