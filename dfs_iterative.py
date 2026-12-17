nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))
graph = {}
for i in range(nodes):
    node = input()
    graph[node] = []

for i in range(edges):
    node1, node2 = input().split()
    graph[node1].append(node2)
    graph[node2].append(node1)

def dfs_iterative(graph, start):
    visited = {}
    for node in graph:
        visited[node] = False
    stack = [start]
    while stack:
        current = stack.pop()
        if visited[current]:
            continue
        visited[current] = True
        print(current, end=" ")
        for neighbour in graph[current]:
            if not visited[neighbour]:
                stack.append(neighbour)
    return visited

start = input("Starting node - ")
dfs_iterative(graph, start)

# Iterative Depth First Search (DFS)
# Time Complexity: O(V + E)
# Auxiliary Space Complexity: O(V + E)
