from collections import deque   # Import deque for efficient queue operations

# The graph shows connections between nodes
graph = {
    'A': ['B', 'C'],   # A connects to B and C
    'B': ['D'],        # B connects to D
    'C': ['F'],        # C connects to F (Goal)
    'D': [],           # D has no children
    'F': []            # F is the goal
}

goal = 'F'             # The target goal node


def bfs(start):
    queue = deque([[start]])   # Queue stores full paths (start with path = ['A'])
    visited = set()            # Keep track of visited nodes

    while queue:               # Continue until queue becomes empty
        path = queue.popleft() # Remove the first path from the queue (FIFO)
        node = path[-1]        # Get the last node in the current path

        print("Visiting:", node)   # Trace which node BFS is currently checking

        # If we reached the goal → return the full path
        if node == goal:
            return path

        # If this node was never visited before
        if node not in visited:
            visited.add(node)      # Mark it as visited

            # Explore all neighbors of the current node
            for neighbour in graph[node]:
                new_path = path + [neighbour]  # Create a new extended path
                queue.append(new_path)         # Add it to the queue

# Run BFS starting from node 'A'
result = bfs('A')

# Print the final path from start to goal
print("Goal Path:", result)
