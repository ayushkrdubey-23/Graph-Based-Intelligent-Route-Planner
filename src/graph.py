class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, source, destination, weight):

        if source not in self.graph:
            self.graph[source] = []

        if destination not in self.graph:
            self.graph[destination] = []

        self.graph[source].append((destination, weight))
        self.graph[destination].append((source, weight))

    def display_graph(self):

        print("\n===== CITY ROAD NETWORK =====\n")

        for node in self.graph:
            print(f"{node} -> {self.graph[node]}")

    def get_graph(self):
        return self.graph
    