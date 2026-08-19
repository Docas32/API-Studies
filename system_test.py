from fastapi.testclient import TestClient
from main import app

# Create a TestClient instance for testing the FastAPI app
client = TestClient(app)    

def test_main():
    # Test the /items endpoint with a valid item name
    response = client.get("/items", params={"name": "scissors"})
    assert response.status_code == 200
    assert response.json() == {"name": "scissors", "quantity": 100}


    