# Project Architecture

## Overview

The Intelligent Route Planner follows a graph-based architecture.

The complete workflow is shown below.

---

User Input

↓

Source Location

↓

Destination Location

↓

Road Network Graph

↓

Graph Algorithms

(BFS / DFS / Dijkstra / A*)

↓

Optimal Route Calculation

↓

Visualization

↓

Route Report Generation

↓

Output

---

## Components

### 1. User Input Layer

Receives:

- Source Node
- Destination Node

Example:

Source:
1296646623

Destination:
1296646768

---

### 2. Graph Construction Layer

Road network is represented as a graph.

Node = Location

Edge = Road

Weight = Distance

Example:

A → B (500m)

A → C (300m)

---

### 3. Algorithm Layer

Contains:

### BFS

Explores nearby nodes level-by-level.

### DFS

Explores nodes deeply before backtracking.

### Dijkstra

Finds shortest distance path.

### A*

Finds shortest path using heuristics.

---

### 4. Visualization Layer

Converts graph data into visual road network.

Uses:

- NetworkX
- Matplotlib

Output:

PNG image

---

### 5. Reporting Layer

Stores results inside text files.

Includes:

- Route
- Distance
- Time
- Nodes Visited

---

## Folder Interaction

main.py

↓

real_graph.py

↓

graph.py

↓

bfs.py
dfs.py
dijkstra.py
astar.py

↓

visualizer.py

↓

report_generator.py

↓

outputs/