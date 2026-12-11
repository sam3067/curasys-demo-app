from app import app

def test_home():
    client = app.test_client()
    assert client.get("/").data == b"hello"
