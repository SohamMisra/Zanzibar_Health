"""Download Unguja roads and health facilities from OpenStreetMap (Overpass API)."""
import pathlib
import urllib.parse
import urllib.request

URL = "https://overpass-api.de/api/interpreter"
BBOX = "-6.50,39.15,-5.70,39.62"  # south, west, north, east

QUERIES = {
    # every road and path, followed by the points that make them up
    "roads.json": f'[out:json][timeout:180];way["highway"]({BBOX});(._;>;);out body;',
    # hospitals and clinics; "center" gives one point for a building outline
    "facilities.json": (
        f'[out:json][timeout:180];('
        f'nwr["amenity"~"^(hospital|clinic|doctors)$"]({BBOX});'
        f'nwr["healthcare"~"^(hospital|clinic|centre)$"]({BBOX});'
        f');out center;'
    ),
}

out_dir = pathlib.Path(__file__).resolve().parent.parent / "data"
out_dir.mkdir(exist_ok=True)

for name, query in QUERIES.items():
    body = urllib.parse.urlencode({"data": query}).encode()
    request = urllib.request.Request(URL, data=body, headers={"User-Agent": "Z5007-student-project"})
    with urllib.request.urlopen(request, timeout=300) as response:
        (out_dir / name).write_bytes(response.read())
    print("saved", out_dir / name)
