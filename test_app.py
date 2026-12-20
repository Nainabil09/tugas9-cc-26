from app import app


def test_halaman_utama():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200