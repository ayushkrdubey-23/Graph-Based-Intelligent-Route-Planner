import os
from datetime import datetime

from src.real_graph import load_real_city_graph

from src.bfs import bfs
from src.dfs import dfs

from src.dijkstra import (
    dijkstra,
    reconstruct_path
)

from src.astar import a_star

from src.visualizer import draw_graph

from src.report_generator import generate_report


# ==========================================
# REPORT STORAGE
# ==========================================

def save_to_file(filename, content):

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    with open(
        filename,
        "a",
        encoding="utf-8"
    ) as file:

        file.write("\n")
        file.write("=" * 80)
        file.write("\n")

        file.write(
            f"Timestamp : {datetime.now()}\n\n"
        )

        file.write(content)

        file.write("\n")


def save_master_log(content):

    save_to_file(
        "outputs/route_report.txt",
        content
    )


# ==========================================
# IMAGE STORAGE
# ==========================================

def save_visualization(
        graph,
        path=None,
        title="Graph"
):

    os.makedirs(
        "images",
        exist_ok=True
    )

    image_name = (
        f"images/"
        f"{title}_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    )

    draw_graph(
        graph,
        path,
        title,
        image_name
    )

    return image_name


# ==========================================
# MAIN APPLICATION
# ==========================================

def main():

    print("\n")
    print("=" * 60)
    print("INTELLIGENT ROUTE PLANNER")
    print("=" * 60)

    graph, raw_graph = (
        load_real_city_graph()
    )

    sample_nodes = list(
        graph.keys()
    )[:10]

    print("\nSample Nodes:")
    print(sample_nodes)

    while True:

        print("\n")
        print("=" * 60)

        print("1. Display Sample Nodes")
        print("2. BFS Traversal")
        print("3. DFS Traversal")
        print("4. Dijkstra Route")
        print("5. A* Route")
        print("6. Visualize Full Graph")
        print("7. Exit")

        print("=" * 60)

        choice = input(
            "\nEnter Choice : "
        )

        # ==================================
        # DISPLAY NODES
        # ==================================

        if choice == "1":

            print("\nAvailable Nodes:\n")

            for node in sample_nodes:
                print(node)

        # ==================================
        # BFS
        # ==================================

        elif choice == "2":

            start = int(
                input(
                    "\nEnter Start Node : "
                )
            )

            traversal = bfs(
                graph,
                start
            )

            print("\nBFS Traversal:\n")

            print(traversal)

            report = (
                "BFS TRAVERSAL REPORT\n\n"
                f"Start Node : {start}\n\n"
                f"Traversal :\n"
                f"{traversal}\n"
            )

            save_to_file(
                "outputs/bfs_report.txt",
                report
            )

            save_master_log(
                report
            )

            print(
                "\nSaved -> outputs/bfs_report.txt"
            )

        # ==================================
        # DFS
        # ==================================

        elif choice == "3":

            start = int(
                input(
                    "\nEnter Start Node : "
                )
            )

            traversal = dfs(
                graph,
                start
            )

            print("\nDFS Traversal:\n")

            print(traversal)

            report = (
                "DFS TRAVERSAL REPORT\n\n"
                f"Start Node : {start}\n\n"
                f"Traversal :\n"
                f"{traversal}\n"
            )

            save_to_file(
                "outputs/dfs_report.txt",
                report
            )

            save_master_log(
                report
            )

            print(
                "\nSaved -> outputs/dfs_report.txt"
            )

        # ==================================
        # DIJKSTRA
        # ==================================

        elif choice == "4":

            source = int(
                input(
                    "\nEnter Source Node : "
                )
            )

            destination = int(
                input(
                    "Enter Destination Node : "
                )
            )

            distances, previous = (
                dijkstra(
                    graph,
                    source
                )
            )

            path = reconstruct_path(
                previous,
                source,
                destination
            )

            if not path:

                print(
                    "\nNo Route Found"
                )

                continue

            distance = round(
                distances[destination],
                2
            )

            time_minutes = round(
                distance / 500,
                2
            )

            print("\nShortest Route:\n")
            print(path)

            print(
                f"\nDistance : {distance} meters"
            )

            report = (
                "DIJKSTRA SHORTEST PATH REPORT\n\n"
                f"Source : {source}\n"
                f"Destination : {destination}\n\n"
                f"Path :\n"
                f"{path}\n\n"
                f"Distance : {distance} meters\n"
                f"Estimated Time : {time_minutes} minutes\n"
            )

            save_to_file(
                "outputs/dijkstra_report.txt",
                report
            )

            save_master_log(
                report
            )

            generate_report(
                str(source),
                str(destination),
                [str(x) for x in path],
                distance,
                time_minutes
            )

            image = save_visualization(
                graph,
                path,
                "Dijkstra_Route"
            )

            print(
                "\nSaved -> outputs/dijkstra_report.txt"
            )

            print(
                f"Image Saved -> {image}"
            )

        # ==================================
        # A STAR
        # ==================================

        elif choice == "5":

            source = int(
                input(
                    "\nEnter Source Node : "
                )
            )

            destination = int(
                input(
                    "Enter Destination Node : "
                )
            )

            path, cost = a_star(
                graph,
                source,
                destination
            )

            print("\nA* Route:\n")

            print(path)

            print(
                f"\nCost : {cost}"
            )

            report = (
                "A STAR PATHFINDING REPORT\n\n"
                f"Source : {source}\n"
                f"Destination : {destination}\n\n"
                f"Path :\n"
                f"{path}\n\n"
                f"Cost : {cost}\n"
            )

            save_to_file(
                "outputs/astar_report.txt",
                report
            )

            save_master_log(
                report
            )

            image = save_visualization(
                graph,
                path,
                "AStar_Route"
            )

            print(
                "\nSaved -> outputs/astar_report.txt"
            )

            print(
                f"Image Saved -> {image}"
            )

        # ==================================
        # FULL GRAPH
        # ==================================

        elif choice == "6":

            image = save_visualization(
                graph,
                None,
                "Full_Graph"
            )

            print(
                f"\nImage Saved -> {image}"
            )

        # ==================================
        # EXIT
        # ==================================

        elif choice == "7":

            print(
                "\nProject Closed Successfully."
            )

            break

        else:

            print(
                "\nInvalid Choice."
            )


if __name__ == "__main__":
    main()