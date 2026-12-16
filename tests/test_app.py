from app import create_app


def test_health_reports_pdf_pages():
    client = create_app().test_client()
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["pages_indexed"] == 104
    assert data["chunks"] > 104


def test_empty_question_is_rejected():
    client = create_app().test_client()
    response = client.post("/api/chat", json={"question": "  "})
    assert response.status_code == 400
    assert "question" in response.get_json()["error"].lower()


def test_pdf_is_served():
    client = create_app().test_client()
    response = client.get("/document.pdf")
    assert response.status_code == 200
    assert response.mimetype == "application/pdf"


def test_unrelated_question_is_not_claimed_as_supported():
    client = create_app().test_client()
    response = client.post(
        "/api/chat",
        json={"question": "Quel est le prix du billet pour Mars ?"},
    )
    assert response.status_code == 200
    data = response.get_json()
    assert data["supported"] is False
    assert data["citations"] == []
    assert "ne permet pas de répondre" in data["answer"]
