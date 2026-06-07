import heapq


def heuristic(node, goal):
    """
    Safe heuristic for both:
    - OSM integer node IDs
    - String demo nodes

    Currently returns 0 so A* behaves like Dijkstra.
    """
    return 0


def a_star(graph, start, goal):

    open_set = []

    heapq.heappush(
        open_set,
        (0, start)
    )

    came_from = {}

    g_score = {
        node: float("inf")
        for node in graph
    }

    g_score[start] = 0

    while open_set:

        current_f, current = heapq.heappop(
            open_set
        )

        if current == goal:
            break

        for neighbor, weight in graph[current]:

            tentative_g = (
                g_score[current]
                + weight
            )

            if tentative_g < g_score.get(
                neighbor,
                float("inf")
            ):

                came_from[neighbor] = current

                g_score[neighbor] = tentative_g

                f_score = (
                    tentative_g
                    + heuristic(
                        neighbor,
                        goal
                    )
                )

                heapq.heappush(
                    open_set,
                    (f_score, neighbor)
                )

    path = []

    current = goal

    while current in came_from:

        path.append(current)

        current = came_from[current]

    path.append(start)

    path.reverse()

    return path, g_score.get(goal, float("inf"))
