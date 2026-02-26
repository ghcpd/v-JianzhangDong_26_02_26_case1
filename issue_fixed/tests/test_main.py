import pytest
from app.main import app

def test_data_endpoint():
    client = app.test_client()
    response = client.get("/data")
    json_data = response.get_json()
    assert "data" in json_data
    assert "average_score" in json_data
