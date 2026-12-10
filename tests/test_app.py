import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client


def test_homepage_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Healthcare Data Insights" in response.data


def test_summary_endpoint(client):
    response = client.get("/api/summary")

    assert response.status_code == 200

    data = response.get_json()
    assert data["total_visits"] == 16840
    assert data["total_emergency_visits"] == 4335


def test_trends_endpoint(client):
    response = client.get("/api/trends")

    assert response.status_code == 200

    data = response.get_json()
    assert len(data["months"]) == 12
    assert len(data["total_visits"]) == 12
    assert len(data["emergency_visits"]) == 12


def test_homepage_contains_dashboard_content(client):
    response = client.get("/")

    assert b"Total visits" in response.data
    assert b"Emergency visits" in response.data
    assert b"Average wait time" in response.data
    assert b"Readmission rate" in response.data
    assert b"Patient satisfaction" in response.data
def test_trends_endpoint_returns_complete_monthly_data(client):
    response = client.get("/api/trends")

    assert response.status_code == 200

    data = response.get_json()
    expected_months = [
        "January", "February", "March", "April",
        "May", "June", "July", "August",
        "September", "October", "November", "December",
    ]
    expected_fields = {
        "months",
        "total_visits",
        "emergency_visits",
        "average_wait_minutes",
        "readmission_rate",
        "satisfaction_score",
    }

    assert expected_fields.issubset(data)
    assert data["months"] == expected_months

    for field in expected_fields - {"months"}:
        assert len(data[field]) == 12