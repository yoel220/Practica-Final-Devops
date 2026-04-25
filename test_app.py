from app import app

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.data == "Hola DevOps 🚀".encode("utf-8")