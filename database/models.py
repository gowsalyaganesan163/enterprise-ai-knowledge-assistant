
from database.db import get_connection


def add_document(filename, file_path, file_type):
    """Insert a new uploaded document into the database."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO documents (filename, file_path, file_type)
            VALUES (?, ?, ?)
            """,
            (filename, str(file_path), file_type)
        )

        connection.commit()
        return cursor.lastrowid


def update_document_status(document_id, status, chunk_count=0):
    """Update document processing status and chunk count."""
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE documents
            SET status = ?, chunk_count = ?
            WHERE id = ?
            """,
            (status, chunk_count, document_id)
        )

        connection.commit()


def get_all_documents():
    """Return all uploaded documents."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT * FROM documents
            ORDER BY upload_time DESC
            """
        )

        return [dict(row) for row in cursor.fetchall()]


def add_query(question, answer=None, retrieval_time=None, total_time=None):
    """Save a user question and its answer."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO queries
            (question, answer, retrieval_time, total_time)
            VALUES (?, ?, ?, ?)
            """,
            (question, answer, retrieval_time, total_time)
        )

        connection.commit()
        return cursor.lastrowid


def get_recent_queries(limit=10):
    """Return the latest query records."""
    with get_connection() as connection:
        cursor = connection.execute(
            """
            SELECT * FROM queries
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (limit,)
        )

        return [dict(row) for row in cursor.fetchall()]
