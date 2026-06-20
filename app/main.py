from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, EmailStr
from app.database import get_db_connection
import psycopg2

app = FastAPI(title="QA Validator API")

class CustomerCreate(BaseModel):
    name: str
    email: EmailStr

class CustomerResponse(CustomerCreate):
    id: int
    status: str

@app.post("/customers", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(customer: CustomerCreate):
    """Creates a new customer in the database."""
    conn = get_db_connection()
    cur = conn.cursor()
    
    try:
        cur.execute(
            "INSERT INTO customers (name, email) VALUES (%s, %s) RETURNING id, name, email, status;",
            (customer.name, customer.email)
        )
        new_customer = cur.fetchone()
        conn.commit()
        
        return CustomerResponse(
            id=new_customer[0], 
            name=new_customer[1], 
            email=new_customer[2], 
            status=new_customer[3]
        )
    except psycopg2.IntegrityError:
        conn.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")
    finally:
        cur.close()
        conn.close()

@app.get("/customers/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int):
    """Retrieves a customer by ID."""
    conn = get_db_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT id, name, email, status FROM customers WHERE id = %s;", (customer_id,))
    customer = cur.fetchone()
    cur.close()
    conn.close()
    
    if not customer:
        raise HTTPException(status_code=404, detail="Customer not found")
        
    return CustomerResponse(id=customer[0], name=customer[1], email=customer[2], status=customer[3])
