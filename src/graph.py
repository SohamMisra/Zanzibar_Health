"""Road network as an undirected adjacency-list graph (walking distance, metres)."""
import json
import math

SKIP = {"proposed", "construction"}  # roads that do not exist yet


def haversine(lat1, lon1, lat2, lon2):
    """Great-circle distance in metres."""
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6_371_000 * math.asin(math.sqrt(a))


class Graph:
    def __init__(self):
        self.coords = []  # coords[i] = (lat, lon)
        self.adj = []     # adj[i] = list of (neighbour, length)

    def add_node(self, lat, lon):
        self.coords.append((lat, lon))
        self.adj.append([])
        return len(self.coords) - 1

    def add_edge(self, u, v):
        length = haversine(*self.coords[u], *self.coords[v])
        self.adj[u].append((v, length))
        self.adj[v].append((u, length))


def load_graph(path):
    with open(path, encoding="utf-8") as f:
        elements = json.load(f)["elements"]
    points = {e["id"]: (e["lat"], e["lon"]) for e in elements if e["type"] == "node"}
    graph = Graph()
    index = {}  # OSM id -> node number; only used while loading
    for way in elements:
        if way["type"] != "way" or way.get("tags", {}).get("highway") in SKIP:
            continue
        for osm_id in way["nodes"]:
            if osm_id not in index:
                index[osm_id] = graph.add_node(*points[osm_id])
        for a, b in zip(way["nodes"], way["nodes"][1:]):
            graph.add_edge(index[a], index[b])
    return graph
