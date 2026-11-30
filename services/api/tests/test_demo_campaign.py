from fastapi.testclient import TestClient

from services.api.app.main import DEMO_CAMPAIGN, app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_demo_campaign_returns_fixed_generic_draft() -> None:
    response = client.get("/api/v1/demo-campaign")

    assert response.status_code == 200
    assert response.json() == DEMO_CAMPAIGN.model_dump()
    assert response.json()["brand_label"] == "Fictional Example Brand"
    assert response.json()["sections"][1]["text"] == (
        "A little room to explore, create, and reconnect with the things "
        "that inspire you."
    )
    assert any("verified claims" in item for item in response.json()["limitations"])


def test_demo_campaign_rejects_submitted_brand_content() -> None:
    response = client.post(
        "/api/v1/demo-campaign",
        json={"brand": "Example", "campaign_brief": "Synthetic draft"},
    )

    assert response.status_code == 405


def test_demo_api_allows_only_local_development_origins() -> None:
    allowed = client.options(
        "/api/v1/demo-campaign",
        headers={
            "Origin": "http://127.0.0.1:5173",
            "Access-Control-Request-Method": "GET",
        },
    )
    rejected = client.options(
        "/api/v1/demo-campaign",
        headers={
            "Origin": "https://untrusted.example",
            "Access-Control-Request-Method": "GET",
        },
    )

    assert allowed.status_code == 200
    assert allowed.headers["access-control-allow-origin"] == "http://127.0.0.1:5173"
    assert rejected.status_code == 400
