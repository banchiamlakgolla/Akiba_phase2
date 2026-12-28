# Knowledge Base API – Week 2

## Project Overview

The Knowledge Base API is a Django-based application developed as part of the Akiba Technologies Software Engineering & Backend Bootcamp – Week 2.

The project focuses on building the foundation of a Knowledge Base application using Django and PostgreSQL. It demonstrates Django project configuration, database models and relationships, migrations, Django Admin, database seeding, ORM queries, and query optimization.

## Technologies Used

- Python 3.12
- Django 6.1.4
- PostgreSQL
- psycopg2-binary
- python-dotenv
- Django Debug Toolbar

## Project Structure

```text
kb_api/
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── documents/
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── admin.py
│   ├── views.py
│   └── urls.py
├── docs/
│   ├── debug-toolbar-optimized.png
│   ├── debug-toolbar-unoptimized.png
│   └── debug_toolbar_analysis.md
├── templates/
├── orm_practice.py
├── manage.py
├── requirements.txt
├── .env
└── .gitignore
```

## Features Implemented

- Django project and application setup.
- PostgreSQL database configuration using environment variables.
- Category, Tag, and Document models with relationships.
- Database migrations.
- Customized Django Admin interface.
- Database seeding through a custom management command.
- Django ORM query practice.
- Optimized and unoptimized document retrieval views.
- N+1 query analysis using Django Debug Toolbar.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd Akiba_phase2/week2/kb_api
```

### 2. Create and Activate a Virtual Environment

On Windows PowerShell:

```powershell
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Make sure PostgreSQL is installed and running.

Create a PostgreSQL database and a database user with appropriate permissions.

### 5. Configure Environment Variables

Create a `.env` file in the `kb_api` project directory.

Add the following variables with your own local configuration:

```env
SECRET_KEY=your-django-secret-key
DEBUG=True

DB_NAME=knowledge_base
DB_USER=your-database-user
DB_PASSWORD=your-database-password
DB_HOST=localhost
DB_PORT=5432
```

Do not commit the `.env` file or expose your database credentials or secret key.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

To inspect migrations:

```bash
python manage.py showmigrations
```

To inspect generated SQL:

```bash
python manage.py sqlmigrate documents 0001
```

### 7. Seed the Database

Run the custom management command:

```bash
python manage.py seed_data
```

The command generates sample categories, tags, authors, and documents for testing.

### 8. Create a Superuser

```bash
python manage.py createsuperuser
```

Follow the prompts to create an administrator account.

### 9. Run the Development Server

```bash
python manage.py runserver
```

Open:

- Application: http://127.0.0.1:8000/
- Django Admin: http://127.0.0.1:8000/admin/

## Django Admin

The following models are registered in Django Admin:

- Category
- Tag
- Document

The Document admin interface supports:

- Displaying document titles, authors, categories, publication status, views, and creation dates.
- Filtering by publication status, category, and creation date.
- Searching by title, body, and author username.
- Ordering documents by creation date.
- Managing tags through a horizontal filter interface.

## ORM Practice

The `orm_practice.py` file contains examples of Django ORM operations, including:

- Counting documents.
- Retrieving published documents.
- Filtering documents by view count and title.
- Searching with Q objects.
- Aggregating document statistics using `aggregate()`.
- Counting documents in categories using `annotate()`.
- Comparing optimized and unoptimized query counts.

To execute the script:

1. Start the Django shell:

```bash
python manage.py shell
```

2. Execute the ORM practice file:

```python
exec(open("orm_practice.py").read())
```

## Query Optimization

Two document list views are implemented:

**Unoptimized view**

```text
http://127.0.0.1:8000/documents/unoptimized/
```

**Optimized view**

```text
http://127.0.0.1:8000/documents/optimized/
```

The optimized view uses:

- `select_related('author', 'category')` to retrieve ForeignKey-related objects through SQL joins.
- `prefetch_related('tags')` to retrieve ManyToMany-related objects efficiently.

### Query Comparison

| Measurement | Unoptimized | Optimized |
|---|---:|---:|
| SQL Queries | 61 | 2 |
| SQL Execution Time | 66.29 ms | 30.76 ms |

The optimized implementation reduced the number of SQL queries by approximately 96.7% in the observed test.

## Django Debug Toolbar

Django Debug Toolbar is configured for development to inspect:

- SQL queries.
- Duplicate queries.
- Query execution time.
- N+1 query problems.

Screenshots and the analysis report are available in the `docs/` directory.

## Important Notes

- Keep database credentials and secret keys in the local `.env` file.
- The `.env` file is excluded through `.gitignore`.
- Use environment variables when configuring the database and Django secret key.
- Debug mode should be disabled in production.
- Django Debug Toolbar is intended for development and should not be exposed in production.

## Learning Outcomes

This project provides practical experience with Django project structure, MVT architecture, models and relationships, PostgreSQL integration, migrations, Django Admin, ORM operations, and database query optimization.