"""
API Integration Tests (HTTP/REST).
Validates endpoints, status codes, and payloads.
"""
import pytest

def test_create_customer_success(api_client, cleanup_customers):
    """Test creating a new customer via POST /customers."""
    payload = {
        "name": "Test User API",
        "email": "test.api@example.com"
    }
    
    response = api_client.post(f"http://localhost:8000/customers", json=payload)
    
    assert response.status_code == 201
    response_data = response.json()
    
    assert response_data["name"] == payload["name"]
    assert response_data["email"] == payload["email"]
    assert response_data["status"] == "ACTIVE"
    assert "id" in response_data
    
    # Track for cleanup
    cleanup_customers.append(response_data["id"])

def test_create_customer_duplicate_email(api_client):
    """Test that duplicate email results in a 400 Bad Request."""
    payload = {
        "name": "Alice Duplicate",
        "email": "alice@example.com" # Already exists in seed data
    }
    
    response = api_client.post("http://localhost:8000/customers", json=payload)
    
    assert response.status_code == 400
    assert "Email already exists" in response.json()["detail"]

def test_get_customer_not_found(api_client):
    """Test retrieving a non-existent customer returns 404."""
    response = api_client.get("http://localhost:8000/customers/9999")
    
    assert response.status_code == 404
    assert response.json()["detail"] == "Customer not found"
