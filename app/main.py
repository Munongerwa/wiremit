from fastapi import FastAPI, HTTPException, status, Query
from pydantic import BaseModel, Field
from typing import Optional
from app.database import execute_query
from app.fee import calculate_fee

app = FastAPI(title="Wiremit Transfer Service")

# I kept the request fields in camelCase to match the brief.
class TransferCreate(BaseModel):
    customerId: int
    recipientId: int
    amount: float = Field(..., ge=10.0, le=1000.0)

# I used snake_case in the response to match the database columns.
class TransferResponse(BaseModel):
    id: int
    customer_id: int
    recipient_id: int
    amount: float
    fee: float
    total: float
    status: str
    created_at: str

@app.get("/health")
def health_check():
    try:
        execute_query("SELECT 1", fetch=True)
        return {"status": "ok"}
    except Exception:
        raise HTTPException(status_code=500, detail="Database unreachable")

@app.post("/transfers", status_code=status.HTTP_201_CREATED, response_model=TransferResponse)
def create_transfer(transfer: TransferCreate):
    customer = execute_query("SELECT id FROM customers WHERE id = %s", (transfer.customerId,), fetch_one=True)
    if not customer:
        raise HTTPException(status_code=400, detail="Customer not found")

    recipient = execute_query(
        "SELECT id FROM recipients WHERE id = %s AND customer_id = %s", 
        (transfer.recipientId, transfer.customerId), 
        fetch_one=True
    )
    if not recipient:
        raise HTTPException(status_code=400, detail="Recipient not found or does not belong to this customer")

    fee = calculate_fee(transfer.amount)
    total = round(transfer.amount + fee, 2)

    query = """
        INSERT INTO transfers (customer_id, recipient_id, amount, fee, total, status)
        VALUES (%s, %s, %s, %s, %s, 'PENDING')
        RETURNING id, customer_id, recipient_id, amount, fee, total, status, created_at;
    """
    params = (transfer.customerId, transfer.recipientId, transfer.amount, fee, total)
    new_transfer = execute_query(query, params, fetch_one=True, commit=True)
    
    new_transfer['created_at'] = new_transfer['created_at'].isoformat()
    return new_transfer

@app.get("/transfers/{transfer_id}", response_model=TransferResponse)
def get_transfer(transfer_id: int):
    transfer = execute_query("SELECT * FROM transfers WHERE id = %s", (transfer_id,), fetch_one=True)
    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")
    
    transfer['created_at'] = transfer['created_at'].isoformat()
    return transfer

@app.patch("/transfers/{transfer_id}/cancel", response_model=TransferResponse)
def cancel_transfer(transfer_id: int):
    transfer = execute_query("SELECT * FROM transfers WHERE id = %s", (transfer_id,), fetch_one=True)
    if not transfer:
        raise HTTPException(status_code=404, detail="Transfer not found")
    
    if transfer['status'] != 'PENDING':
        raise HTTPException(status_code=409, detail=f"Cannot cancel transfer with status {transfer['status']}")
    
    query = "UPDATE transfers SET status = 'CANCELLED' WHERE id = %s RETURNING *;"
    updated = execute_query(query, (transfer_id,), fetch_one=True, commit=True)
    updated['created_at'] = updated['created_at'].isoformat()
    return updated

@app.get("/customers/{customer_id}/transfers", response_model=list[TransferResponse])
def get_customer_transfers(customer_id: int, status: Optional[str] = Query(None)):
    query = "SELECT * FROM transfers WHERE customer_id = %s"
    params = [customer_id]
    
    if status:
        query += " AND status = %s"
        params.append(status.upper())
        
    query += " ORDER BY created_at DESC"
    
    transfers = execute_query(query, tuple(params), fetch=True)
    for t in transfers:
        t['created_at'] = t['created_at'].isoformat()
    return transfers