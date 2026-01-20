graph = {
    'A': ['B', 'C'],
    'B': ['D'],
    'C': ['F'],   # F waa GOAL
    'D': [],
    'F': []
}

goal = 'F'

def dfs(node, path, visited):
    print("Visiting:", node)     # Trace

    path.append(node)
    visited.add(node)

    # Hadii uu goal helo → path-ka celi
    if node == goal:
        return path

    # Tag laamaha qoto-dheer
    for neighbour in graph[node]:
        if neighbour not in visited:
            result = dfs(neighbour, path.copy(), visited)
            if result:
                return result

    print("Backtracking from:", node)   # Muujinaya in laanta laga soo noqday
    return None


# Wac DFS
result = dfs('A', [], set())
print("Goal Path:", result)
