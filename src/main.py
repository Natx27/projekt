from typing import Any
from fastapi import FastAPI, HTTPException, Query
from src.database import calculate_haversine_meters, fetch_all_stations, init_db
from src.seed_data import seed

app = FastAPI(
    title="AED Spatial API - Wroclaw",
    description="REST API udostepniajace lokalizacje defibrylatorow AED.",
    version="1.0.0",
)


@app.on_event("startup")
def startup_event() -> None:
    init_db()
    seed()


@app.get("/")
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/aed")
def get_all_aed(
    format_type: str = Query("json", pattern="^(json|geojson)$")
) -> dict[str, Any]:
    """Zwraca wszystkie punkty AED w formacie JSON lub GeoJSON."""
    stations = fetch_all_stations()

    if format_type == "geojson":
        features = [
            {
                "type": "Feature",
                "geometry": {
                    "type": "Point",
                    "coordinates": [station["longitude"], station["latitude"]],
                },
                "properties": {
                    "id": station["id"],
                    "name": station["name"],
                    "district": station["district"],
                    "access_24_7": bool(station["access_24_7"]),
                },
            }
            for station in stations
        ]
        return {"type": "FeatureCollection", "features": features}

    return {"count": len(stations), "stations": stations}


@app.get("/aed/stats")
def get_aed_statistics() -> dict[str, Any]:
    """Zwraca podstawowe statystyki przestrzenne i dostepnosci."""
    stations = fetch_all_stations()
    total = len(stations)
    available_24_7 = sum(1 for s in stations if s["access_24_7"] == 1)

    by_district: dict[str, int] = {}
    for station in stations:
        district = station["district"]
        by_district[district] = by_district.get(district, 0) + 1

    return {
        "total_stations": total,
        "available_24_7": available_24_7,
        "percentage_24_7": round((available_24_7 / total) * 100, 1) if total else 0.0,
        "stations_by_district": by_district,
    }


@app.get("/aed/nearest")
def get_nearest_aed(
    lat: float = Query(..., ge=-90.0, le=90.0, description="Szerokosc geograficzna"),
    lon: float = Query(..., ge=-180.0, le=180.0, description="Dlugosc geograficzna"),
) -> dict[str, Any]:
    """Wyszukuje najblizszy punkt AED wzgledem podanych wspolrzednych."""
    stations = fetch_all_stations()
    if not stations:
        raise HTTPException(status_code=404, detail="Brak punktow AED w bazie.")

    nearest_station = min(
        stations,
        key=lambda s: calculate_haversine_meters(lat, lon, s["latitude"], s["longitude"]),
    )
    distance = calculate_haversine_meters(
        lat, lon, nearest_station["latitude"], nearest_station["longitude"]
    )

    return {
        "query_point": {"latitude": lat, "longitude": lon},
        "distance_meters": distance,
        "nearest_station": nearest_station,
    }