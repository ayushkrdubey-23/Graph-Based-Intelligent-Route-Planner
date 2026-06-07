def dfs(graph, start, visited=None, traversal=None):

    if visited is None:
        visited = set()

    if traversal is None:
        traversal = []

    visited.add(start)

    traversal.append(start)

    for neighbor, weight in graph[start]:

        if neighbor not in visited:

            dfs(graph, neighbor, visited, traversal)

    return traversal
