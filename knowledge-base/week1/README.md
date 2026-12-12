# Knowledge Base / Support Docs API – Database Design

**Akiba Technologies Software Engineering & Backend Bootcamp**  
**Phase 2 – Week 1: Schema Design & Raw SQL**

## 1. Project Overview

The Knowledge Base / Support Docs API is a database project designed to organize and manage support documentation using PostgreSQL and raw SQL.

The system allows users to create documents, organize them into categories, and associate them with tags for easier classification and retrieval.

This project establishes the database foundation for the Knowledge Base API, which will be connected to Django and developed into a REST API in subsequent bootcamp weeks.

### Project Objectives

- Design a relational database using an Entity Relationship Diagram (ERD).
- Implement relationships between database tables.
- Create database tables using SQL.
- Apply primary keys, foreign keys, and database constraints.
- Insert realistic sample data.
- Write analytical SQL queries.
- Understand database indexing and query performance.
- Connect Python applications to PostgreSQL.
- Apply database normalization principles, including Third Normal Form (3NF).

---

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Database connectivity |
| PostgreSQL 19 | Relational database management |
| SQL | Database creation, manipulation, and querying |
| psycopg2-binary | Connecting Python to PostgreSQL |
| python-dotenv | Loading environment variables |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

---

## 3. Project Structure

```text
knowledge-base/
└── week1/
    │
    ├── database/
    │   ├── schema.sql
    │   ├── seed.sql
    │   ├── queries.sql
    │   └── indexes.sql
    │
    ├── scripts/
    │   └── connect_db.py
    │
    ├── docs/
    │   └── erd.png
    │
    ├── .env
    ├── .env.example
    ├── .gitignore
    ├── requirements.txt
    └── README.md
```

**Directory descriptions:**

- `database/`: Contains SQL scripts for creating tables, inserting sample data, executing analytical queries, and creating indexes.
- `scripts/`: Contains the Python database connection script.
- `docs/`: Contains the database Entity Relationship Diagram.
- `.env`: Stores local database configuration.
- `.env.example`: Provides a template for database configuration.
- `.gitignore`: Specifies files and directories that Git should ignore.
- `requirements.txt`: Lists the required Python packages.
- `README.md`: Provides project documentation and setup instructions.

---

## 4. Database Design

The database consists of five main tables:

### 4.1 Users

Stores information about users who create support documents.

| Column | Data Type | Description |
|---|---|---|
| user_id | SERIAL | Primary key |
| username | VARCHAR(50) | Unique username |
| email | VARCHAR(100) | Unique email address |
| password_hash | VARCHAR(255) | Password hash |
| created_at | TIMESTAMP | Account creation timestamp |

### 4.2 Categories

Stores categories used to organize documents.

| Column | Data Type | Description |
|---|---|---|
| category_id | SERIAL | Primary key |
| name | VARCHAR(100) | Unique category name |
| description | TEXT | Category description |
| created_at | TIMESTAMP | Creation timestamp |

### 4.3 Tags

Stores tags used to classify documents.

| Column | Data Type | Description |
|---|---|---|
| tag_id | SERIAL | Primary key |
| name | VARCHAR(50) | Unique tag name |
| created_at | TIMESTAMP | Creation timestamp |

### 4.4 Documents

Stores support documents created by users.

| Column | Data Type | Description |
|---|---|---|
| document_id | SERIAL | Primary key |
| title | VARCHAR(200) | Document title |
| content | TEXT | Document content |
| user_id | INTEGER | Foreign key referencing users |
| category_id | INTEGER | Foreign key referencing categories |
| created_at | TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP | Last update timestamp |

### 4.5 Document_Tags

A junction table that manages the many-to-many relationship between documents and tags.

| Column | Data Type | Description |
|---|---|---|
| document_id | INTEGER | Foreign key referencing documents |
| tag_id | INTEGER | Foreign key referencing tags |

The combination of `document_id` and `tag_id` forms a composite primary key.

---

## 5. Entity Relationships

The database implements the following relationships:

1. **Users and Documents – One-to-Many (1:N)**  
   One user can create multiple documents, while each document belongs to one user.

2. **Categories and Documents – One-to-Many (1:N)**  
   One category can contain multiple documents, while each document belongs to one category.

3. **Documents and Tags – Many-to-Many (M:N)**  
   One document can have multiple tags, and one tag can be associated with multiple documents.

The many-to-many relationship is implemented through the `document_tags` junction table.

### Entity Relationship Diagram(ERD)

![Knowledge Base ERD](docs/erd.png)

---

## 6. Database Normalization

The database design follows Third Normal Form (3NF).

- **First Normal Form (1NF):** Each column contains atomic values, and every table has a primary key.
- **Second Normal Form (2NF):** Every non-key attribute depends on the entire primary key.
- **Third Normal Form (3NF):** Non-key attributes depend only on the primary key, avoiding transitive dependencies.

Users, categories, tags, and documents are stored separately to reduce unnecessary data duplication.

The `document_tags` junction table handles the many-to-many relationship between documents and tags.

---

## 7. Database Constraints

The database uses the following constraints to maintain data integrity:

| Constraint | Purpose |
|---|---|
| PRIMARY KEY | Uniquely identifies each record |
| FOREIGN KEY | Maintains relationships between tables |
| NOT NULL | Ensures required fields contain values |
| UNIQUE | Prevents duplicate usernames, emails, category names, and tag names |
| CHECK | Validates values, such as preventing empty names and document titles |

The `SERIAL` data type is used for automatically generated primary key values.

---

## 8. Sample Data

The `seed.sql` script inserts sample records to demonstrate the functionality of the database.

The database contains:

| Table | Number of Records |
|---|---:|
| Users | 5 |
| Categories | 5 |
| Tags | 10 |
| Documents | 20 |
| Document_Tags | 31 |

The sample documents cover different Knowledge Base topics, including:

- Account management
- Password and login support
- Technical troubleshooting
- Payment and billing
- Subscription management
- Getting started guides
- Account security

The document-tag relationships demonstrate how multiple tags can be assigned to documents and reused across different documents.

---

## 9. Analytical SQL Queries

Five analytical queries are implemented in `queries.sql`.

| No. | Analytical Question | SQL Concepts |
|---|---|---|
| 1 | How many documents were created by each user? | LEFT JOIN, COUNT, GROUP BY |
| 2 | How many documents belong to each category? | LEFT JOIN, COUNT, GROUP BY |
| 3 | Which users have created more than three documents? | JOIN, COUNT, GROUP BY, HAVING |
| 4 | Which tags are used most frequently? | LEFT JOIN, COUNT, GROUP BY, ORDER BY |
| 5 | How many documents are associated with each tag? | LEFT JOIN, COUNT, GROUP BY |

These queries demonstrate the use of relational joins, aggregate functions, grouping, filtering grouped results, and sorting.

---

## 10. Database Indexing and Performance Analysis

Database indexes were introduced to improve the efficiency of data retrieval.

### 10.1 Indexes Created

Three indexes were created in `indexes.sql`.

| Index Name | Table | Indexed Column | Purpose |
|---|---|---|---|
| idx_documents_user_id | documents | user_id | Supports document searches by user |
| idx_documents_category_id | documents | category_id | Supports document searches by category |
| idx_document_tags_tag_id | document_tags | tag_id | Supports searches for documents associated with a tag |

These indexes target columns commonly used when filtering and joining related records.

### 10.2 Query Selected for Analysis

The following query was selected to examine document retrieval by user:

```sql
EXPLAIN ANALYZE
SELECT *
FROM documents
WHERE user_id = 1;
```

The query was executed before and after creating the indexes.

### 10.3 Before Indexing

```text
Seq Scan on documents
(cost=0.00..12.00 rows=1 width=478)
(actual time=0.013..0.015 rows=4.00 loops=1)
Filter: (user_id = 1)
Rows Removed by Filter: 16
Buffers: shared hit=1

Planning Time: 1.690 ms
Execution Time: 0.065 ms
```

### 10.4 After Indexing

```text
Seq Scan on documents
(cost=0.00..1.25 rows=1 width=478)
(actual time=0.020..0.022 rows=4.00 loops=1)
Filter: (user_id = 1)
Rows Removed by Filter: 16
Buffers: shared hit=1

Planning Time: 3.936 ms
Execution Time: 0.055 ms
```

### 10.5 Performance Comparison

| Measurement | Before Indexing | After Indexing |
|---|---:|---:|
| Scan method | Sequential Scan | Sequential Scan |
| Estimated cost | 0.00..12.00 | 0.00..1.25 |
| Execution time | 0.065 ms | 0.055 ms |
| Planning time | 1.690 ms | 3.936 ms |
| Rows returned | 4 | 4 |

### 10.6 Analysis and Conclusion

PostgreSQL selected a sequential scan both before and after indexing.

This is because the documents table contains only 20 records. For a small table, scanning all records can be more efficient than using an index to locate matching records.

The execution time changed from 0.065 ms to 0.055 ms. However, this small difference is not sufficient to establish a reliable performance improvement.

The index was created to support more efficient retrieval as the database grows, but the query planner did not choose it for this small dataset.

This demonstrates that indexes do not always improve query performance and that PostgreSQL's query planner selects an execution strategy based on estimated cost.

---

## 11. Python–PostgreSQL Connectivity

The project uses `psycopg2-binary` to connect Python to the PostgreSQL database.

The Python script is located at:

```text
scripts/connect_db.py
```

The script performs the following operations:

1. Loads database configuration from the `.env` file using `python-dotenv`.
2. Establishes a connection to PostgreSQL using `psycopg2`.
3. Creates a database cursor.
4. Executes an SQL query that retrieves documents together with their creators and categories.
5. Fetches and displays the query results.
6. Handles database and unexpected errors.
7. Closes the cursor and database connection using a `finally` block.

The script was executed successfully, and document records were retrieved from PostgreSQL.

---

## 12. Installation and Setup Instructions

Follow these steps to set up the project on another computer.

### Prerequisites

Install the following:

- Python 3
- PostgreSQL
- Git

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

Navigate to the project directory:

```bash
cd knowledge-base/week1
```

### Step 2: Create a Python Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```cmd
venv\Scripts\activate
```

On Linux or macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Required Packages

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

Example configuration:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=knowledge_base
DB_USER=postgres
DB_PASSWORD=your_postgresql_password
```

Replace the placeholder with your own PostgreSQL password.

**Important:** Never commit the actual `.env` file or database credentials to GitHub.

### Step 5: Create the PostgreSQL Database

Connect to PostgreSQL:

```bash
psql -U postgres -h localhost -p 5432
```

Create the database:

```sql
CREATE DATABASE knowledge_base;
```

Exit PostgreSQL:

```sql
\q
```

### Step 6: Create Database Tables

Run the schema script:

```bash
psql -U postgres -h localhost -p 5432 -d knowledge_base -f database/schema.sql
```

### Step 7: Insert Sample Data

Run the seed script:

```bash
psql -U postgres -h localhost -p 5432 -d knowledge_base -f database/seed.sql
```

### Step 8: Execute Analytical Queries

```bash
psql -U postgres -h localhost -p 5432 -d knowledge_base -f database/queries.sql
```

### Step 9: Create Database Indexes

```bash
psql -U postgres -h localhost -p 5432 -d knowledge_base -f database/indexes.sql
```

### Step 10: Run the Python Script

Make sure the virtual environment is activated, then execute:

```bash
python scripts/connect_db.py
```

The script should connect to PostgreSQL, retrieve document records, and display them in the terminal.

---

## 13. Requirements

The project dependencies are listed in `requirements.txt`.

```text
psycopg2-binary
python-dotenv
```

Install them using:

```bash
pip install -r requirements.txt
```

---

## 14. Security and Configuration

- Database credentials are stored locally in `.env`.
- The `.env` file is excluded from Git using `.gitignore`.
- `.env.example` provides a configuration template without exposing actual credentials.
- The Python virtual environment is excluded from version control.
- The sample password hashes are illustrative placeholder values, not real authentication credentials.

---

## 15. Learning Outcomes

This project provides practical experience with:

- Relational database design
- Entity Relationship Diagrams
- Database normalization and 3NF
- Primary keys and foreign keys
- SQL constraints and data validation
- SQL data insertion and retrieval
- Joins and aggregate functions
- GROUP BY and HAVING
- Database indexing
- Query execution plans using EXPLAIN ANALYZE
- Python–PostgreSQL connectivity
- Environment variable management
- Git and GitHub version control

---

## 16. Project Context

**Akiba Technologies – Software Engineering & Backend Bootcamp**

**Phase 2 – Week 1: Schema Design & Raw SQL**

This project establishes the database foundation for the Knowledge Base / Support Docs API. The database will serve as the foundation for subsequent development using Django and REST API technologies.