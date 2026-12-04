import googlemaps


DEFAULT_LOCATIONS = [
    {"name": "Isparta Merkez (Kalkış / Üs)", "query": "Isparta Merkez, Türkiye", "lat": 37.7648, "lng": 30.5566},
    {"name": "15 Temmuz Demokrasi Meydanı Toplanma Alanı", "query": "15 Temmuz Demokrasi Meydanı, Isparta", "lat": 37.7654, "lng": 30.5568},
    {"name": "Mimar Sinan Caddesi Park / Toplanma Alanı", "query": "Mimar Sinan Caddesi, Isparta", "lat": 37.7720, "lng": 30.5515},
    {"name": "Yayla Mahallesi Toplanma Alanı", "query": "Yayla Mahallesi, Isparta", "lat": 37.7635, "lng": 30.5480},
    {"name": "İstiklal Mahallesi Toplanma Alanı", "query": "İstiklal Mahallesi, Isparta", "lat": 37.7795, "lng": 30.5460},
    {"name": "Bahçelievler Mahallesi Toplanma Alanı", "query": "Bahçelievler Mahallesi, Isparta", "lat": 37.7605, "lng": 30.5640},
    {"name": "Çünür Mahallesi Toplanma Alanı", "query": "Çünür Mahallesi, Isparta", "lat": 37.8260, "lng": 30.5330},
    {"name": "Doğancı Mahallesi Toplanma Alanı", "query": "Doğancı Mahallesi, Isparta", "lat": 37.7570, "lng": 30.5530},
    {"name": "Pirimehmet Mahallesi Toplanma Alanı", "query": "Pirimehmet Mahallesi, Isparta", "lat": 37.7690, "lng": 30.5620},
    {"name": "Fatih Mahallesi Toplanma Alanı", "query": "Fatih Mahallesi, Isparta", "lat": 37.7830, "lng": 30.5610},
    {"name": "Gülcü Mahallesi Toplanma Alanı", "query": "Gülcü Mahallesi, Isparta", "lat": 37.7540, "lng": 30.5690},
    {"name": "Süleyman Demirel Stadyumu Çevresi", "query": "Süleyman Demirel Stadyumu, Isparta", "lat": 37.7860, "lng": 30.5380},
]


def fetch_coordinates_from_gmaps(locations: list[dict], api_key: str) -> list[dict]:
    if not api_key:
        return locations

    client = googlemaps.Client(key=api_key)
    updated = []

    for loc in locations:
        item = dict(loc)
        try:
            res = client.geocode(loc["query"], language="tr")
            if res:
                geo = res[0]["geometry"]["location"]
                item["lat"] = float(geo["lat"])
                item["lng"] = float(geo["lng"])
                item["formatted_address"] = res[0].get("formatted_address", loc["query"])
        except Exception as exc:
            item["geocode_error"] = str(exc)
        updated.append(item)

    return updated