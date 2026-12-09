from fastapi.testclient import TestClient
from src.main import app
from src.seed_data import seed

seed()
client = TestClient(app)


def test_get_aed_json() -> None:
    response = client.get("/aed?format_type=json")
    assert response.status_code == 200
    data = response.json()
    assert data["count"] > 0


def test_get_aed_geojson() -> None:
    response = client.get("/aed?format_type=geojson")
    assert response.status_code == 200
    data = response.json()
    assert data["type"] == "FeatureCollection"
    assert len(data["features"]) > 0


def test_get_stats() -> None:
    response = client.get("/aed/stats")
    assert response.status_code == 200
    data = response.json()
    assert "total_stations" in data
    assert "stations_by_district" in data


def test_get_nearest_aed() -> None:
    response = client.get("/aed/nearest?lat=51.1000&lon=17.0350")
    assert response.status_code == 200
    data = response.json()
    assert "distance_meters" in data
    assert data["nearest_station"]["name"] == "Dworzec Glowny PKP"