import googlemaps
import numpy as np
from core.haversine import haversine_km


def build_haversine_matrix(locations: list[dict]) -> np.ndarray:
    n = len(locations)
    matrix = np.zeros((n, n), dtype=float)
    for i in range(n):
        for j in range(n):
            if i != j:
                matrix[i, j] = haversine_km(
                    locations[i]["lat"], locations[i]["lng"],
                    locations[j]["lat"], locations[j]["lng"],
                )
    return matrix


def build_distance_matrix(locations: list[dict], api_key: str | None = None) -> tuple[np.ndarray, str]:
    n = len(locations)
    if not api_key:
        return build_haversine_matrix(locations), "Haversine (Kuş Uçuşu - API Anahtarı Yok)"

    try:
        client = googlemaps.Client(key=api_key)
        coords = [(loc["lat"], loc["lng"]) for loc in locations]
        matrix = np.zeros((n, n), dtype=float)

        step = 10
        for i0 in range(0, n, step):
            origins = coords[i0 : i0 + step]
            for j0 in range(0, n, step):
                destinations = coords[j0 : j0 + step]
                resp = client.distance_matrix(
                    origins=origins,
                    destinations=destinations,
                    mode="driving",
                    language="tr",
                )
                for i_rel, row in enumerate(resp["rows"]):
                    for j_rel, elem in enumerate(row["elements"]):
                        i_abs, j_abs = i0 + i_rel, j0 + j_rel
                        if i_abs == j_abs:
                            matrix[i_abs, j_abs] = 0.0
                        elif elem.get("status") == "OK":
                            matrix[i_abs, j_abs] = elem["distance"]["value"] / 1000.0
                        else:
                            matrix[i_abs, j_abs] = haversine_km(
                                locations[i_abs]["lat"], locations[i_abs]["lng"],
                                locations[j_abs]["lat"], locations[j_abs]["lng"],
                            )
        return matrix, "Google Maps Distance Matrix API (km)"
    except Exception:
        return build_haversine_matrix(locations), "Haversine Fallback (API Hatası)"