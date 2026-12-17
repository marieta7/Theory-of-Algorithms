nodes = int(input("Number of nodes - "))
edges = int(input("Number of edges - "))
graph = {}
visited = {}

for i in range(nodes):
    node = input()
    graph[node] = []
    visited[node] = False
  
for i in range(edges):
    node1, node2 = input().split()
    graph[node1].append(node2)
    graph[node2].append(node1)

def dfs_recursive(graph, current, visited):
    if visited[current]:
        return
    visited[current] = True
    print(current, end=" ")
    for neighbour in graph[current]:
        dfs_recursive(graph, neighbour, visited)

start = input("Starting node - ")
dfs_recursive(graph, start, visited)

# Recursive Depth First Search (DFS)
# Time Complexity: O(V + E)
# Space Complexity: O(V)
