from heapq import heappush, heappop   # Priority queue (min-heap) for GBFS

# Graph without edge costs (only structure matters)
graph = {
    'A': ['B', 'C'],        # A connects to B and C
    'B': ['D'],             # B connects to D
    'C': ['F'],             # C connects to F (goal)
    'D': [],                # D has no children
    'F': []                 # F is the goal node
}

# Heuristic values: estimated distance to the goal
H = {
    'A': 5,
    'B': 4,
    'C': 2,
    'D': 6,
    'F': 0                  # Goal has zero heuristic value
}

goal = 'F'                  # Target node


def gbfs(start):
    pq = []                 # Priority queue ordered by heuristic value

    # Push start node: (heuristic, path)
    heappush(pq, (H[start], [start]))

    visited = set()         # Tracks visited nodes to avoid revisits

    while pq:               # Continue while nodes remain
        h, path = heappop(pq)   # Pop node with smallest heuristic value
        node = path[-1]         # Current node (last in the path)

        # Print which node is being visited and its heuristic
        print(f"Visiting: {node}  (H={H[node]})")

        # If goal is reached, return the path
        if node == goal:
            return path

        # Expand node only if not visited
        if node not in visited:
            visited.add(node)   # Mark node as visited

            # Add neighbors to the priority queue
            for neighbour in graph[node]:
                new_path = path + [neighbour]      # Extend current path
                heappush(pq, (H[neighbour], new_path))  # Greedy choice

    return None              # Return None if goal is not found


# Run GBFS starting from node 'A'
result = gbfs('A')

# Print the path found to the goal
print("Goal Path:", result)
