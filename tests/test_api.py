import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch # I use patch to mock the database in these tests.
from datetime import datetime
from app.main import app

# I use TestClient to send requests without starting a separate server.
client = TestClient(app)

# I use this mock data to represent database responses.
MOCK_CUSTOMER = {'id': 1}
MOCK_RECIPIENT = {'id': 1}
MOCK_TRANSFER = {
    'id': 1, 'customer_id': 1, 'recipient_id': 1, 
    'amount': 100.0, 'fee': 3.0, 'total': 103.0, 
    'status': 'PENDING', 'created_at': datetime.now()
}

@patch('app.main.execute_query')
def test_create_transfer_success(mock_db):
    """Test creating a valid transfer."""
    # I return these values in order for the endpoint's three database calls.
    mock_db.side_effect = [MOCK_CUSTOMER, MOCK_RECIPIENT, MOCK_TRANSFER]
    
    response = client.post("/transfers", json={"customerId": 1, "recipientId": 1, "amount": 100.0})
    
    assert response.status_code == 201 # I expect a 201 Created response.
    assert response.json()["amount"] == 100.0
    assert response.json()["fee"] == 3.0

@patch('app.main.execute_query')
def test_create_transfer_invalid_amount(mock_db):
    """Test that FastAPI's automatic validation rejects amounts outside 10-1000."""
    response = client.post("/transfers", json={"customerId": 1, "recipientId": 1, "amount": 5.0})
    
    assert response.status_code == 422 # I expect FastAPI to reject the invalid amount.
    # I confirm validation happens before any database query.
    mock_db.assert_not_called() 

@patch('app.main.execute_query')
def test_cancel_transfer_conflict(mock_db):
    """Check that a transfer marked PAID cannot be cancelled."""
    paid_transfer = MOCK_TRANSFER.copy()
    paid_transfer['status'] = 'PAID'
    mock_db.return_value = paid_transfer
    
    response = client.patch("/transfers/1/cancel")
    
    assert response.status_code == 409 # I expect a 409 Conflict response.
    assert "Cannot cancel" in response.json()["detail"]