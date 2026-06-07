# Algorithm Explanation

This project uses four major graph algorithms.

---

# 1. Breadth First Search (BFS)

## What is BFS?

BFS explores the graph level by level.

It first visits all neighboring nodes.

Then it moves deeper.

---

## Example

A

/ \

B C

/ \

D E

Traversal:

A → B → C → D → E

---

## Time Complexity

O(V + E)

Where:

V = Vertices

E = Edges

---

## Real Applications

- Social Networks
- Network Routing
- Web Crawlers

---

# 2. Depth First Search (DFS)

## What is DFS?

DFS explores one path completely before backtracking.

---

## Example

A

↓

B

↓

D

↓

E

Traversal:

A → B → D → E

---

## Time Complexity

O(V + E)

---

## Real Applications

- Maze Solving
- Connectivity Checking
- AI Search Systems

---

# 3. Dijkstra Algorithm

## What is Dijkstra?

Dijkstra finds the shortest path from one node to all other nodes.

---

## Example

Road A → B = 5 km

Road A → C = 2 km

Road C → B = 1 km

Shortest path:

A → C → B

Distance = 3 km

---

## Data Structure Used

Priority Queue

Min Heap

---

## Time Complexity

O((V + E) log V)

---

## Real Applications

- Google Maps
- Uber
- Ola
- Logistics Routing

---

# 4. A* Algorithm

## What is A*?

A* improves Dijkstra using heuristics.

It predicts which path is likely better.

---

## Formula

f(n) = g(n) + h(n)

Where:

g(n)

Actual distance traveled

h(n)

Estimated distance to destination

---

## Advantages

- Faster than Dijkstra
- Better for large graphs
- Used in GPS navigation

---

## Applications

- Robotics
- Autonomous Vehicles
- Route Planning
- Game Development

---

# Comparison

| Algorithm | Shortest Path | Speed |
|------------|--------------|--------|
| BFS | No | Fast |
| DFS | No | Fast |
| Dijkstra | Yes | Medium |
| A* | Yes | Fast |

---

# Conclusion

Graph algorithms are the foundation of modern navigation systems.

This project demonstrates practical implementation of:

- Graph Theory
- Pathfinding
- Route Optimization
- Real-world Navigation Systems