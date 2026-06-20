"""
Database Validation Tests (SQL Dossier).
Validates data integrity, complex queries (JOINs, GROUP BY), and persistence.
"""
import pytest

def test_check_seed_data_active_customers(db_connection):
    """
    SQL Dossier: Validate that seed data inserted ACTIVE and INACTIVE customers correctly.
    """
    cur = db_connection.cursor()
    cur.execute("""
        SELECT status, COUNT(*) 
        FROM customers 
        GROUP BY status;
    """)
    results = cur.fetchall()
    cur.close()
    
    status_counts = {row[0]: row[1] for row in results}
    
    assert status_counts.get("ACTIVE", 0) == 2
    assert status_counts.get("INACTIVE", 0) == 1

def test_find_customers_without_orders(db_connection):
    """
    SQL Dossier: Use LEFT JOIN to find customers who have not placed any orders.
    Expected: Bob Jones (ID 2) should be in the result.
    """
    cur = db_connection.cursor()
    cur.execute("""
        SELECT c.name, c.email 
        FROM customers c
        LEFT JOIN orders o ON c.id = o.customer_id
        WHERE o.id IS NULL;
    """)
    results = cur.fetchall()
    cur.close()
    
    assert len(results) > 0
    customer_names = [row[0] for row in results]
    assert "Bob Jones" in customer_names

def test_validate_api_persistence(api_client, db_connection, cleanup_customers):
    """
    Cross-layer test: Create via API, validate directly in DB.
    """
    payload = {
        "name": "DB Check User",
        "email": "db.check@example.com"
    }
    
    # 1. Create via API
    response = api_client.post("http://localhost:8000/customers", json=payload)
    assert response.status_code == 201
    customer_id = response.json()["id"]
    cleanup_customers.append(customer_id)
    
    # 2. Validate in DB
    cur = db_connection.cursor()
    cur.execute("SELECT name, email, status FROM customers WHERE id = %s;", (customer_id,))
    db_record = cur.fetchone()
    cur.close()
    
    assert db_record is not None
    assert db_record[0] == payload["name"]
    assert db_record[1] == payload["email"]
    assert db_record[2] == "ACTIVE"
