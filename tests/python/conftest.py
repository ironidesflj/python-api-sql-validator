"""
Pytest fixtures for API and Database testing.
"""
import pytest
import requests
import psycopg2
import os

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000")
DB_CONNECTION_STRING = "dbname='qa_validator_db' user='qa_admin' password='qa_password' host='localhost' port='5432'"

@pytest.fixture(scope="session")
def db_connection():
    """Establishes a database connection for the test session."""
    conn = psycopg2.connect(DB_CONNECTION_STRING)
    yield conn
    conn.close()

@pytest.fixture(scope="session")
def api_client():
    """Returns a requests Session configured with the base URL."""
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()

@pytest.fixture
def cleanup_customers(db_connection):
    """
    Fixture to track and delete customers created during tests.
    Yields a list where test functions can append created customer IDs.
    """
    created_ids = []
    yield created_ids
    
    # Teardown: Delete tracked customers
    if created_ids:
        cur = db_connection.cursor()
        cur.execute("DELETE FROM customers WHERE id = ANY(%s);", (created_ids,))
        db_connection.commit()
        cur.close()
