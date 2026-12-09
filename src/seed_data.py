from src.database import get_connection, init_db

INITIAL_STATIONS = [
    ("Dworzec Glowny PKP", "Krzyki", 1, 51.0989, 17.0365),
    ("Rynek - Ratusz", "Stare Miasto", 1, 51.1095, 17.0320),
    ("Politechnika Wroclawska C-13", "Srodmiescie", 0, 51.1086, 17.0596),
    ("Hala Stulecia", "Srodmiescie", 1, 51.1069, 17.0772),
    ("Magnolia Park", "Fabryczna", 0, 51.1190, 16.9892),
    ("CH Korona", "Psie Pole", 0, 51.1415, 17.0881),
    ("Lotnisko Wroclaw", "Fabryczna", 1, 51.1027, 16.8858),
    ("Uniwersytet Ekonomiczny", "Krzyki", 0, 51.0908, 17.0245),
]


def seed() -> None:
    init_db()
    with get_connection() as conn:
        count = conn.execute("SELECT COUNT(*) FROM aed_stations").fetchone()[0]
        if count == 0:
            conn.executemany(
                """
                INSERT INTO aed_stations (name, district, access_24_7, latitude, longitude)
                VALUES (?, ?, ?, ?, ?)
                """,
                INITIAL_STATIONS,
            )
            conn.commit()


if __name__ == "_main_":
    seed()