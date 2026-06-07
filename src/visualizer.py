import matplotlib.pyplot as plt
import networkx as nx


def draw_graph(graph, path=None, title="Route Visualization", save_path="outputs/route.png"):

    G = nx.DiGraph()

    # Convert adjacency list → NetworkX graph
    for u in graph:
        for v, w in graph[u]:
            G.add_edge(u, v, weight=w)

    plt.figure(figsize=(10, 7))

    pos = nx.spring_layout(G, seed=42)  # stable layout

    # Draw full graph (light gray)
    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color="lightgray",
        node_size=800,
        edge_color="gray",
        arrows=False
    )

    # Draw shortest path if exists
    if path and len(path) > 1:

        path_edges = list(zip(path[:-1], path[1:]))

        nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="green", node_size=900)

        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=path_edges,
            edge_color="red",
            width=3
        )

    plt.title(title)
    plt.savefig(save_path)
    plt.show()

    print(f"\n✅ Graph saved at: {save_path}")