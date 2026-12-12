
import psycopg2
from dotenv import load_dotenv
import os
from pathlib import Path

# 1. Load environment variables from the project root
env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(env_path)

# 2. Get database configuration
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

connection = None
cursor = None

try:
    # 3. Connect to PostgreSQL
    connection = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )

    print("Connected to PostgreSQL successfully!")

    # 4. Create a cursor
    cursor = connection.cursor()

    # 5. Execute an SQL query
    query = """
        SELECT
            d.document_id,
            d.title,
            u.username,
            c.name AS category
        FROM documents d
        JOIN users u ON d.user_id = u.user_id
        JOIN categories c ON d.category_id = c.category_id
        ORDER BY d.document_id
        LIMIT 10;
    """

    cursor.execute(query)

    # 6. Fetch and display results
    results = cursor.fetchall()

    print("\nKnowledge Base Documents")
    print("-" * 80)

    for row in results:
        print(
            "ID:", row[0],
            "| Title:", row[1],
            "| User:", row[2],
            "| Category:", row[3]
        )

except psycopg2.Error as error:
    print("Database error:", error)

except Exception as error:
    print("Unexpected error:", error)

finally:
    # 7. Close cursor and database connection
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()
        print("\nDatabase connection closed.")
