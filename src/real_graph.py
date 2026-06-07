import osmnx as ox
import networkx as nx
import time


def load_real_city_graph():

    print("\n🔄 Loading real map data (robust mode)...\n")

    # 🔥 Force stable settings (VERY IMPORTANT)
    ox.settings.use_cache = True
    ox.settings.log_console = False
    ox.settings.timeout = 180

    center_point = (23.8315, 91.2868)  # Agartala
    radius = 3000  # reduced to avoid timeout

    try:
        print("📡 Fetching OpenStreetMap data...")

        G = ox.graph_from_point(
            center_point,
            dist=radius,
            network_type="drive"
        )

    except Exception as e:
        print("\n⚠ OSM download failed. Using fallback local graph.\n")

        return fallback_graph()

    graph = {}

    for u, v, data in G.edges(data=True):

        if u not in graph:
            graph[u] = []

        weight = data.get("length", 1)

        graph[u].append((v, weight))

    print("✅ Real city graph loaded successfully!")

    return graph, G


def fallback_graph():
    """
    Used when internet / Overpass API fails
    Keeps project running ALWAYS (industry best practice)
    """

    print("🔁 Switching to fallback demo graph...\n")

    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("D", 5)],
        "C": [("B", 1), ("D", 8)],
        "D": [("E", 6)],
        "E": []
    }

    return graph, None