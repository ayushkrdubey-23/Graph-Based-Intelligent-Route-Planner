# Intelligent Route Planner Using Graph Algorithms

## Introduction

Welcome to the Intelligent Route Planner project.

This project demonstrates how graph algorithms can be used to find optimal routes between locations.

The system models a city road network as a graph where:

- Locations are represented as Nodes (Vertices)
- Roads are represented as Edges
- Distance between locations is represented as Edge Weight

Using this graph, the system can calculate the best route between two locations.

---

## Project Features

✔ Real-world road network using OpenStreetMap

✔ Graph Representation using Adjacency List

✔ BFS Traversal

✔ DFS Traversal

✔ Dijkstra Shortest Path Algorithm

✔ A* Pathfinding Algorithm

✔ Route Visualization

✔ Route Report Generation

✔ Automatic Output Storage

---

## How To Run

Open terminal inside project folder.

Run:

```bash
python main.py
```

---

## Main Menu

When the project starts, you will see:

1. Display Sample Nodes
2. BFS Traversal
3. DFS Traversal
4. Dijkstra Route
5. A* Route
6. Visualize Full Graph
7. Exit

---

## Option 1: Display Sample Nodes

Shows available locations (nodes) inside the road network.

Example:

1296646623
1296646627
1296646635

Use these values as source and destination nodes.

---

## Option 2: BFS Traversal

Breadth First Search explores nearby locations level by level.

Useful for:

- Network exploration
- Reachability analysis
- Graph traversal

---

## Option 3: DFS Traversal

Depth First Search explores deeper locations before backtracking.

Useful for:

- Graph traversal
- Connectivity checking
- Path exploration

---

## Option 4: Dijkstra Route

Finds the shortest path between source and destination.

Example:

Source:
1296646623

Destination:
1296646768

Output:

Path:
1296646623 → 1296646635 → 1296646708 → 1296646768

Distance:
1250 meters

---

## Option 5: A* Route

A* is an optimized shortest path algorithm.

Benefits:

- Faster route calculation
- Used in GPS systems
- Used in games and robotics

---

## Option 6: Visualize Full Graph

Creates a graphical representation of the road network.

Generated image is saved in:

images/

---

## Reports

All route reports are stored inside:

outputs/

Example:

route_report.txt

---

## Screenshots To Capture

1. Project Folder Structure
2. Sample Nodes
3. BFS Output
4. DFS Output
5. Dijkstra Output
6. A* Output
7. Route Visualization
8. GitHub Repository

---

## Conclusion

This project demonstrates how graph algorithms are used in modern navigation systems.

It provides practical experience in:

- Data Structures
- Graph Theory
- Pathfinding Algorithms
- Software Development