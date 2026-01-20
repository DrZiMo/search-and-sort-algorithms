from heapq import heappush, heappop   # Priority queue for A* (min-heap)

# Graph where each edge has a cost (weight)
graph = {
    'A': [('B', 1), ('C', 2)],   # A connects to B (cost 1) and C (cost 2)
    'B': [('D', 3)],             # B connects to D (cost 3)
    'C': [('F', 1)],             # C connects to F (goal) with cost 1
    'D': [],                     # D has no neighbors
    'F': []                      # F is the goal node
}

# Heuristic values: estimated distance from each node to the goal
H = {
    'A': 5,
    'B': 4,
    'C': 2,
    'D': 6,
    'F': 0                       # Goal has zero estimated cost
}

goal = 'F'                       # Target node


def astar(start):
    pq = []                      # Priority queue (min-heap)

    # Push the start node:
    # f = h(start), g = 0, path = [start]
    heappush(pq, (H[start], 0, [start]))

    visited = set()              # Keeps track of visited nodes

    while pq:                    # Continue while nodes remain to explore
        f, g, path = heappop(pq)  # Get node with lowest f = g + h
        node = path[-1]          # Current node is the last in the path

        # Print current node and its costs (for tracing A* decisions)
        print(f"Visiting: {node}  (g={g}, h={H[node]}, f={f})")

        # If goal is reached, return the full path
        if node == goal:
            return path

        # Process node only if not visited before
        if node not in visited:
            visited.add(node)    # Mark node as visited

            # Explore neighbors of the current node
            for (neighbour, cost) in graph[node]:
                new_g = g + cost                 # Actual cost so far
                new_f = new_g + H[neighbour]     # Total estimated cost
                new_path = path + [neighbour]   # Extend path

                # Add new state to the priority queue
                heappush(pq, (new_f, new_g, new_path))

    return None                  # Return None if goal is not reachable


# Run A* starting from node 'A'
result = astar('A')

# Print the final shortest path to the goal
print("Goal Path:", result)
